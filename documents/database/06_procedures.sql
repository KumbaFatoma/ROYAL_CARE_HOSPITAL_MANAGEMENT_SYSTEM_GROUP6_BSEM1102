-- ============================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 06_procedures.sql
-- PURPOSE: Hospital management stored procedures
-- ============================================================


-- 1. REGISTER A NEW PATIENT
-- Allows an optional link to a patient portal account.

CREATE OR REPLACE PROCEDURE sp_register_patient(
    IN p_first_name VARCHAR,
    IN p_last_name VARCHAR,
    IN p_date_of_birth DATE,
    IN p_gender VARCHAR,
    IN p_phone_number VARCHAR,
    IN p_email VARCHAR,
    IN p_residential_address TEXT,
    IN p_emergency_contact_name VARCHAR,
    IN p_emergency_contact_phone VARCHAR,
    IN p_blood_group VARCHAR,
    IN p_user_id BIGINT,
    INOUT p_new_patient_id BIGINT
)
LANGUAGE plpgsql
AS $$
BEGIN
    IF p_first_name IS NULL OR TRIM(p_first_name) = '' THEN
        RAISE EXCEPTION 'Patient first name is required.';
    END IF;

    IF p_last_name IS NULL OR TRIM(p_last_name) = '' THEN
        RAISE EXCEPTION 'Patient last name is required.';
    END IF;

    IF p_date_of_birth > CURRENT_DATE THEN
        RAISE EXCEPTION 'Date of birth cannot be in the future.';
    END IF;

    INSERT INTO patients (
        user_id,
        first_name,
        last_name,
        date_of_birth,
        gender,
        phone_number,
        email,
        residential_address,
        emergency_contact_name,
        emergency_contact_phone,
        blood_group
    )
    VALUES (
        p_user_id,
        TRIM(p_first_name),
        TRIM(p_last_name),
        p_date_of_birth,
        p_gender,
        p_phone_number,
        p_email,
        p_residential_address,
        p_emergency_contact_name,
        p_emergency_contact_phone,
        p_blood_group
    )
    RETURNING patient_id INTO p_new_patient_id;

    RAISE NOTICE 'Patient registered successfully. Patient ID: %',
        p_new_patient_id;
END;
$$;


-- 2. SCHEDULE AN APPOINTMENT
-- Validates the patient, doctor and department.
-- Existing exclusion constraints prevent doctor time overlaps.

CREATE OR REPLACE PROCEDURE sp_schedule_appointment(
    IN p_patient_id BIGINT,
    IN p_doctor_id BIGINT,
    IN p_department_id BIGINT,
    IN p_appointment_date DATE,
    IN p_start_time TIME,
    IN p_end_time TIME,
    IN p_reason TEXT,
    INOUT p_new_appointment_id BIGINT
)
LANGUAGE plpgsql
AS $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM patients
        WHERE patient_id = p_patient_id
    ) THEN
        RAISE EXCEPTION 'Patient does not exist.';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM doctors
        WHERE doctor_id = p_doctor_id
    ) THEN
        RAISE EXCEPTION 'Doctor does not exist.';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM departments
        WHERE department_id = p_department_id
    ) THEN
        RAISE EXCEPTION 'Department does not exist.';
    END IF;

    IF p_appointment_date IS NULL
       OR p_start_time IS NULL
       OR p_end_time IS NULL THEN
        RAISE EXCEPTION 'Appointment date and times are required.';
    END IF;

    IF p_end_time <= p_start_time THEN
        RAISE EXCEPTION 'Appointment end time must be after start time.';
    END IF;

    INSERT INTO appointments (
        patient_id,
        doctor_id,
        department_id,
        appointment_date,
        start_time,
        end_time,
        reason
    )
    VALUES (
        p_patient_id,
        p_doctor_id,
        p_department_id,
        p_appointment_date,
        p_start_time,
        p_end_time,
        p_reason
    )
    RETURNING appointment_id INTO p_new_appointment_id;

    RAISE NOTICE 'Appointment scheduled successfully. Appointment ID: %',
        p_new_appointment_id;

EXCEPTION
    WHEN exclusion_violation THEN
        RAISE EXCEPTION
            'Appointment conflict: the doctor already has an overlapping appointment.';
END;
$$;


-- 3. RECORD A PAYMENT
-- Locks the invoice while checking its outstanding balance.
-- Only confirmed payments update the invoice payment status.

