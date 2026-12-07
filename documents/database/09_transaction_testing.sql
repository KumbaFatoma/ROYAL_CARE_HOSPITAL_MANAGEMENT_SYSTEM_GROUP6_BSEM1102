-- ============================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 09_transaction_testing.sql
-- STAGE 9: TRANSACTION MANAGEMENT
-- ============================================================

-- TEST 1: TRANSACTION WITH ROLLBACK

BEGIN;

UPDATE patients
SET phone_number = '0760000000'
WHERE patient_id = 1;

-- Check the temporary change
SELECT
    patient_id,
    first_name,
    last_name,
    phone_number
FROM patients
WHERE patient_id = 1;

ROLLBACK;


-- TEST 2: VERIFY ROLLBACK

SELECT
    patient_id,
    first_name,
    last_name,
    phone_number
FROM patients
WHERE patient_id = 1;