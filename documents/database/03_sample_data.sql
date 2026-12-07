-- ============================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 03_sample_data.sql
-- FICTIONAL DEMONSTRATION DATA
-- TARGET: 719 RECORDS ACROSS 25 TABLES
--
-- Run ONCE, after 01_create_tables.sql and 02_constraints.sql.
-- This script assumes all 25 tables are empty.
-- All names and records are fictional.
--
-- Password hashes below are placeholders, NOT valid hashes.
-- The Python application must generate real password hashes.
-- ============================================================

BEGIN;

-- ============================================================
-- 1. ROLES (8)
-- ============================================================

INSERT INTO roles (role_name, description) VALUES
('ADMINISTRATOR', 'System administration and configuration'),
('DOCTOR', 'Clinical consultation and medical records'),
('PATIENT', 'Patient portal access'),
('RECEPTIONIST', 'Patient registration and appointment management'),
('NURSE', 'Nursing care and patient monitoring'),
('PHARMACIST', 'Medication inventory and dispensing'),
('ACCOUNTANT', 'Invoices, payments and financial reporting'),
('LABORATORY_STAFF', 'Laboratory investigations and results');


-- ============================================================
-- 2. DEPARTMENTS (20)
-- ============================================================

INSERT INTO departments
(department_name, description, location, contact_number)
VALUES
('General Medicine', 'General medical consultation', 'Ground Floor', '076100001'),
('Paediatrics', 'Healthcare for infants and children', 'First Floor', '076100002'),
('Surgery', 'Surgical consultation and procedures', 'Second Floor', '076100003'),
('Obstetrics and Gynaecology', 'Maternal and reproductive healthcare', 'First Floor', '076100004'),
('Cardiology', 'Heart and cardiovascular healthcare', 'Second Floor', '076100005'),
('Neurology', 'Nervous system healthcare', 'Second Floor', '076100006'),
('Dermatology', 'Skin, hair and nail healthcare', 'Ground Floor', '076100007'),
('Orthopaedics', 'Bone and joint healthcare', 'Ground Floor', '076100008'),
('Emergency Medicine', 'Emergency medical care', 'Ground Floor', '076100009'),
('Laboratory', 'Medical laboratory investigations', 'Ground Floor', '076100010'),
('Pharmacy', 'Medication management and dispensing', 'Ground Floor', '076100011'),
('Radiology', 'Medical imaging services', 'Ground Floor', '076100012'),
('Dentistry', 'Oral and dental healthcare', 'First Floor', '076100013'),
('Ophthalmology', 'Eye healthcare', 'First Floor', '076100014'),
('Psychiatry', 'Mental and behavioural healthcare', 'Second Floor', '076100015'),
('Urology', 'Urinary tract healthcare', 'Second Floor', '076100016'),
('Oncology', 'Cancer diagnosis and treatment', 'Second Floor', '076100017'),
('ENT', 'Ear, nose and throat healthcare', 'First Floor', '076100018'),
('Nutrition and Dietetics', 'Nutrition assessment and care', 'Ground Floor', '076100019'),
('Physiotherapy', 'Physical rehabilitation and therapy', 'Ground Floor', '076100020');


-- ============================================================
-- 3. USERS (30)
-- 25 staff accounts and 5 patient portal accounts
-- ============================================================

INSERT INTO users (username, password_hash, email)
SELECT
    CASE
        WHEN n <= 15 THEN 'rcdoctor' || LPAD(n::TEXT, 2, '0')
        ELSE 'rcnurse' || LPAD((n - 15)::TEXT, 2, '0')
    END,
    'DEMO_ONLY_NOT_A_REAL_PASSWORD_HASH',
    CASE
        WHEN n <= 15 THEN
            'rcdoctor' || LPAD(n::TEXT, 2, '0') || '@royalcare.test'
        ELSE
            'rcnurse' || LPAD((n - 15)::TEXT, 2, '0') || '@royalcare.test'
    END
FROM generate_series(1, 25) AS n

UNION ALL

SELECT
    'patientportal' || LPAD(n::TEXT, 2, '0'),
    'DEMO_ONLY_NOT_A_REAL_PASSWORD_HASH',
    'patientportal' || LPAD(n::TEXT, 2, '0') || '@royalcare.test'
FROM generate_series(1, 5) AS n;


-- ============================================================
-- 4. USER ROLE ASSIGNMENTS (31)
-- ============================================================

INSERT INTO user_roles (user_id, role_id)
SELECT u.user_id, r.role_id
FROM users u
JOIN roles r ON r.role_name =
    CASE
        WHEN u.username LIKE 'rcdoctor%' THEN 'DOCTOR'
        WHEN u.username LIKE 'rcnurse%' THEN 'NURSE'
        ELSE 'PATIENT'
    END;

