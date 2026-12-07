-- =====================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- DATABASE: royal_care_hms
-- FILE: 01_create_tables.sql
-- SECTION 1: FOUNDATION TABLES
-- =====================================================

-- TABLE 1: USERS
CREATE TABLE users (
    user_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    email VARCHAR(150) UNIQUE,
    account_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,

    CONSTRAINT chk_users_account_status
        CHECK (account_status IN ('ACTIVE', 'INACTIVE', 'LOCKED'))
);


-- TABLE 2: ROLES
CREATE TABLE roles (
    role_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL UNIQUE,
    description TEXT
);


-- TABLE 3: DEPARTMENTS
CREATE TABLE departments (
    department_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    location VARCHAR(150),
    contact_number VARCHAR(30)
);


-- =====================================================
-- SECTION 2: USER ROLE AND DEPARTMENT ASSIGNMENTS
-- =====================================================

-- TABLE 4: USER_ROLES
CREATE TABLE user_roles (
    user_role_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL,
    role_id BIGINT NOT NULL,
    assigned_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    assigned_by BIGINT,

    CONSTRAINT fk_user_roles_user
        FOREIGN KEY (user_id) REFERENCES users(user_id),

    CONSTRAINT fk_user_roles_role
        FOREIGN KEY (role_id) REFERENCES roles(role_id),

    CONSTRAINT fk_user_roles_assigned_by
        FOREIGN KEY (assigned_by) REFERENCES users(user_id),

    CONSTRAINT uq_user_role
        UNIQUE (user_id, role_id)
);


-- TABLE 5: USER_DEPARTMENTS
CREATE TABLE user_departments (
    user_department_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL,
    department_id BIGINT NOT NULL,
    assigned_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_user_departments_user
        FOREIGN KEY (user_id) REFERENCES users(user_id),

    CONSTRAINT fk_user_departments_department
        FOREIGN KEY (department_id) REFERENCES departments(department_id),

    CONSTRAINT uq_user_department
        UNIQUE (user_id, department_id)
);


-- =====================================================
-- SECTION 3: PATIENT AND STAFF MANAGEMENT
-- =====================================================

-- TABLE 6: PATIENTS
CREATE TABLE patients (
    patient_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT UNIQUE,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    date_of_birth DATE,
    gender VARCHAR(30),
    phone_number VARCHAR(30),
    email VARCHAR(150),
    residential_address TEXT,
    emergency_contact_name VARCHAR(150),
    emergency_contact_phone VARCHAR(30),
    blood_group VARCHAR(5),
    registration_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_patients_user
        FOREIGN KEY (user_id) REFERENCES users(user_id)
);


-- TABLE 7: STAFF
CREATE TABLE staff (
    staff_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT NOT NULL UNIQUE,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    gender VARCHAR(30),
    phone_number VARCHAR(30),
    email VARCHAR(150),
    employment_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    hire_date DATE NOT NULL DEFAULT CURRENT_DATE,

    CONSTRAINT fk_staff_user
        FOREIGN KEY (user_id) REFERENCES users(user_id),

    CONSTRAINT chk_staff_employment_status
        CHECK (employment_status IN ('ACTIVE', 'INACTIVE', 'ON_LEAVE', 'TERMINATED'))
);


-- TABLE 8: DOCTORS
CREATE TABLE doctors (
    doctor_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    staff_id BIGINT NOT NULL UNIQUE,
    license_number VARCHAR(100) NOT NULL UNIQUE,
    specialization VARCHAR(150) NOT NULL,
    consultation_fee NUMERIC(12, 2) NOT NULL DEFAULT 0,

    CONSTRAINT fk_doctors_staff
        FOREIGN KEY (staff_id) REFERENCES staff(staff_id),

    CONSTRAINT chk_doctors_consultation_fee
        CHECK (consultation_fee >= 0)
);


-- TABLE 9: NURSES
CREATE TABLE nurses (
    nurse_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    staff_id BIGINT NOT NULL UNIQUE,
    license_number VARCHAR(100) NOT NULL UNIQUE,
    qualification VARCHAR(150),

    CONSTRAINT fk_nurses_staff
        FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
);


