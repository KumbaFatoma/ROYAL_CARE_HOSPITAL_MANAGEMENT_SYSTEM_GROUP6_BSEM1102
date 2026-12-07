-- ============================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- DATABASE: royal_care_hms
-- FILE: 03_create_triggers.sql
-- ============================================================


-- ============================================================
-- SECTION 1: AUTOMATIC AUDIT LOGGING
-- ============================================================

CREATE OR REPLACE FUNCTION fn_audit_table_changes()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_record_id BIGINT;
    v_details JSONB;
    v_user_id BIGINT;
    v_row JSONB;
BEGIN

    -- Identify the affected row.
    IF TG_OP = 'DELETE' THEN
        v_row := to_jsonb(OLD);
    ELSE
        v_row := to_jsonb(NEW);
    END IF;

    -- Extract the primary key using the trigger argument.
    v_record_id := (v_row ->> TG_ARGV[0])::BIGINT;

    -- Capture operation details.
    IF TG_OP = 'INSERT' THEN

        v_details := jsonb_build_object(
            'new_data', to_jsonb(NEW)
        );

    ELSIF TG_OP = 'UPDATE' THEN

        v_details := jsonb_build_object(
            'old_data', to_jsonb(OLD),
            'new_data', to_jsonb(NEW)
        );

    ELSE

        v_details := jsonb_build_object(
            'old_data', to_jsonb(OLD)
        );

    END IF;

    -- Retrieve the application user ID.
    v_user_id := NULLIF(
        current_setting('app.current_user_id', TRUE), ''
    )::BIGINT;

    -- Insert the audit entry.
    INSERT INTO audit_logs (
        user_id,
        action,
        table_name,
        record_id,
        action_details,
        action_timestamp
    )
    VALUES (
        v_user_id,
        TG_OP,
        TG_TABLE_NAME,
        v_record_id,
        v_details,
        CURRENT_TIMESTAMP
    );

    -- Return the appropriate record.
    IF TG_OP = 'DELETE' THEN
        RETURN OLD;
    END IF;

    RETURN NEW;

END;
$$;


-- ------------------------------------------------------------
-- PATIENT AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_patients ON patients;

CREATE TRIGGER trg_audit_patients
AFTER INSERT OR UPDATE OR DELETE ON patients
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('patient_id');


-- ------------------------------------------------------------
-- APPOINTMENT AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_appointments ON appointments;

CREATE TRIGGER trg_audit_appointments
AFTER INSERT OR UPDATE OR DELETE ON appointments
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('appointment_id');


-- ------------------------------------------------------------
-- ADMISSION AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_admissions ON admissions;

CREATE TRIGGER trg_audit_admissions
AFTER INSERT OR UPDATE OR DELETE ON admissions
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('admission_id');


-- ------------------------------------------------------------
-- MEDICAL RECORD AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_medical_records ON medical_records;

CREATE TRIGGER trg_audit_medical_records
AFTER INSERT OR UPDATE OR DELETE ON medical_records
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('medical_record_id');


-- ------------------------------------------------------------
-- PRESCRIPTION AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_prescriptions ON prescriptions;

CREATE TRIGGER trg_audit_prescriptions
AFTER INSERT OR UPDATE OR DELETE ON prescriptions
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('prescription_id');


-- ------------------------------------------------------------
-- INVOICE AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_invoices ON invoices;

CREATE TRIGGER trg_audit_invoices
AFTER INSERT OR UPDATE OR DELETE ON invoices
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('invoice_id');


-- ------------------------------------------------------------
-- PAYMENT AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_payments ON payments;

CREATE TRIGGER trg_audit_payments
AFTER INSERT OR UPDATE OR DELETE ON payments
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('payment_id');


-- ------------------------------------------------------------
-- LABORATORY RESULT AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_lab_results ON lab_results;

CREATE TRIGGER trg_audit_lab_results
AFTER INSERT OR UPDATE OR DELETE ON lab_results
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('lab_result_id');


-- ------------------------------------------------------------
-- MEDICATION AUDIT TRIGGER
-- ------------------------------------------------------------

DROP TRIGGER IF EXISTS trg_audit_medications ON medications;

CREATE TRIGGER trg_audit_medications
AFTER INSERT OR UPDATE OR DELETE ON medications
FOR EACH ROW
EXECUTE FUNCTION fn_audit_table_changes('medication_id');



-- ============================================================
-- SECTION 2: AUTOMATIC ROOM OCCUPANCY MANAGEMENT
-- ============================================================