-- One doctor also has an authorised administrator role.
-- This demonstrates multiple assigned roles.

INSERT INTO user_roles (user_id, role_id)
SELECT u.user_id, r.role_id
FROM users u
CROSS JOIN roles r
WHERE u.username = 'rcdoctor01'
AND r.role_name = 'ADMINISTRATOR';


-- ============================================================
-- 5. USER DEPARTMENT ASSIGNMENTS (25)
-- ============================================================

WITH staff_users AS (
    SELECT
        user_id,
        ROW_NUMBER() OVER (ORDER BY username) AS rn
    FROM users
    WHERE username LIKE 'rcdoctor%'
       OR username LIKE 'rcnurse%'
)
INSERT INTO user_departments (user_id, department_id)
SELECT
    su.user_id,
    d.department_id
FROM staff_users su
JOIN departments d
    ON d.department_id = (
        SELECT department_id
        FROM departments
        ORDER BY department_id
        OFFSET ((su.rn - 1) % 20)
        LIMIT 1
    );


-- ============================================================
-- 6. PATIENTS (20)
-- First 5 have patient portal accounts.
-- Remaining 15 are registered without portal accounts.
-- ============================================================

INSERT INTO patients (
    user_id, first_name, last_name, date_of_birth,
    gender, phone_number, email, residential_address,
    emergency_contact_name, emergency_contact_phone,
    blood_group
)
SELECT
    CASE
        WHEN n <= 5 THEN (
            SELECT user_id
            FROM users
            WHERE username = 'patientportal' || LPAD(n::TEXT, 2, '0')
        )
        ELSE NULL
    END,
    (ARRAY[
        'Amara','Joseph','Fatmata','Mohamed','Hawa',
        'Ibrahim','Mariama','Samuel','Isata','Abdul',
        'Adama','Kadiatu','Daniel','Mabinty','Alusine',
        'Fatu','Michael','Zainab','Sorie','Yatta'
    ]::TEXT[])[n],
    (ARRAY[
        'Kamara','Sesay','Koroma','Bangura','Conteh',
        'Turay','Kallon','Dumbuya','Jalloh','Sankoh',
        'Mansaray','Kargbo','Tucker','Foray','Gbla',
        'Kanu','Cole','Fofanah','Sillah','Bah'
    ]::TEXT[])[n],
    DATE '1980-01-01' + (n * 450),
    CASE WHEN n % 2 = 0 THEN 'FEMALE' ELSE 'MALE' END,
    '07620' || LPAD(n::TEXT, 5, '0'),
    'patient' || LPAD(n::TEXT, 2, '0') || '@demo.royalcare.test',
    CASE WHEN n % 2 = 0 THEN 'Wilkinson Road, Freetown'
         ELSE 'Congo Cross, Freetown' END,
    'Emergency Contact ' || n,
    '07730' || LPAD(n::TEXT, 5, '0'),
    (ARRAY['A+','B+','O+','AB+','A-','O-']::TEXT[])[((n - 1) % 6) + 1]
FROM generate_series(1, 20) AS n;


-- ============================================================
-- 7. STAFF (25)
-- ============================================================

INSERT INTO staff (
    user_id, first_name, last_name, gender,
    phone_number, email, employment_status, hire_date
)
SELECT
    u.user_id,
    (ARRAY[
        'David','Mary','James','Sarah','Peter',
        'Esther','John','Grace','Samuel','Rebecca',
        'Joseph','Hannah','Michael','Martha','Daniel',
        'Abigail','Patrick','Elizabeth','Robert','Ruth',
        'Francis','Janet','Andrew','Priscilla','Edward'
    ]::TEXT[])[n],
    (ARRAY[
        'Kamara','Sesay','Koroma','Bangura','Conteh',
        'Turay','Kallon','Dumbuya','Jalloh','Sankoh',
        'Mansaray','Kargbo','Tucker','Foray','Gbla',
        'Kanu','Cole','Fofanah','Sillah','Bah',
        'Caulker','Williams','Johnson','Thorpe','Sheriff'
    ]::TEXT[])[n],
    CASE WHEN n % 2 = 0 THEN 'FEMALE' ELSE 'MALE' END,
    '07650' || LPAD(n::TEXT, 5, '0'),
    u.email,
    'ACTIVE',
    DATE '2020-01-01' + (n * 30)
FROM generate_series(1, 25) AS n
JOIN users u ON u.username =
    CASE
        WHEN n <= 15 THEN 'rcdoctor' || LPAD(n::TEXT, 2, '0')
        ELSE 'rcnurse' || LPAD((n - 15)::TEXT, 2, '0')
    END;


