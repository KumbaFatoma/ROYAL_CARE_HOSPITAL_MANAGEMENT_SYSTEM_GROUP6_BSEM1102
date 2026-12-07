-- =====================================================
-- ROYAL CARE HOSPITAL MANAGEMENT SYSTEM
-- FILE: 05_functions.sql
-- CORRECTED VERSION: BIGINT PARAMETERS
-- =====================================================

-- 1. CALCULATE INVOICE TOTAL

CREATE OR REPLACE FUNCTION fn_calculate_invoice_total(
    p_invoice_id BIGINT
)
RETURNS NUMERIC(12,2)
LANGUAGE plpgsql
AS $$
DECLARE
    v_total NUMERIC(12,2);
BEGIN
    SELECT COALESCE(SUM(total_price), 0)
    INTO v_total
    FROM invoice_items
    WHERE invoice_id = p_invoice_id;

    RETURN v_total;
END;
$$;


-- 2. CALCULATE AMOUNT PAID

CREATE OR REPLACE FUNCTION fn_calculate_amount_paid(
    p_invoice_id BIGINT
)
RETURNS NUMERIC(12,2)
LANGUAGE plpgsql
AS $$
DECLARE
    v_paid NUMERIC(12,2);
BEGIN
    SELECT COALESCE(SUM(payment_amount), 0)
    INTO v_paid
    FROM payments
    WHERE invoice_id = p_invoice_id
      AND payment_status = 'CONFIRMED';

    RETURN v_paid;
END;
$$;


-- 3. CALCULATE INVOICE BALANCE

CREATE OR REPLACE FUNCTION fn_calculate_balance_due(
    p_invoice_id BIGINT
)
RETURNS NUMERIC(12,2)
LANGUAGE plpgsql
AS $$
DECLARE
    v_total NUMERIC(12,2);
    v_paid NUMERIC(12,2);
BEGIN
    v_total := fn_calculate_invoice_total(p_invoice_id);
    v_paid := fn_calculate_amount_paid(p_invoice_id);

    RETURN v_total - v_paid;
END;
$$;


-- 4. CALCULATE PATIENT AGE

CREATE OR REPLACE FUNCTION fn_get_patient_age(
    p_patient_id BIGINT
)
RETURNS INTEGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_dob DATE;
BEGIN
    SELECT date_of_birth
    INTO v_dob
    FROM patients
    WHERE patient_id = p_patient_id;

    IF NOT FOUND OR v_dob IS NULL THEN
        RETURN NULL;
    END IF;

    RETURN EXTRACT(YEAR FROM AGE(CURRENT_DATE, v_dob))::INTEGER;
END;
$$;


-- 5. CHECK ROOM AVAILABILITY

CREATE OR REPLACE FUNCTION fn_check_room_availability(
    p_room_id BIGINT
)
RETURNS BOOLEAN
LANGUAGE plpgsql
AS $$
DECLARE
    v_room_status VARCHAR(20);
BEGIN
    SELECT room_status
    INTO v_room_status
    FROM rooms
    WHERE room_id = p_room_id;

    IF NOT FOUND THEN
        RETURN FALSE;
    END IF;

    IF v_room_status <> 'AVAILABLE' THEN
        RETURN FALSE;
    END IF;

    RETURN NOT EXISTS (
        SELECT 1
        FROM admissions
        WHERE room_id = p_room_id
          AND admission_status = 'ADMITTED'
    );
END;
$$;


-- 6. CHECK MEDICATION STOCK STATUS

CREATE OR REPLACE FUNCTION fn_get_medication_stock_status(
    p_medication_id BIGINT
)
RETURNS VARCHAR(20)
LANGUAGE plpgsql
AS $$
DECLARE
    v_stock INTEGER;
    v_reorder_level INTEGER;
BEGIN
    SELECT stock_quantity, reorder_level
    INTO v_stock, v_reorder_level
    FROM medications
    WHERE medication_id = p_medication_id;

    IF NOT FOUND THEN
        RETURN 'NOT FOUND';
    END IF;

    IF v_stock = 0 THEN
        RETURN 'OUT OF STOCK';
    ELSIF v_stock <= v_reorder_level THEN
        RETURN 'LOW STOCK';
    ELSE
        RETURN 'IN STOCK';
    END IF;
END;
$$;


-- 7. COUNT PATIENT APPOINTMENTS

CREATE OR REPLACE FUNCTION fn_get_patient_appointment_count(
    p_patient_id BIGINT
)
RETURNS INTEGER
LANGUAGE plpgsql
AS $$
DECLARE
    v_count INTEGER;
BEGIN
    SELECT COUNT(*)::INTEGER
    INTO v_count
    FROM appointments
    WHERE patient_id = p_patient_id
      AND appointment_status NOT IN ('CANCELLED', 'NO_SHOW');

    RETURN v_count;
END;
$$;


-- 8. CALCULATE PATIENT OUTSTANDING BALANCE

CREATE OR REPLACE FUNCTION fn_get_patient_outstanding_balance(
    p_patient_id BIGINT
)
RETURNS NUMERIC(12,2)
LANGUAGE plpgsql
AS $$
DECLARE
    v_balance NUMERIC(12,2);
BEGIN
    SELECT COALESCE(
        SUM(
            COALESCE(items.invoice_total, 0)
            - COALESCE(paid.amount_paid, 0)
        ),
        0
    )
    INTO v_balance
    FROM invoices i

    LEFT JOIN (
        SELECT invoice_id, SUM(total_price) AS invoice_total
        FROM invoice_items
        GROUP BY invoice_id
    ) items ON i.invoice_id = items.invoice_id

    LEFT JOIN (
        SELECT invoice_id, SUM(payment_amount) AS amount_paid
        FROM payments
        WHERE payment_status = 'CONFIRMED'
        GROUP BY invoice_id
    ) paid ON i.invoice_id = paid.invoice_id

    WHERE i.patient_id = p_patient_id
      AND i.invoice_status <> 'CANCELLED';

    RETURN v_balance;
END;
$$;


-- =====================================================
-- END OF FUNCTIONS
-- =====================================================