-- =====================================================
-- SECTION 4: HOSPITAL ROOM MANAGEMENT
-- =====================================================

-- TABLE 10: ROOMS
CREATE TABLE rooms (
    room_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    room_number VARCHAR(20) NOT NULL UNIQUE,
    room_type VARCHAR(50) NOT NULL,
    floor_number INTEGER,
    daily_rate NUMERIC(12, 2) NOT NULL DEFAULT 0,
    room_status VARCHAR(20) NOT NULL DEFAULT 'AVAILABLE',
    description TEXT,

    CONSTRAINT chk_rooms_daily_rate
        CHECK (daily_rate >= 0),

    CONSTRAINT chk_rooms_status
        CHECK (room_status IN ('AVAILABLE', 'OCCUPIED', 'MAINTENANCE'))
);


-- =====================================================
-- SECTION 5: APPOINTMENT MANAGEMENT
-- =====================================================

-- TABLE 11: APPOINTMENTS
CREATE TABLE appointments (
    appointment_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id BIGINT NOT NULL,
    doctor_id BIGINT NOT NULL,
    department_id BIGINT NOT NULL,
    appointment_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    reason TEXT,
    appointment_status VARCHAR(20) NOT NULL DEFAULT 'SCHEDULED',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_appointments_patient
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id),

    CONSTRAINT fk_appointments_doctor
        FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),

    CONSTRAINT fk_appointments_department
        FOREIGN KEY (department_id) REFERENCES departments(department_id),

    CONSTRAINT chk_appointment_time
        CHECK (end_time > start_time),

    CONSTRAINT chk_appointment_status
        CHECK (appointment_status IN (
            'SCHEDULED',
            'CONFIRMED',
            'COMPLETED',
            'CANCELLED',
            'NO_SHOW'
        ))
);


-- =====================================================
-- SECTION 6: PATIENT ADMISSION MANAGEMENT
-- =====================================================

-- TABLE 12: ADMISSIONS
CREATE TABLE admissions (
    admission_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id BIGINT NOT NULL,
    room_id BIGINT NOT NULL,
    doctor_id BIGINT NOT NULL,
    admission_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    discharge_date TIMESTAMP,
    admission_reason TEXT NOT NULL,
    admission_status VARCHAR(20) NOT NULL DEFAULT 'ADMITTED',

    CONSTRAINT fk_admissions_patient
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id),

    CONSTRAINT fk_admissions_room
        FOREIGN KEY (room_id) REFERENCES rooms(room_id),

    CONSTRAINT fk_admissions_doctor
        FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),

    CONSTRAINT chk_admission_status
        CHECK (admission_status IN (
            'ADMITTED',
            'DISCHARGED',
            'TRANSFERRED'
        )),

    CONSTRAINT chk_admission_dates
        CHECK (
            discharge_date IS NULL
            OR discharge_date >= admission_date
        )
);


-- =====================================================
-- SECTION 7: MEDICAL RECORD MANAGEMENT
-- =====================================================

-- TABLE 13: MEDICAL_RECORDS
CREATE TABLE medical_records (
    medical_record_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id BIGINT NOT NULL,
    doctor_id BIGINT NOT NULL,
    appointment_id BIGINT,
    admission_id BIGINT,
    visit_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    chief_complaint TEXT,
    symptoms TEXT,
    diagnosis TEXT,
    examination_notes TEXT,
    treatment_plan TEXT,
    doctor_notes TEXT,
    record_status VARCHAR(20) NOT NULL DEFAULT 'DRAFT',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_medical_records_patient
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id),

    CONSTRAINT fk_medical_records_doctor
        FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),

    CONSTRAINT fk_medical_records_appointment
        FOREIGN KEY (appointment_id) REFERENCES appointments(appointment_id),

    CONSTRAINT fk_medical_records_admission
        FOREIGN KEY (admission_id) REFERENCES admissions(admission_id),

    CONSTRAINT chk_medical_record_status
        CHECK (record_status IN ('DRAFT', 'FINALIZED'))
);


-- =====================================================
-- SECTION 8: LABORATORY MANAGEMENT
-- =====================================================