CREATE OR REPLACE PROCEDURE sp_record_payment(
    IN p_invoice_id BIGINT,
    IN p_received_by BIGINT,
    IN p_payment_amount NUMERIC,
    IN p_payment_method VARCHAR,
    IN p_payment_reference VARCHAR,
    IN p_notes TEXT,
    INOUT p_new_payment_id BIGINT
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_invoice_status VARCHAR(30);
    v_balance NUMERIC(12,2);
    v_new_paid_amount NUMERIC(12,2);
    v_invoice_total NUMERIC(12,2);
BEGIN
    SELECT invoice_status
    INTO v_invoice_status
    FROM invoices
    WHERE invoice_id = p_invoice_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Invoice does not exist.';
    END IF;

    IF v_invoice_status = 'CANCELLED' THEN
        RAISE EXCEPTION 'Cannot record payment for a cancelled invoice.';
    END IF;

    IF v_invoice_status = 'PAID' THEN
        RAISE EXCEPTION 'This invoice has already been fully paid.';
    END IF;

    IF p_payment_amount IS NULL OR p_payment_amount <= 0 THEN
        RAISE EXCEPTION 'Payment amount must be greater than zero.';
    END IF;

    IF NOT EXISTS (
        SELECT 1
        FROM staff
        WHERE staff_id = p_received_by
          AND employment_status = 'ACTIVE'
    ) THEN
        RAISE EXCEPTION 'Receiving staff member does not exist or is inactive.';
    END IF;

    v_invoice_total := fn_calculate_invoice_total(p_invoice_id);
    v_balance := fn_calculate_balance_due(p_invoice_id);

    IF v_invoice_total <= 0 THEN
        RAISE EXCEPTION 'Invoice has no valid billable items.';
    END IF;

    IF p_payment_amount > v_balance THEN
        RAISE EXCEPTION
            'Payment exceeds outstanding balance. Current balance: %',
            v_balance;
    END IF;

    INSERT INTO payments (
        invoice_id,
        received_by,
        payment_reference,
        payment_amount,
        payment_method,
        payment_status,
        notes
    )
    VALUES (
        p_invoice_id,
        p_received_by,
        p_payment_reference,
        p_payment_amount,
        p_payment_method,
        'CONFIRMED',
        p_notes
    )
    RETURNING payment_id INTO p_new_payment_id;

    v_new_paid_amount :=
        fn_calculate_amount_paid(p_invoice_id);

    IF v_new_paid_amount >= v_invoice_total THEN
        UPDATE invoices
        SET invoice_status = 'PAID'
        WHERE invoice_id = p_invoice_id;
    ELSE
        UPDATE invoices
        SET invoice_status = 'PARTIALLY_PAID'
        WHERE invoice_id = p_invoice_id;
    END IF;

    RAISE NOTICE 'Payment recorded successfully. Payment ID: %',
        p_new_payment_id;

EXCEPTION
    WHEN unique_violation THEN
        RAISE EXCEPTION
            'Payment reference already exists. Use a unique reference.';
END;
$$;


-- 4. ADMIT A PATIENT
-- Locks the room to prevent simultaneous admissions.

CREATE OR REPLACE PROCEDURE sp_admit_patient(
    IN p_patient_id BIGINT,
    IN p_room_id BIGINT,
    IN p_doctor_id BIGINT,
    IN p_admission_reason TEXT,
    INOUT p_new_admission_id BIGINT
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_room_status VARCHAR(20);
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM patients
        WHERE patient_id = p_patient_id
    ) THEN
        RAISE EXCEPTION 'Patient does not exist.';
    END IF;

    IF NOT EXISTS (
        SELECT 1 FROM doctors
        WHERE doctor_id = p_doctor_id
    ) THEN
        RAISE EXCEPTION 'Doctor does not exist.';
    END IF;

    IF p_admission_reason IS NULL
       OR TRIM(p_admission_reason) = '' THEN
        RAISE EXCEPTION 'Admission reason is required.';
    END IF;

    SELECT room_status
    INTO v_room_status
    FROM rooms
    WHERE room_id = p_room_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Room does not exist.';
    END IF;

    IF v_room_status <> 'AVAILABLE' THEN
        RAISE EXCEPTION 'Room is not available.';
    END IF;

    IF EXISTS (
        SELECT 1
        FROM admissions
        WHERE room_id = p_room_id
          AND admission_status = 'ADMITTED'
    ) THEN
        RAISE EXCEPTION 'Room already has an active admission.';
    END IF;

    INSERT INTO admissions (
        patient_id,
        room_id,
        doctor_id,
        admission_reason,
        admission_status
    )
    VALUES (
        p_patient_id,
        p_room_id,
        p_doctor_id,
        p_admission_reason,
        'ADMITTED'
    )
    RETURNING admission_id INTO p_new_admission_id;

    UPDATE rooms
    SET room_status = 'OCCUPIED'
    WHERE room_id = p_room_id;

    RAISE NOTICE 'Patient admitted successfully. Admission ID: %',
        p_new_admission_id;

EXCEPTION
    WHEN exclusion_violation THEN
        RAISE EXCEPTION
            'Admission conflict: this room already has an active admission.';
END;
$$;


-- 5. DISCHARGE A PATIENT
-- Updates the admission and releases the room.

CREATE OR REPLACE PROCEDURE sp_discharge_patient(
    IN p_admission_id BIGINT
)
LANGUAGE plpgsql
AS $$
DECLARE
    v_room_id BIGINT;
    v_admission_status VARCHAR(30);
BEGIN
    SELECT room_id, admission_status
    INTO v_room_id, v_admission_status
    FROM admissions
    WHERE admission_id = p_admission_id
    FOR UPDATE;

    IF NOT FOUND THEN
        RAISE EXCEPTION 'Admission record does not exist.';
    END IF;

    IF v_admission_status <> 'ADMITTED' THEN
        RAISE EXCEPTION
            'Only patients with an active admission can be discharged.';
    END IF;

    UPDATE admissions
    SET discharge_date = CURRENT_TIMESTAMP,
        admission_status = 'DISCHARGED'
    WHERE admission_id = p_admission_id;

    IF NOT EXISTS (
        SELECT 1
        FROM admissions
        WHERE room_id = v_room_id
          AND admission_status = 'ADMITTED'
    ) THEN
        UPDATE rooms
        SET room_status = 'AVAILABLE'
        WHERE room_id = v_room_id
          AND room_status = 'OCCUPIED';
    END IF;

    RAISE NOTICE 'Patient discharged successfully. Admission ID: %',
        p_admission_id;
END;
$$;


-- ============================================================
-- END OF STORED PROCEDURES
-- ============================================================