-- ============================================================
-- 8. DOCTORS (15)
-- ============================================================

INSERT INTO doctors (
    staff_id, license_number, specialization, consultation_fee
)
SELECT
    s.staff_id,
    'RC-MD-2026-' || LPAD(n::TEXT, 3, '0'),
    (ARRAY[
        'General Medicine','Paediatrics','Surgery',
        'Obstetrics and Gynaecology','Cardiology',
        'Neurology','Dermatology','Orthopaedics',
        'Emergency Medicine','General Medicine',
        'Paediatrics','Surgery','Cardiology',
        'General Medicine','Orthopaedics'
    ]::TEXT[])[n],
    100 + (n * 10)
FROM generate_series(1, 15) AS n
JOIN users u
    ON u.username = 'rcdoctor' || LPAD(n::TEXT, 2, '0')
JOIN staff s ON s.user_id = u.user_id;


-- ============================================================
-- 9. NURSES (10)
-- ============================================================

INSERT INTO nurses (staff_id, license_number, qualification)
SELECT
    s.staff_id,
    'RC-RN-2026-' || LPAD(n::TEXT, 3, '0'),
    CASE WHEN n % 2 = 0
         THEN 'Registered Nurse'
         ELSE 'Diploma in Nursing' END
FROM generate_series(1, 10) AS n
JOIN users u
    ON u.username = 'rcnurse' || LPAD(n::TEXT, 2, '0')
JOIN staff s ON s.user_id = u.user_id;


-- ============================================================
-- 10. ROOMS (25)
-- ============================================================

INSERT INTO rooms (
    room_number, room_type, floor_number,
    daily_rate, room_status, description
)
SELECT
    'RC-' || LPAD(n::TEXT, 3, '0'),
    CASE
        WHEN n % 3 = 0 THEN 'PRIVATE'
        WHEN n % 3 = 1 THEN 'GENERAL'
        ELSE 'SEMI_PRIVATE'
    END,
    (n - 1) % 4,
    CASE
        WHEN n % 3 = 0 THEN 250
        WHEN n % 3 = 1 THEN 100
        ELSE 175
    END,
    CASE WHEN n BETWEEN 11 AND 20
         THEN 'OCCUPIED'
         ELSE 'AVAILABLE' END,
    'Demonstration hospital room ' || n
FROM generate_series(1, 25) AS n;


-- ============================================================
-- 11. APPOINTMENTS (40)
-- ============================================================

INSERT INTO appointments (
    patient_id, doctor_id, department_id,
    appointment_date, start_time, end_time,
    reason, appointment_status
)
SELECT
    (SELECT patient_id FROM patients
     ORDER BY patient_id OFFSET ((n - 1) % 20) LIMIT 1),

    (SELECT doctor_id FROM doctors
     ORDER BY doctor_id OFFSET ((n - 1) % 15) LIMIT 1),

    (SELECT department_id FROM departments
     ORDER BY department_id OFFSET ((n - 1) % 20) LIMIT 1),

    CASE
        WHEN n <= 20 THEN DATE '2026-10-01' + (n - 1)
        ELSE DATE '2026-12-01' + (n - 21)
    END,

    TIME '09:00' + (((n - 1) % 4) * INTERVAL '1 hour'),
    TIME '10:00' + (((n - 1) % 4) * INTERVAL '1 hour'),

    'Demonstration consultation ' || n,

    CASE WHEN n <= 20 THEN 'COMPLETED'
         ELSE 'SCHEDULED' END
FROM generate_series(1, 40) AS n;


-- ============================================================
-- 12. ADMISSIONS (20)
-- First 10 discharged; next 10 currently admitted.
-- ============================================================

INSERT INTO admissions (
    patient_id, room_id, doctor_id,
    admission_date, discharge_date,
    admission_reason, admission_status
)
SELECT
    (SELECT patient_id FROM patients
     ORDER BY patient_id OFFSET (n - 1) LIMIT 1),

    (SELECT room_id FROM rooms
     ORDER BY room_id OFFSET (n - 1) LIMIT 1),

    (SELECT doctor_id FROM doctors
     ORDER BY doctor_id OFFSET ((n - 1) % 15) LIMIT 1),

    TIMESTAMP '2026-10-01 10:00:00' + (n * INTERVAL '1 day'),

    CASE WHEN n <= 10
         THEN TIMESTAMP '2026-10-04 10:00:00' + (n * INTERVAL '1 day')
         ELSE NULL END,

    'Demonstration admission ' || n,

    CASE WHEN n <= 10 THEN 'DISCHARGED'
         ELSE 'ADMITTED' END
FROM generate_series(1, 20) AS n;


-- ============================================================
-- 13. MEDICAL RECORDS (35)
-- ============================================================

