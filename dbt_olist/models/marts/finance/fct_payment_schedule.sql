WITH orders AS (
    SELECT
        order_id,
        customer_id,
        order_status,
        order_purchase_at
    FROM {{ ref('stg_olist__orders') }}
),
payments AS (
    SELECT
        order_id,
        payment_sequential,
        payment_type,
        payment_installments,
        payment_value
    FROM {{ ref('stg_olist__order_payments') }}
),
single_installments AS (
    SELECT
        p.order_id,
        o.customer_id,
        o.order_status,
        p.payment_sequential,
        p.payment_type,
        1::INTEGER AS installment_number,
        GREATEST(p.payment_installments, 1)::INTEGER AS total_installments,
        p.payment_value::NUMERIC(16,2) AS installment_amount,
        o.order_purchase_at::DATE AS expected_payment_date
    FROM payments AS p
    INNER JOIN orders AS o
        ON p.order_id = o.order_id
    WHERE p.payment_installments <= 1
),
multi_installments AS (
    SELECT
        i.order_id,
        o.customer_id,
        o.order_status,
        i.payment_sequential,
        p.payment_type,
        i.installment_number,
        i.total_installments,
        i.installment_amount,
        i.expected_payment_date
    FROM {{ ref('int_recursive_payments') }} AS i
    INNER JOIN payments AS p
        ON
            i.order_id = p.order_id
            AND i.payment_sequential = p.payment_sequential
    INNER JOIN orders AS o
        ON i.order_id = o.order_id
),
unified_schedule AS (
    SELECT * FROM single_installments
    UNION ALL
    SELECT * FROM multi_installments
)
SELECT
    order_id,
    customer_id,
    order_status,
    payment_sequential,
    payment_type,
    installment_number,
    total_installments,
    installment_amount,
    expected_payment_date,
    (payment_type IN ('credit_card', 'boleto', 'debit_card'))::BOOLEAN AS is_cash_inflow
FROM unified_schedule
ORDER BY
    order_id,
    payment_sequential,
    installment_number
