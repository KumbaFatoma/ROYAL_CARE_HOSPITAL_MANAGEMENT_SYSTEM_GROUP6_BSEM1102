-- =====================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 02_constraints.sql
-- ADDITIONAL DATABASE CONSTRAINTS
-- =====================================================

-- 1. PATIENT DATE OF BIRTH VALIDATION
ALTER TABLE patients
ADD CONSTRAINT chk_patient_date_of_birth
CHECK (
    date_of_birth IS NULL
    OR date_of_birth <= CURRENT_DATE
);


-- 2. PATIENT EMAIL UNIQUENESS
CREATE UNIQUE INDEX uq_patients_email
ON patients (LOWER(email))
WHERE email IS NOT NULL;


-- 3. STAFF EMAIL UNIQUENESS
CREATE UNIQUE INDEX uq_staff_email
ON staff (LOWER(email))
WHERE email IS NOT NULL;


-- 4. VALID MEDICATION EXPIRY DATE
ALTER TABLE medications
ADD CONSTRAINT chk_medication_expiry_date
CHECK (
    expiry_date IS NULL
    OR expiry_date >= DATE '2000-01-01'
);


-- =====================================================
-- SECTION 2: APPOINTMENT AND ROOM SAFEGUARDS
-- =====================================================

-- Enable PostgreSQL support for equality operators
-- in GiST indexes.
CREATE EXTENSION IF NOT EXISTS btree_gist;


-- 5. PREVENT OVERLAPPING DOCTOR APPOINTMENTS
ALTER TABLE appointments
ADD CONSTRAINT ex_doctor_appointment_overlap
EXCLUDE USING GIST (
    doctor_id WITH =,
    appointment_date WITH =,
    tsrange(
        appointment_date + start_time,
        appointment_date + end_time,
        '[)'
    ) WITH &&
)
WHERE (
    appointment_status IN ('SCHEDULED', 'CONFIRMED')
);


-- 6. PREVENT DOUBLE BOOKING OF HOSPITAL ROOMS
ALTER TABLE admissions
ADD CONSTRAINT ex_room_active_admission
EXCLUDE USING GIST (
    room_id WITH =
)
WHERE (
    admission_status = 'ADMITTED'
);


-- =====================================================
-- SECTION 3: DOCUMENT AND INVOICE VALIDATION
-- =====================================================

-- 7. VALIDATE INVOICE DUE DATES
ALTER TABLE invoices
ADD CONSTRAINT chk_invoice_due_date
CHECK (
    due_date IS NULL
    OR due_date >= invoice_date::DATE
);


-- 8. ENSURE DOCUMENT TYPE MATCHES ITS SOURCE
ALTER TABLE documents
ADD CONSTRAINT chk_document_type_source
CHECK (
    (document_type = 'MEDICAL_RECORD'
        AND medical_record_id IS NOT NULL)
    OR
    (document_type = 'INVOICE'
        AND invoice_id IS NOT NULL)
    OR
    (document_type = 'RECEIPT'
        AND payment_id IS NOT NULL)
    OR
    (document_type = 'LAB_REPORT'
        AND lab_result_id IS NOT NULL)
);


-- =====================================================
-- SECTION 4: PRESCRIPTION AND LABORATORY SAFEGUARDS
-- =====================================================

-- 9. PREVENT INVALID LABORATORY RESULT DATES
ALTER TABLE lab_results
ADD CONSTRAINT chk_lab_result_date
CHECK (result_date <= CURRENT_TIMESTAMP);


-- 10. ENSURE VERIFIED RESULTS HAVE A VERIFIER
ALTER TABLE lab_results
ADD CONSTRAINT chk_lab_verification_consistency
CHECK (
    (verification_status = 'PENDING'
        AND verified_by IS NULL
        AND verified_at IS NULL)
    OR
    (verification_status IN ('VERIFIED', 'REJECTED')
        AND verified_by IS NOT NULL
        AND verified_at IS NOT NULL)
);


-- 11. PREVENT NEGATIVE PRESCRIPTION QUANTITIES
ALTER TABLE prescription_items
ADD CONSTRAINT chk_prescription_duration_not_empty
CHECK (
    duration IS NULL
    OR LENGTH(TRIM(duration)) > 0
);


-- =====================================================
-- SECTION 5: ADMISSION VALIDATION
-- =====================================================

-- 12. ENSURE ADMISSION STATUS MATCHES DISCHARGE DATE
ALTER TABLE admissions
ADD CONSTRAINT chk_admission_status_discharge
CHECK (
    (admission_status = 'ADMITTED'
        AND discharge_date IS NULL)
    OR
    (admission_status IN ('DISCHARGED', 'TRANSFERRED')
        AND discharge_date IS NOT NULL)
);


-- 13. ENSURE ROOM FLOOR NUMBER IS VALID
ALTER TABLE rooms
ADD CONSTRAINT chk_room_floor_number
CHECK (
    floor_number IS NULL
    OR floor_number >= 0
);

ALTER TABLE admissions
ADD CONSTRAINT chk_admission_status_discharge
CHECK (
    (
        admission_status = 'ADMITTED'
        AND discharge_date IS NULL
    )
    OR
    (
        admission_status IN ('DISCHARGED', 'TRANSFERRED')
        AND discharge_date IS NOT NULL
    )
);