INSERT INTO medical_records (
    patient_id, doctor_id, appointment_id, admission_id,
    visit_date, chief_complaint, symptoms, diagnosis,
    examination_notes, treatment_plan, doctor_notes,
    record_status
)
SELECT
    (SELECT patient_id FROM patients
     ORDER BY patient_id OFFSET ((n - 1) % 20) LIMIT 1),

    (SELECT doctor_id FROM doctors
     ORDER BY doctor_id OFFSET ((n - 1) % 15) LIMIT 1),

    (SELECT appointment_id FROM appointments
     ORDER BY appointment_id OFFSET (n - 1) LIMIT 1),

    CASE WHEN n <= 20 THEN (
        SELECT admission_id FROM admissions
        ORDER BY admission_id OFFSET (n - 1) LIMIT 1
    ) ELSE NULL END,

    TIMESTAMP '2026-10-01 11:00:00' + (n * INTERVAL '1 day'),
    'Demonstration complaint ' || n,
    'Reported symptoms for demonstration case ' || n,
    CASE WHEN n % 2 = 0 THEN 'Clinical condition under review'
         ELSE 'Routine clinical assessment' END,
    'Clinical examination documented for case ' || n,
    'Follow-up and appropriate clinical care',
    'Fictional demonstration note ' || n,
    'FINALIZED'
FROM generate_series(1, 35) AS n;


-- ============================================================
-- 14. LAB TESTS (20)
-- ============================================================

INSERT INTO lab_tests (
    test_name, test_category, description,
    test_price, normal_range, preparation_instructions
)
VALUES
('Full Blood Count', 'Haematology', 'Blood cell analysis', 150, 'See laboratory reference', 'Follow laboratory instructions'),
('Malaria Test', 'Parasitology', 'Malaria parasite investigation', 100, 'Negative', 'No special preparation'),
('Blood Glucose', 'Biochemistry', 'Blood glucose measurement', 80, 'Laboratory-specific range', 'Fasting may be requested'),
('Urinalysis', 'Clinical Pathology', 'Urine examination', 75, 'Normal urinalysis findings', 'Provide a clean sample'),
('Blood Group', 'Haematology', 'ABO and Rh typing', 100, 'A, B, AB or O; Rh positive/negative', 'No special preparation'),
('Liver Function Test', 'Biochemistry', 'Liver-related blood tests', 250, 'Laboratory-specific range', 'Follow laboratory instructions'),
('Kidney Function Test', 'Biochemistry', 'Renal function assessment', 250, 'Laboratory-specific range', 'Follow laboratory instructions'),
('Lipid Profile', 'Biochemistry', 'Blood lipid assessment', 200, 'Laboratory-specific range', 'Fasting may be requested'),
('Widal Test', 'Serology', 'Serological investigation', 120, 'Interpret clinically', 'No special preparation'),
('Hepatitis B Screening', 'Serology', 'Hepatitis B screening', 150, 'Non-reactive', 'No special preparation'),
('HIV Screening', 'Serology', 'HIV screening test', 150, 'Non-reactive', 'Follow consent procedures'),
('Pregnancy Test', 'Immunology', 'Pregnancy screening', 80, 'Negative or positive', 'Follow laboratory instructions'),
('Stool Analysis', 'Parasitology', 'Stool examination', 90, 'No significant abnormality', 'Provide a clean sample'),
('ESR', 'Haematology', 'Erythrocyte sedimentation rate', 90, 'Laboratory-specific range', 'No special preparation'),
('Electrolytes', 'Biochemistry', 'Electrolyte assessment', 180, 'Laboratory-specific range', 'Follow laboratory instructions'),
('Blood Culture', 'Microbiology', 'Blood culture investigation', 300, 'No significant growth', 'Follow collection instructions'),
('Sickle Cell Screening', 'Haematology', 'Sickle cell screening', 150, 'Interpret by laboratory method', 'No special preparation'),
('Thyroid Function Test', 'Biochemistry', 'Thyroid hormone assessment', 250, 'Laboratory-specific range', 'Follow laboratory instructions'),
('Urea Test', 'Biochemistry', 'Blood urea assessment', 100, 'Laboratory-specific range', 'Follow laboratory instructions'),
('Creatinine Test', 'Biochemistry', 'Creatinine measurement', 100, 'Laboratory-specific range', 'Follow laboratory instructions');


-- ============================================================
-- 15. LAB REQUESTS (25)
-- ============================================================

