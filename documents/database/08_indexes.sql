-- ============================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 08_indexes.sql
-- PURPOSE: Improve database query performance
-- ============================================================

-- 1. PATIENT SEARCH INDEXES

CREATE INDEX IF NOT EXISTS idx_patients_first_name
ON patients (LOWER(first_name));

CREATE INDEX IF NOT EXISTS idx_patients_last_name
ON patients (LOWER(last_name));

CREATE INDEX IF NOT EXISTS idx_patients_phone
ON patients (phone_number);

CREATE INDEX IF NOT EXISTS idx_patients_registration_date
ON patients (registration_date);


-- 2. STAFF AND DOCTOR INDEXES

CREATE INDEX IF NOT EXISTS idx_staff_first_name
ON staff (LOWER(first_name));

CREATE INDEX IF NOT EXISTS idx_staff_last_name
ON staff (LOWER(last_name));

CREATE INDEX IF NOT EXISTS idx_doctors_specialization
ON doctors (specialization);


-- 3. USER AND ACCESS MANAGEMENT INDEXES

CREATE INDEX IF NOT EXISTS idx_user_roles_role_id
ON user_roles (role_id);

CREATE INDEX IF NOT EXISTS idx_user_departments_department_id
ON user_departments (department_id);


-- 4. APPOINTMENT INDEXES

CREATE INDEX IF NOT EXISTS idx_appointments_patient_date
ON appointments (patient_id, appointment_date);

CREATE INDEX IF NOT EXISTS idx_appointments_doctor_date
ON appointments (doctor_id, appointment_date);

CREATE INDEX IF NOT EXISTS idx_appointments_department
ON appointments (department_id);

CREATE INDEX IF NOT EXISTS idx_appointments_status_date
ON appointments (appointment_status, appointment_date);


-- 5. ADMISSION AND ROOM INDEXES

CREATE INDEX IF NOT EXISTS idx_admissions_patient
ON admissions (patient_id);

CREATE INDEX IF NOT EXISTS idx_admissions_doctor
ON admissions (doctor_id);

CREATE INDEX IF NOT EXISTS idx_admissions_room_status
ON admissions (room_id, admission_status);


-- 6. MEDICAL RECORD INDEXES

CREATE INDEX IF NOT EXISTS idx_medical_records_patient_date
ON medical_records (patient_id, visit_date DESC);

CREATE INDEX IF NOT EXISTS idx_medical_records_doctor
ON medical_records (doctor_id);


-- 7. LABORATORY INDEXES

CREATE INDEX IF NOT EXISTS idx_lab_requests_patient_date
ON lab_requests (patient_id, request_date DESC);

CREATE INDEX IF NOT EXISTS idx_lab_requests_doctor
ON lab_requests (doctor_id);

CREATE INDEX IF NOT EXISTS idx_lab_request_items_test
ON lab_request_items (lab_test_id);

CREATE INDEX IF NOT EXISTS idx_lab_results_performed_by
ON lab_results (performed_by);


-- 8. PHARMACY AND PRESCRIPTION INDEXES

CREATE INDEX IF NOT EXISTS idx_prescriptions_patient_date
ON prescriptions (patient_id, prescription_date DESC);

CREATE INDEX IF NOT EXISTS idx_prescriptions_doctor
ON prescriptions (doctor_id);

CREATE INDEX IF NOT EXISTS idx_prescription_items_medication
ON prescription_items (medication_id);

CREATE INDEX IF NOT EXISTS idx_medications_name
ON medications (LOWER(medication_name));

CREATE INDEX IF NOT EXISTS idx_medications_expiry
ON medications (expiry_date);


-- 9. BILLING AND PAYMENT INDEXES

CREATE INDEX IF NOT EXISTS idx_invoices_patient_date
ON invoices (patient_id, invoice_date DESC);

CREATE INDEX IF NOT EXISTS idx_invoices_status
ON invoices (invoice_status);

CREATE INDEX IF NOT EXISTS idx_invoice_items_invoice
ON invoice_items (invoice_id);

CREATE INDEX IF NOT EXISTS idx_payments_invoice_date
ON payments (invoice_id, payment_date DESC);

CREATE INDEX IF NOT EXISTS idx_payments_status
ON payments (payment_status);


-- 10. AUDIT LOG INDEXES

CREATE INDEX IF NOT EXISTS idx_audit_logs_user_date
ON audit_logs (user_id, action_timestamp DESC);

CREATE INDEX IF NOT EXISTS idx_audit_logs_table_record
ON audit_logs (table_name, record_id);

CREATE INDEX IF NOT EXISTS idx_audit_logs_timestamp
ON audit_logs (action_timestamp DESC);


-- 11. DOCUMENT INDEXES

CREATE INDEX IF NOT EXISTS idx_documents_patient_date
ON documents (patient_id, generated_at DESC);

CREATE INDEX IF NOT EXISTS idx_documents_type
ON documents (document_type);


-- ============================================================
-- END OF INDEX SCRIPT
-- ============================================================