-- TABLE 14: LAB_TESTS
CREATE TABLE lab_tests (
    lab_test_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    test_name VARCHAR(150) NOT NULL UNIQUE,
    test_category VARCHAR(100),
    description TEXT,
    test_price NUMERIC(12, 2) NOT NULL DEFAULT 0,
    normal_range TEXT,
    preparation_instructions TEXT,
    test_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',

    CONSTRAINT chk_lab_test_price
        CHECK (test_price >= 0),

    CONSTRAINT chk_lab_test_status
        CHECK (test_status IN ('ACTIVE', 'INACTIVE'))
);


-- =====================================================
-- SECTION 9: LABORATORY REQUESTS
-- =====================================================

-- TABLE 15: LAB_REQUESTS
CREATE TABLE lab_requests (
    lab_request_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id BIGINT NOT NULL,
    doctor_id BIGINT NOT NULL,
    medical_record_id BIGINT,
    request_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    request_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    clinical_notes TEXT,

    CONSTRAINT fk_lab_requests_patient
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id),

    CONSTRAINT fk_lab_requests_doctor
        FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),

    CONSTRAINT fk_lab_requests_medical_record
        FOREIGN KEY (medical_record_id)
        REFERENCES medical_records(medical_record_id),

    CONSTRAINT chk_lab_request_status
        CHECK (request_status IN (
            'PENDING',
            'IN_PROGRESS',
            'COMPLETED',
            'CANCELLED'
        ))
);


-- =====================================================
-- SECTION 10: INDIVIDUAL LABORATORY TEST REQUESTS
-- =====================================================

-- TABLE 16: LAB_REQUEST_ITEMS
CREATE TABLE lab_request_items (
    lab_request_item_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    lab_request_id BIGINT NOT NULL,
    lab_test_id BIGINT NOT NULL,
    test_price NUMERIC(12, 2) NOT NULL,
    item_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_lab_items_request
        FOREIGN KEY (lab_request_id)
        REFERENCES lab_requests(lab_request_id),

    CONSTRAINT fk_lab_items_test
        FOREIGN KEY (lab_test_id)
        REFERENCES lab_tests(lab_test_id),

    CONSTRAINT uq_lab_request_test
        UNIQUE (lab_request_id, lab_test_id),

    CONSTRAINT chk_lab_item_price
        CHECK (test_price >= 0),

    CONSTRAINT chk_lab_item_status
        CHECK (item_status IN (
            'PENDING',
            'IN_PROGRESS',
            'COMPLETED',
            'CANCELLED'
        ))
);


-- =====================================================
-- SECTION 11: LABORATORY RESULTS
-- =====================================================

-- TABLE 17: LAB_RESULTS
CREATE TABLE lab_results (
    lab_result_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    lab_request_item_id BIGINT NOT NULL UNIQUE,
    performed_by BIGINT NOT NULL,
    result_value TEXT NOT NULL,
    result_unit VARCHAR(50),
    reference_range VARCHAR(150),
    interpretation TEXT,
    result_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    verification_status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    verified_by BIGINT,
    verified_at TIMESTAMP,

    CONSTRAINT fk_lab_results_request_item
        FOREIGN KEY (lab_request_item_id)
        REFERENCES lab_request_items(lab_request_item_id),

    CONSTRAINT fk_lab_results_performed_by
        FOREIGN KEY (performed_by)
        REFERENCES staff(staff_id),

    CONSTRAINT fk_lab_results_verified_by
        FOREIGN KEY (verified_by)
        REFERENCES staff(staff_id),

    CONSTRAINT chk_lab_result_verification
        CHECK (verification_status IN (
            'PENDING',
            'VERIFIED',
            'REJECTED'
        )),

    CONSTRAINT chk_lab_result_verification_details
        CHECK (
            (verification_status = 'PENDING'
                AND verified_by IS NULL
                AND verified_at IS NULL)
            OR
            (verification_status IN ('VERIFIED', 'REJECTED')
                AND verified_by IS NOT NULL
                AND verified_at IS NOT NULL)
        )
);


-- =====================================================
-- SECTION 12: PHARMACY MANAGEMENT
-- =====================================================