INSERT INTO lab_requests (
    patient_id, doctor_id, medical_record_id,
    request_date, request_status, clinical_notes
)
SELECT
    (SELECT patient_id FROM patients
     ORDER BY patient_id OFFSET ((n - 1) % 20) LIMIT 1),

    (SELECT doctor_id FROM doctors
     ORDER BY doctor_id OFFSET ((n - 1) % 15) LIMIT 1),

    (SELECT medical_record_id FROM medical_records
     ORDER BY medical_record_id OFFSET (n - 1) LIMIT 1),

    TIMESTAMP '2026-10-15 09:00:00' + (n * INTERVAL '1 day'),

    CASE WHEN n <= 20 THEN 'COMPLETED'
         ELSE 'PENDING' END,

    'DEMO-LR-' || LPAD(n::TEXT, 3, '0')
FROM generate_series(1, 25) AS n;


-- ============================================================
-- 16. LAB REQUEST ITEMS (40)
-- First 15 requests have two tests.
-- Remaining 10 requests have one test.
-- ============================================================

INSERT INTO lab_request_items (
    lab_request_id, lab_test_id, test_price, item_status
)
SELECT
    (SELECT lab_request_id
     FROM lab_requests
     WHERE clinical_notes = 'DEMO-LR-' ||
         LPAD(
             CASE WHEN n <= 30
                  THEN CEIL(n / 2.0)::INTEGER
                  ELSE n - 15 END::TEXT,
             3, '0'
         )),

    (SELECT lab_test_id
     FROM lab_tests
     ORDER BY lab_test_id
     OFFSET (
         CASE WHEN n <= 30
              THEN CASE WHEN n % 2 = 1 THEN 0 ELSE 1 END
              ELSE n - 29 END
     )
     LIMIT 1),

    (SELECT test_price
     FROM lab_tests
     ORDER BY lab_test_id
     OFFSET (
         CASE WHEN n <= 30
              THEN CASE WHEN n % 2 = 1 THEN 0 ELSE 1 END
              ELSE n - 29 END
     )
     LIMIT 1),

    CASE WHEN n <= 35 THEN 'COMPLETED'
         ELSE 'PENDING' END
FROM generate_series(1, 40) AS n;


-- ============================================================
-- 17. LAB RESULTS (35)
-- 30 verified results and 5 pending verification.
-- ============================================================

INSERT INTO lab_results (
    lab_request_item_id, performed_by,
    result_value, result_unit, reference_range,
    interpretation, result_date,
    verification_status, verified_by, verified_at
)
SELECT
    (SELECT lab_request_item_id
     FROM lab_request_items
     ORDER BY lab_request_item_id
     OFFSET (n - 1) LIMIT 1),

    (SELECT staff_id FROM staff
     ORDER BY staff_id OFFSET ((n - 1) % 25) LIMIT 1),

    'Demonstration result ' || n,
    NULL,
    'Refer to laboratory reference',
    'Fictional result for database testing',
    TIMESTAMP '2026-10-20 12:00:00' + (n * INTERVAL '1 hour'),

    CASE WHEN n <= 30 THEN 'VERIFIED'
         ELSE 'PENDING' END,

    CASE WHEN n <= 30 THEN (
        SELECT staff_id FROM staff
        ORDER BY staff_id OFFSET ((n + 4) % 25) LIMIT 1
    ) ELSE NULL END,

    CASE WHEN n <= 30
         THEN TIMESTAMP '2026-10-21 12:00:00' + (n * INTERVAL '1 hour')
         ELSE NULL END
FROM generate_series(1, 35) AS n;


-- ============================================================
-- 18. MEDICATIONS (30)
-- ============================================================