CREATE OR REPLACE FUNCTION fn_update_room_occupancy()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_old_room_id BIGINT;
    v_new_room_id BIGINT;
BEGIN

    -- Identify the previous room.
    IF TG_OP IN ('UPDATE', 'DELETE') THEN
        v_old_room_id := OLD.room_id;
    END IF;

    -- Identify the new room.
    IF TG_OP IN ('INSERT', 'UPDATE') THEN
        v_new_room_id := NEW.room_id;
    END IF;

    -- Recalculate the old room when an admission
    -- moves to another room or is deleted.
    IF v_old_room_id IS NOT NULL
       AND v_old_room_id IS DISTINCT FROM v_new_room_id THEN

        UPDATE rooms
        SET room_status = CASE

            WHEN EXISTS (
                SELECT 1
                FROM admissions
                WHERE room_id = v_old_room_id
                  AND admission_status = 'ADMITTED'
            )
            THEN 'OCCUPIED'

            ELSE 'AVAILABLE'

        END
        WHERE room_id = v_old_room_id
          AND room_status <> 'MAINTENANCE';

    END IF;

    -- Recalculate the new room.
    IF v_new_room_id IS NOT NULL THEN

        UPDATE rooms
        SET room_status = CASE

            WHEN EXISTS (
                SELECT 1
                FROM admissions
                WHERE room_id = v_new_room_id
                  AND admission_status = 'ADMITTED'
            )
            THEN 'OCCUPIED'

            ELSE 'AVAILABLE'

        END
        WHERE room_id = v_new_room_id
          AND room_status <> 'MAINTENANCE';

    END IF;

    IF TG_OP = 'DELETE' THEN
        RETURN OLD;
    END IF;

    RETURN NEW;

END;
$$;


DROP TRIGGER IF EXISTS trg_update_room_occupancy ON admissions;

CREATE TRIGGER trg_update_room_occupancy
AFTER INSERT OR UPDATE OR DELETE ON admissions
FOR EACH ROW
EXECUTE FUNCTION fn_update_room_occupancy();



-- ============================================================
-- SECTION 3: INVOICE PAYMENT STATUS CALCULATION
-- ============================================================

CREATE OR REPLACE FUNCTION fn_refresh_invoice_status(
    p_invoice_id BIGINT
)
RETURNS VOID
LANGUAGE plpgsql
AS $$
DECLARE
    v_invoice_total NUMERIC(12,2);
    v_amount_paid NUMERIC(12,2);
BEGIN

    -- Calculate the invoice total.
    SELECT COALESCE(SUM(total_price), 0)
    INTO v_invoice_total
    FROM invoice_items
    WHERE invoice_id = p_invoice_id;

    -- Calculate confirmed payments.
    SELECT COALESCE(SUM(payment_amount), 0)
    INTO v_amount_paid
    FROM payments
    WHERE invoice_id = p_invoice_id
      AND payment_status = 'CONFIRMED';

    -- Update invoice status.
    UPDATE invoices
    SET invoice_status = CASE

        WHEN v_invoice_total <= 0
            THEN 'UNPAID'

        WHEN v_amount_paid >= v_invoice_total
            THEN 'PAID'

        WHEN v_amount_paid > 0
            THEN 'PARTIALLY_PAID'

        ELSE 'UNPAID'

    END
    WHERE invoice_id = p_invoice_id
      AND invoice_status <> 'CANCELLED';

END;
$$;



-- ============================================================
-- SECTION 4: AUTOMATIC PAYMENT STATUS TRIGGER
-- ============================================================

CREATE OR REPLACE FUNCTION fn_update_invoice_payment_status()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN

    IF TG_OP = 'DELETE' THEN

        PERFORM fn_refresh_invoice_status(OLD.invoice_id);

        RETURN OLD;

    ELSIF TG_OP = 'UPDATE' THEN

        -- Refresh the previous invoice if the payment
        -- has been transferred to another invoice.
        IF OLD.invoice_id IS DISTINCT FROM NEW.invoice_id THEN

            PERFORM fn_refresh_invoice_status(OLD.invoice_id);

        END IF;

        PERFORM fn_refresh_invoice_status(NEW.invoice_id);

        RETURN NEW;

    ELSE

        PERFORM fn_refresh_invoice_status(NEW.invoice_id);

        RETURN NEW;

    END IF;

END;
$$;


DROP TRIGGER IF EXISTS trg_update_invoice_payment_status
ON payments;

CREATE TRIGGER trg_update_invoice_payment_status
AFTER INSERT OR UPDATE OR DELETE ON payments
FOR EACH ROW
EXECUTE FUNCTION fn_update_invoice_payment_status();