-- TABLE 18: MEDICATIONS
CREATE TABLE medications (
    medication_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    medication_name VARCHAR(150) NOT NULL,
    generic_name VARCHAR(150),
    medication_category VARCHAR(100),
    manufacturer VARCHAR(150),
    dosage_form VARCHAR(50),
    strength VARCHAR(100),
    unit_price NUMERIC(12, 2) NOT NULL DEFAULT 0,
    stock_quantity INTEGER NOT NULL DEFAULT 0,
    reorder_level INTEGER NOT NULL DEFAULT 10,
    expiry_date DATE,
    medication_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_medication_unit_price
        CHECK (unit_price >= 0),

    CONSTRAINT chk_medication_stock
        CHECK (stock_quantity >= 0),

    CONSTRAINT chk_medication_reorder_level
        CHECK (reorder_level >= 0),

    CONSTRAINT chk_medication_status
        CHECK (medication_status IN ('ACTIVE', 'INACTIVE'))
);


-- =====================================================
-- SECTION 13: PRESCRIPTION MANAGEMENT
-- =====================================================

-- TABLE 19: PRESCRIPTIONS
CREATE TABLE prescriptions (
    prescription_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id BIGINT NOT NULL,
    doctor_id BIGINT NOT NULL,
    medical_record_id BIGINT,
    prescription_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    prescription_notes TEXT,
    prescription_status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',

    CONSTRAINT fk_prescriptions_patient
        FOREIGN KEY (patient_id) REFERENCES patients(patient_id),

    CONSTRAINT fk_prescriptions_doctor
        FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),

    CONSTRAINT fk_prescriptions_medical_record
        FOREIGN KEY (medical_record_id)
        REFERENCES medical_records(medical_record_id),

    CONSTRAINT chk_prescription_status
        CHECK (prescription_status IN (
            'ACTIVE',
            'COMPLETED',
            'CANCELLED'
        ))
);


-- =====================================================
-- SECTION 14: PRESCRIPTION ITEMS
-- =====================================================

-- TABLE 20: PRESCRIPTION_ITEMS
CREATE TABLE prescription_items (
    prescription_item_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    prescription_id BIGINT NOT NULL,
    medication_id BIGINT NOT NULL,
    dosage VARCHAR(100) NOT NULL,
    frequency VARCHAR(100) NOT NULL,
    duration VARCHAR(100),
    quantity INTEGER NOT NULL,
    instructions TEXT,
    unit_price NUMERIC(12, 2) NOT NULL,

    CONSTRAINT fk_prescription_items_prescription
        FOREIGN KEY (prescription_id)
        REFERENCES prescriptions(prescription_id),

    CONSTRAINT fk_prescription_items_medication
        FOREIGN KEY (medication_id)
        REFERENCES medications(medication_id),

    CONSTRAINT chk_prescription_item_quantity
        CHECK (quantity > 0),

    CONSTRAINT chk_prescription_item_price
        CHECK (unit_price >= 0)
);


-- =====================================================
-- SECTION 15: BILLING AND INVOICE MANAGEMENT
-- =====================================================

-- TABLE 21: INVOICES
CREATE TABLE invoices (
    invoice_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    invoice_number VARCHAR(50) NOT NULL UNIQUE,
    patient_id BIGINT NOT NULL,
    invoice_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    due_date DATE,
    invoice_status VARCHAR(20) NOT NULL DEFAULT 'UNPAID',
    notes TEXT,

    CONSTRAINT fk_invoices_patient
        FOREIGN KEY (patient_id)
        REFERENCES patients(patient_id),

    CONSTRAINT chk_invoice_status
        CHECK (invoice_status IN (
            'UNPAID',
            'PARTIALLY_PAID',
            'PAID',
            'CANCELLED'
        ))
);


-- =====================================================
-- SECTION 16: INDIVIDUAL INVOICE ITEMS
-- =====================================================

-- TABLE 22: INVOICE_ITEMS
CREATE TABLE invoice_items (
    invoice_item_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    invoice_id BIGINT NOT NULL,
    item_description VARCHAR(255) NOT NULL,
    item_category VARCHAR(100) NOT NULL,
    quantity INTEGER NOT NULL DEFAULT 1,
    unit_price NUMERIC(12, 2) NOT NULL,
    total_price NUMERIC(12, 2)
        GENERATED ALWAYS AS (quantity * unit_price) STORED,

    CONSTRAINT fk_invoice_items_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id),

    CONSTRAINT chk_invoice_item_quantity
        CHECK (quantity > 0),

    CONSTRAINT chk_invoice_item_unit_price
        CHECK (unit_price >= 0)
);