INSERT INTO medications (
    medication_name, generic_name, medication_category,
    manufacturer, dosage_form, strength,
    unit_price, stock_quantity, reorder_level, expiry_date
)
VALUES
('Paracetamol', 'Paracetamol', 'Analgesic', 'Demo Pharma', 'Tablet', '500 mg', 5, 500, 50, CURRENT_DATE + 400),
('Amoxicillin', 'Amoxicillin', 'Antibiotic', 'Demo Pharma', 'Capsule', '500 mg', 12, 300, 40, CURRENT_DATE + 350),
('Ibuprofen', 'Ibuprofen', 'Anti-inflammatory', 'Demo Pharma', 'Tablet', '400 mg', 8, 250, 40, CURRENT_DATE + 300),
('Cetirizine', 'Cetirizine', 'Antihistamine', 'Demo Pharma', 'Tablet', '10 mg', 6, 200, 30, CURRENT_DATE + 420),
('Omeprazole', 'Omeprazole', 'Gastrointestinal', 'Demo Pharma', 'Capsule', '20 mg', 10, 180, 30, CURRENT_DATE + 380),
('Metformin', 'Metformin', 'Antidiabetic', 'Demo Pharma', 'Tablet', '500 mg', 9, 250, 40, CURRENT_DATE + 330),
('Amlodipine', 'Amlodipine', 'Antihypertensive', 'Demo Pharma', 'Tablet', '5 mg', 8, 200, 30, CURRENT_DATE + 360),
('ORS Sachet', 'Oral Rehydration Salts', 'Rehydration', 'Demo Pharma', 'Sachet', 'Standard', 15, 300, 50, CURRENT_DATE + 500),
('Vitamin C', 'Ascorbic Acid', 'Vitamin', 'Demo Pharma', 'Tablet', '500 mg', 4, 400, 50, CURRENT_DATE + 450),
('Iron Supplement', 'Ferrous Sulphate', 'Supplement', 'Demo Pharma', 'Tablet', '200 mg', 7, 250, 40, CURRENT_DATE + 390),
('Folic Acid', 'Folic Acid', 'Supplement', 'Demo Pharma', 'Tablet', '5 mg', 5, 250, 40, CURRENT_DATE + 430),
('Salbutamol Inhaler', 'Salbutamol', 'Respiratory', 'Demo Pharma', 'Inhaler', '100 mcg', 60, 80, 15, CURRENT_DATE + 300),
('Cough Syrup', 'Demonstration formulation', 'Respiratory', 'Demo Pharma', 'Syrup', '100 ml', 35, 100, 20, CURRENT_DATE + 320),
('Antacid', 'Aluminium Hydroxide', 'Gastrointestinal', 'Demo Pharma', 'Suspension', '200 ml', 25, 120, 20, CURRENT_DATE + 380),
('Eye Drops', 'Lubricating solution', 'Ophthalmic', 'Demo Pharma', 'Drops', '10 ml', 30, 90, 15, CURRENT_DATE + 310),
('Hydrocortisone Cream', 'Hydrocortisone', 'Dermatological', 'Demo Pharma', 'Cream', '1%', 28, 100, 20, CURRENT_DATE + 350),
('Clotrimazole Cream', 'Clotrimazole', 'Antifungal', 'Demo Pharma', 'Cream', '1%', 25, 100, 20, CURRENT_DATE + 370),
('Dextrose Solution', 'Dextrose', 'Intravenous Fluid', 'Demo Pharma', 'Infusion', '500 ml', 45, 80, 15, CURRENT_DATE + 280),
('Normal Saline', 'Sodium Chloride', 'Intravenous Fluid', 'Demo Pharma', 'Infusion', '500 ml', 40, 100, 20, CURRENT_DATE + 400),
('Antiseptic Solution', 'Antiseptic preparation', 'Antiseptic', 'Demo Pharma', 'Solution', '500 ml', 30, 100, 20, CURRENT_DATE + 420),
('Loratadine', 'Loratadine', 'Antihistamine', 'Demo Pharma', 'Tablet', '10 mg', 7, 150, 25, CURRENT_DATE + 380),
('Zinc Supplement', 'Zinc Sulphate', 'Supplement', 'Demo Pharma', 'Tablet', '20 mg', 6, 180, 30, CURRENT_DATE + 430),
('Vitamin B Complex', 'Vitamin B Complex', 'Vitamin', 'Demo Pharma', 'Tablet', 'Standard', 8, 160, 25, CURRENT_DATE + 440),
('Diclofenac Gel', 'Diclofenac', 'Anti-inflammatory', 'Demo Pharma', 'Gel', '1%', 32, 90, 15, CURRENT_DATE + 300),
('Loperamide', 'Loperamide', 'Gastrointestinal', 'Demo Pharma', 'Capsule', '2 mg', 8, 100, 20, CURRENT_DATE + 360),
('Multivitamin', 'Multivitamin', 'Supplement', 'Demo Pharma', 'Tablet', 'Standard', 10, 200, 30, CURRENT_DATE + 450),
('Calcium Supplement', 'Calcium Carbonate', 'Supplement', 'Demo Pharma', 'Tablet', '500 mg', 9, 150, 25, CURRENT_DATE + 390),
('Antifungal Tablets', 'Demonstration antifungal', 'Antifungal', 'Demo Pharma', 'Tablet', 'Standard', 15, 80, 15, CURRENT_DATE + 340),
('Skin Lotion', 'Moisturising formulation', 'Dermatological', 'Demo Pharma', 'Lotion', '200 ml', 40, 70, 15, CURRENT_DATE + 410),
('Medical Dressing', 'Sterile dressing material', 'Medical Supply', 'Demo Pharma', 'Pack', 'Standard', 20, 200, 30, CURRENT_DATE + 500);


-- ============================================================
-- 19. PRESCRIPTIONS (25)
-- ============================================================