-- ============================================================
-- SECTION 5: AUTOMATIC INVOICE ITEM STATUS TRIGGER
-- ============================================================

CREATE OR REPLACE FUNCTION fn_update_invoice_status_from_items()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN

    IF TG_OP = 'DELETE' THEN

        PERFORM fn_refresh_invoice_status(OLD.invoice_id);

        RETURN OLD;

    ELSIF TG_OP = 'UPDATE' THEN

        -- Refresh the previous invoice if the item
        -- has been transferred to another invoice.
        IF OLD.invoice_id IS DISTINCT FROM NEW.invoice_id THEN

            PERFORM fn_refresh_invoice_status(OLD.invoice_id);

        END IF;

        PERFORM fn_refresh_invoice_status(NEW.invoice_id);

        RETURN NEW;

    ELSE

        PERFORM fn_refresh_invoice_status(NEW.invoice_id);

        RETURN NEW;

    END IF;

END;
$$;


DROP TRIGGER IF EXISTS trg_update_invoice_status_from_items
ON invoice_items;

CREATE TRIGGER trg_update_invoice_status_from_items
AFTER INSERT OR UPDATE OR DELETE ON invoice_items
FOR EACH ROW
EXECUTE FUNCTION fn_update_invoice_status_from_items();



-- ============================================================
-- SECTION 6: TRIGGER TESTING
-- ============================================================


-- ------------------------------------------------------------
-- TEST 1: AUTOMATIC AUDIT LOGGING
-- ------------------------------------------------------------

BEGIN;

UPDATE patients
SET phone_number = '0769999999'
WHERE patient_id = 1;

SELECT
    audit_log_id,
    user_id,
    action,
    table_name,
    record_id,
    action_details,
    action_timestamp
FROM audit_logs
WHERE table_name = 'patients'
  AND record_id = 1
ORDER BY audit_log_id DESC
LIMIT 1;

ROLLBACK;


-- ------------------------------------------------------------
-- TEST 2: AUTOMATIC ROOM OCCUPANCY
-- ------------------------------------------------------------

BEGIN;

INSERT INTO admissions (
    patient_id,
    room_id,
    doctor_id,
    admission_reason
)
VALUES (
    1,
    1,
    1,
    'Room occupancy trigger test'
);

SELECT
    room_id,
    room_number,
    room_status
FROM rooms
WHERE room_id = 1;

ROLLBACK;


-- ------------------------------------------------------------
-- TEST 3: AUTOMATIC INVOICE PAYMENT STATUS
-- ------------------------------------------------------------

BEGIN;

INSERT INTO payments (
    invoice_id,
    received_by,
    payment_amount,
    payment_method,
    payment_reference,
    payment_status,
    notes
)
VALUES (
    1,
    1,
    50,
    'CASH',
    'TRIGGER-ROLLBACK-TEST-002',
    'CONFIRMED',
    'Testing invoice payment status trigger'
);

SELECT
    invoice_id,
    invoice_number,
    invoice_status
FROM invoices
WHERE invoice_id = 1;

ROLLBACK;


-- ------------------------------------------------------------
-- TEST 4: AUTOMATIC INVOICE ITEM STATUS
-- ------------------------------------------------------------

BEGIN;

INSERT INTO invoice_items (
    invoice_id,
    item_description,
    item_category,
    quantity,
    unit_price
)
VALUES (
    1,
    'Invoice item trigger test',
    'OTHER',
    1,
    25.00
);

SELECT
    invoice_id,
    invoice_number,
    invoice_status
FROM invoices
WHERE invoice_id = 1;

ROLLBACK;


-- ============================================================
-- SECTION 7: VERIFY INSTALLED TRIGGERS
-- ============================================================

SELECT
    trigger_name,
    event_object_table,
    action_timing,
    event_manipulation
FROM information_schema.triggers
WHERE trigger_schema = 'public'
  AND trigger_name IN (
      'trg_audit_patients',
      'trg_audit_appointments',
      'trg_audit_admissions',
      'trg_audit_medical_records',
      'trg_audit_prescriptions',
      'trg_audit_invoices',
      'trg_audit_payments',
      'trg_audit_lab_results',
      'trg_audit_medications',
      'trg_update_room_occupancy',
      'trg_update_invoice_payment_status',
      'trg_update_invoice_status_from_items'
  )
ORDER BY event_object_table, trigger_name;


-- ============================================================
-- END OF RCHMS TRIGGER IMPLEMENTATION
-- ============================================================