-- ============================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 04_views.sql
-- PURPOSE: CREATE DATABASE VIEWS
-- TOTAL: 8 VIEWS
-- ============================================================


-- ============================================================
-- VIEW 1: PATIENT INFORMATION
-- Combines patient registration and portal account details.
-- ============================================================

CREATE OR REPLACE VIEW vw_patient_information AS
SELECT
    p.patient_id,
    p.user_id,
    p.first_name,
    p.last_name,
    p.date_of_birth,
    p.gender,
    p.phone_number,
    p.email,
    p.residential_address,
    p.emergency_contact_name,
    p.emergency_contact_phone,
    p.blood_group,
    p.registration_date,
    u.username,
    u.account_status
FROM patients p
LEFT JOIN users u
    ON p.user_id = u.user_id;


-- ============================================================
-- VIEW 2: DOCTOR INFORMATION
-- Combines doctors, staff, departments and user accounts.
-- ============================================================

CREATE OR REPLACE VIEW vw_doctor_information AS
SELECT
    d.doctor_id,
    s.staff_id,
    s.first_name,
    s.last_name,
    d.license_number,
    d.specialization,
    d.consultation_fee,
    s.phone_number,
    s.email,
    s.employment_status,
    u.username,
    STRING_AGG(DISTINCT dep.department_name, ', ') AS departments
FROM doctors d
JOIN staff s
    ON d.staff_id = s.staff_id
LEFT JOIN users u
    ON s.user_id = u.user_id
LEFT JOIN user_departments ud
    ON s.user_id = ud.user_id
LEFT JOIN departments dep
    ON ud.department_id = dep.department_id
GROUP BY
    d.doctor_id,
    s.staff_id,
    s.first_name,
    s.last_name,
    d.license_number,
    d.specialization,
    d.consultation_fee,
    s.phone_number,
    s.email,
    s.employment_status,
    u.username;


-- ============================================================
-- VIEW 3: APPOINTMENT DETAILS
-- Displays patient, doctor and department information.
-- ============================================================

CREATE OR REPLACE VIEW vw_appointment_details AS
SELECT
    a.appointment_id,
    a.appointment_date,
    a.start_time,
    a.end_time,
    a.appointment_status,
    a.reason,
    p.patient_id,
    p.first_name || ' ' || p.last_name AS patient_name,
    d.doctor_id,
    s.first_name || ' ' || s.last_name AS doctor_name,
    d.specialization,
    dep.department_name
FROM appointments a
JOIN patients p
    ON a.patient_id = p.patient_id
JOIN doctors d
    ON a.doctor_id = d.doctor_id
JOIN staff s
    ON d.staff_id = s.staff_id
JOIN departments dep
    ON a.department_id = dep.department_id;


-- ============================================================
-- VIEW 4: PATIENT MEDICAL HISTORY
-- Displays clinical records alongside patient and doctor names.
-- ============================================================

CREATE OR REPLACE VIEW vw_patient_medical_history AS
SELECT
    mr.medical_record_id,
    mr.patient_id,
    p.first_name || ' ' || p.last_name AS patient_name,
    mr.doctor_id,
    s.first_name || ' ' || s.last_name AS doctor_name,
    mr.appointment_id,
    mr.admission_id,
    mr.visit_date,
    mr.chief_complaint,
    mr.symptoms,
    mr.diagnosis,
    mr.examination_notes,
    mr.treatment_plan,
    mr.doctor_notes,
    mr.record_status
FROM medical_records mr
JOIN patients p
    ON mr.patient_id = p.patient_id
JOIN doctors d
    ON mr.doctor_id = d.doctor_id
JOIN staff s
    ON d.staff_id = s.staff_id;


-- ============================================================
-- VIEW 5: LABORATORY REQUESTS AND RESULTS
-- Combines laboratory requests, tests and available results.
-- ============================================================

CREATE OR REPLACE VIEW vw_laboratory_details AS
SELECT
    lr.lab_request_id,
    lr.request_date,
    lr.request_status,
    p.patient_id,
    p.first_name || ' ' || p.last_name AS patient_name,
    lt.test_name,
    lri.test_price,
    lri.item_status,
    result.lab_result_id,
    result.result_value,
    result.result_unit,
    result.reference_range,
    result.interpretation,
    result.result_date,
    result.verification_status