INSERT INTO prescriptions (
    patient_id, doctor_id, medical_record_id,
    prescription_date, prescription_notes, prescription_status
)
SELECT
    (SELECT patient_id FROM patients
     ORDER BY patient_id OFFSET ((n - 1) % 20) LIMIT 1),

    (SELECT doctor_id FROM doctors
     ORDER BY doctor_id OFFSET ((n - 1) % 15) LIMIT 1),

    (SELECT medical_record_id FROM medical_records
     ORDER BY medical_record_id OFFSET (n - 1) LIMIT 1),

    TIMESTAMP '2026-10-25 10:00:00' + (n * INTERVAL '1 day'),
    'DEMO-RX-' || LPAD(n::TEXT, 3, '0'),
    'ACTIVE'
FROM generate_series(1, 25) AS n;


-- ============================================================
-- 20. PRESCRIPTION ITEMS (40)
-- First 15 prescriptions have two items.
-- Remaining 10 prescriptions have one item.
-- ============================================================

INSERT INTO prescription_items (
    prescription_id, medication_id, dosage,
    frequency, duration, quantity, instructions, unit_price
)
SELECT
    (SELECT prescription_id
     FROM prescriptions
     WHERE prescription_notes = 'DEMO-RX-' ||
         LPAD(
             CASE WHEN n <= 30
                  THEN CEIL(n / 2.0)::INTEGER
                  ELSE n - 15 END::TEXT,
             3, '0'
         )),

    (SELECT medication_id
     FROM medications
     ORDER BY medication_id
     OFFSET (
         CASE WHEN n <= 30 THEN n - 1
              ELSE n - 31 END
     )
     LIMIT 1),

    'As prescribed',
    'As directed by prescriber',
    'Demonstration duration',
    10,
    'Fictional demonstration instructions',
    (SELECT unit_price
     FROM medications
     ORDER BY medication_id
     OFFSET (
         CASE WHEN n <= 30 THEN n - 1
              ELSE n - 31 END
     )
     LIMIT 1)
FROM generate_series(1, 40) AS n;


-- ============================================================
-- 21. INVOICES (30)
-- 20 partially paid, 5 paid, 5 unpaid.
-- ============================================================

INSERT INTO invoices (
    invoice_number, patient_id, invoice_date,
    due_date, invoice_status, notes
)
SELECT
    'RC-DEMO-INV-' || LPAD(n::TEXT, 4, '0'),

    (SELECT patient_id FROM patients
     ORDER BY patient_id OFFSET ((n - 1) % 20) LIMIT 1),

    TIMESTAMP '2026-10-01 09:00:00' + (n * INTERVAL '1 day'),

    DATE '2026-11-30' + n,

    CASE
        WHEN n <= 20 THEN 'PARTIALLY_PAID'
        WHEN n <= 25 THEN 'PAID'
        ELSE 'UNPAID'
    END,

    'Fictional demonstration invoice ' || n
FROM generate_series(1, 30) AS n;


-- ============================================================
-- 22. INVOICE ITEMS (50)
-- First 20 invoices have two items.
-- Remaining 10 invoices have one item.
-- total_price is generated automatically by PostgreSQL.
-- ============================================================

INSERT INTO invoice_items (
    invoice_id, item_description, item_category,
    quantity, unit_price
)
SELECT
    (SELECT invoice_id
     FROM invoices
     WHERE invoice_number = 'RC-DEMO-INV-' ||
         LPAD(
             CASE WHEN n <= 40
                  THEN CEIL(n / 2.0)::INTEGER
                  ELSE n - 20 END::TEXT,
             4, '0'
         )),

    CASE
        WHEN n <= 40 AND n % 2 = 1 THEN 'Consultation fee'
        WHEN n <= 40 AND n % 2 = 0 THEN 'Additional hospital service'
        ELSE 'Consultation fee'
    END,

    CASE
        WHEN n <= 40 AND n % 2 = 0 THEN 'LABORATORY'
        ELSE 'CONSULTATION'
    END,

    1,

    CASE
        WHEN n <= 40 AND n % 2 = 0 THEN 50
        ELSE 100
    END
FROM generate_series(1, 50) AS n;


-- ============================================================
-- 23. PAYMENTS (35)
-- 10 invoices receive two partial payments of 50.
-- 10 invoices receive one payment of 100.
-- 5 invoices receive one full payment of 100.
-- 5 invoices remain unpaid.
-- ============================================================