-- =====================================================
-- SECTION 17: PAYMENT MANAGEMENT
-- =====================================================

-- TABLE 23: PAYMENTS
CREATE TABLE payments (
    payment_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    invoice_id BIGINT NOT NULL,
    received_by BIGINT NOT NULL,
    payment_reference VARCHAR(100) UNIQUE,
    payment_amount NUMERIC(12, 2) NOT NULL,
    payment_method VARCHAR(30) NOT NULL,
    payment_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payment_status VARCHAR(20) NOT NULL DEFAULT 'CONFIRMED',
    notes TEXT,

    CONSTRAINT fk_payments_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id),

    CONSTRAINT fk_payments_received_by
        FOREIGN KEY (received_by)
        REFERENCES staff(staff_id),

    CONSTRAINT chk_payment_amount
        CHECK (payment_amount > 0),

    CONSTRAINT chk_payment_method
        CHECK (payment_method IN (
            'CASH',
            'BANK_TRANSFER',
            'MOBILE_MONEY',
            'CARD'
        )),

    CONSTRAINT chk_payment_status
        CHECK (payment_status IN (
            'PENDING',
            'CONFIRMED',
            'FAILED',
            'REFUNDED'
        ))
);


-- =====================================================
-- SECTION 18: SYSTEM AUDIT LOGS
-- =====================================================

-- TABLE 24: AUDIT_LOGS
CREATE TABLE audit_logs (
    audit_log_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id BIGINT,
    action VARCHAR(100) NOT NULL,
    table_name VARCHAR(100),
    record_id BIGINT,
    action_details JSONB,
    ip_address VARCHAR(45),
    action_timestamp TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_audit_logs_user
        FOREIGN KEY (user_id)
        REFERENCES users(user_id)
        ON DELETE SET NULL
);


-- =====================================================
-- SECTION 19: DOCUMENT MANAGEMENT
-- =====================================================

-- TABLE 25: DOCUMENTS
CREATE TABLE documents (
    document_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    patient_id BIGINT NOT NULL,
    generated_by BIGINT NOT NULL,
    medical_record_id BIGINT,
    invoice_id BIGINT,
    payment_id BIGINT,
    lab_result_id BIGINT,
    document_type VARCHAR(50) NOT NULL,
    document_name VARCHAR(255) NOT NULL,
    file_path TEXT NOT NULL,
    file_format VARCHAR(20) NOT NULL DEFAULT 'PDF',
    generated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_documents_patient
        FOREIGN KEY (patient_id)
        REFERENCES patients(patient_id),

    CONSTRAINT fk_documents_generated_by
        FOREIGN KEY (generated_by)
        REFERENCES users(user_id),

    CONSTRAINT fk_documents_medical_record
        FOREIGN KEY (medical_record_id)
        REFERENCES medical_records(medical_record_id),

    CONSTRAINT fk_documents_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id),

    CONSTRAINT fk_documents_payment
        FOREIGN KEY (payment_id)
        REFERENCES payments(payment_id),

    CONSTRAINT fk_documents_lab_result
        FOREIGN KEY (lab_result_id)
        REFERENCES lab_results(lab_result_id),

    CONSTRAINT chk_document_type
        CHECK (document_type IN (
            'MEDICAL_RECORD',
            'INVOICE',
            'RECEIPT',
            'LAB_REPORT'
        )),

    CONSTRAINT chk_document_format
        CHECK (file_format IN ('PDF', 'DOCX', 'PNG', 'JPG')),

    CONSTRAINT chk_document_source
        CHECK (
            (medical_record_id IS NOT NULL)::INTEGER +
            (invoice_id IS NOT NULL)::INTEGER +
            (payment_id IS NOT NULL)::INTEGER +
            (lab_result_id IS NOT NULL)::INTEGER = 1
        )
);