FROM lab_requests lr
JOIN patients p
    ON lr.patient_id = p.patient_id
JOIN lab_request_items lri
    ON lr.lab_request_id = lri.lab_request_id
JOIN lab_tests lt
    ON lri.lab_test_id = lt.lab_test_id
LEFT JOIN lab_results result
    ON lri.lab_request_item_id = result.lab_request_item_id;


-- ============================================================
-- VIEW 6: PRESCRIPTION DETAILS
-- Displays prescribed medications and prescribing doctors.
-- ============================================================

CREATE OR REPLACE VIEW vw_prescription_details AS
SELECT
    pr.prescription_id,
    pr.prescription_date,
    pr.prescription_status,
    p.patient_id,
    p.first_name || ' ' || p.last_name AS patient_name,
    d.doctor_id,
    s.first_name || ' ' || s.last_name AS doctor_name,
    m.medication_id,
    m.medication_name,
    m.generic_name,
    pi.dosage,
    pi.frequency,
    pi.duration,
    pi.quantity,
    pi.instructions,
    pi.unit_price,
    pi.quantity * pi.unit_price AS item_total
FROM prescriptions pr
JOIN patients p
    ON pr.patient_id = p.patient_id
JOIN doctors d
    ON pr.doctor_id = d.doctor_id
JOIN staff s
    ON d.staff_id = s.staff_id
JOIN prescription_items pi
    ON pr.prescription_id = pi.prescription_id
JOIN medications m
    ON pi.medication_id = m.medication_id;


-- ============================================================
-- VIEW 7: INVOICE AND PAYMENT SUMMARY
-- Calculates invoice totals, confirmed payments and balances.
-- ============================================================

CREATE OR REPLACE VIEW vw_invoice_payment_summary AS
SELECT
    i.invoice_id,
    i.invoice_number,
    i.patient_id,
    p.first_name || ' ' || p.last_name AS patient_name,
    i.invoice_date,
    i.due_date,
    i.invoice_status,
    COALESCE(items.invoice_total, 0) AS invoice_total,
    COALESCE(payments.amount_paid, 0) AS amount_paid,
    COALESCE(items.invoice_total, 0)
        - COALESCE(payments.amount_paid, 0) AS balance_due
FROM invoices i
JOIN patients p
    ON i.patient_id = p.patient_id
LEFT JOIN (
    SELECT
        invoice_id,
        SUM(total_price) AS invoice_total
    FROM invoice_items
    GROUP BY invoice_id
) items
    ON i.invoice_id = items.invoice_id
LEFT JOIN (
    SELECT
        invoice_id,
        SUM(payment_amount) AS amount_paid
    FROM payments
    WHERE payment_status = 'CONFIRMED'
    GROUP BY invoice_id
) payments
    ON i.invoice_id = payments.invoice_id;


-- ============================================================
-- VIEW 8: ROOM AND ADMISSION STATUS
-- Displays room information and active patient admissions.
-- ============================================================

CREATE OR REPLACE VIEW vw_room_admission_status AS
SELECT
    r.room_id,
    r.room_number,
    r.room_type,
    r.floor_number,
    r.daily_rate,
    r.room_status,
    a.admission_id,
    a.patient_id,
    p.first_name || ' ' || p.last_name AS patient_name,
    a.admission_date,
    a.discharge_date,
    a.admission_status,
    CASE
        WHEN a.admission_status = 'ADMITTED'
            THEN 'CURRENTLY OCCUPIED'
        WHEN r.room_status = 'MAINTENANCE'
            THEN 'UNDER MAINTENANCE'
        ELSE 'AVAILABLE'
    END AS occupancy_description
FROM rooms r
LEFT JOIN admissions a
    ON r.room_id = a.room_id
    AND a.admission_status = 'ADMITTED'
LEFT JOIN patients p
    ON a.patient_id = p.patient_id;


-- ============================================================
-- END OF VIEW CREATION SCRIPT
-- ============================================================