INSERT INTO payments (
    invoice_id, received_by, payment_reference,
    payment_amount, payment_method,
    payment_date, payment_status, notes
)
SELECT
    (SELECT invoice_id
     FROM invoices
     WHERE invoice_number = 'RC-DEMO-INV-' ||
         LPAD(
             CASE
                 WHEN n <= 20 THEN CEIL(n / 2.0)::INTEGER
                 ELSE n - 10
             END::TEXT,
             4, '0'
         )),

    (SELECT staff_id FROM staff
     ORDER BY staff_id OFFSET ((n - 1) % 25) LIMIT 1),

    'RC-DEMO-PAY-' || LPAD(n::TEXT, 4, '0'),

    CASE WHEN n <= 20 THEN 50 ELSE 100 END,

    (ARRAY[
        'CASH','BANK_TRANSFER','MOBILE_MONEY','CARD'
    ]::TEXT[])[((n - 1) % 4) + 1],

    TIMESTAMP '2026-11-01 10:00:00' + (n * INTERVAL '1 hour'),

    'CONFIRMED',

    'Fictional demonstration payment ' || n
FROM generate_series(1, 35) AS n;


-- ============================================================
-- 24. AUDIT LOGS (50)
-- ============================================================

INSERT INTO audit_logs (
    user_id, action, table_name,
    record_id, action_details, ip_address
)
SELECT
    (SELECT user_id FROM users
     ORDER BY user_id OFFSET ((n - 1) % 30) LIMIT 1),

    (ARRAY[
        'LOGIN','CREATE','UPDATE','VIEW','LOGOUT'
    ]::TEXT[])[((n - 1) % 5) + 1],

    (ARRAY[
        'users','patients','appointments',
        'medical_records','invoices'
    ]::TEXT[])[((n - 1) % 5) + 1],

    n,

    jsonb_build_object(
        'demonstration', true,
        'event_number', n,
        'details', 'Fictional audit demonstration'
    ),

    '192.0.2.' || ((n - 1) % 200 + 1)
FROM generate_series(1, 50) AS n;


-- ============================================================
-- 25. DOCUMENTS (35)
-- 10 medical records
-- 10 invoices
-- 10 receipts
-- 5 laboratory reports
-- Exactly one source reference per document.
-- ============================================================

-- 10 MEDICAL RECORD DOCUMENTS

INSERT INTO documents (
    patient_id, generated_by, medical_record_id,
    document_type, document_name, file_path, file_format
)
SELECT
    mr.patient_id,
    (SELECT user_id FROM users WHERE username = 'rcdoctor01'),
    mr.medical_record_id,
    'MEDICAL_RECORD',
    'Medical_Record_' || mr.medical_record_id || '.pdf',
    'documents/medical_records/Medical_Record_' ||
        mr.medical_record_id || '.pdf',
    'PDF'
FROM medical_records mr
ORDER BY mr.medical_record_id
LIMIT 10;


-- 10 INVOICE DOCUMENTS

INSERT INTO documents (
    patient_id, generated_by, invoice_id,
    document_type, document_name, file_path, file_format
)
SELECT
    i.patient_id,
    (SELECT user_id FROM users WHERE username = 'rcdoctor01'),
    i.invoice_id,
    'INVOICE',
    'Invoice_' || i.invoice_number || '.pdf',
    'documents/invoices/Invoice_' || i.invoice_number || '.pdf',
    'PDF'
FROM invoices i
ORDER BY i.invoice_id
LIMIT 10;


-- 10 PAYMENT RECEIPTS

INSERT INTO documents (
    patient_id, generated_by, payment_id,
    document_type, document_name, file_path, file_format
)
SELECT
    i.patient_id,
    (SELECT user_id FROM users WHERE username = 'rcdoctor01'),
    p.payment_id,
    'RECEIPT',
    'Receipt_' || p.payment_reference || '.pdf',
    'documents/receipts/Receipt_' || p.payment_reference || '.pdf',
    'PDF'
FROM payments p
JOIN invoices i ON i.invoice_id = p.invoice_id
ORDER BY p.payment_id
LIMIT 10;


-- 5 LABORATORY REPORTS

INSERT INTO documents (
    patient_id, generated_by, lab_result_id,
    document_type, document_name, file_path, file_format
)
SELECT
    lr.patient_id,
    (SELECT user_id FROM users WHERE username = 'rcdoctor01'),
    result.lab_result_id,
    'LAB_REPORT',
    'Laboratory_Report_' || result.lab_result_id || '.pdf',
    'documents/laboratory/Laboratory_Report_' ||
        result.lab_result_id || '.pdf',
    'PDF'
FROM lab_results result
JOIN lab_request_items item
    ON item.lab_request_item_id = result.lab_request_item_id
JOIN lab_requests lr
    ON lr.lab_request_id = item.lab_request_id
ORDER BY result.lab_result_id
LIMIT 5;


-- ============================================================
-- FINAL TRANSACTION COMMIT
-- ============================================================

COMMIT;

-- ============================================================
-- END OF SAMPLE DATA SCRIPT
-- ============================================================