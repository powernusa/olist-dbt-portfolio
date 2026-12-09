WITH RECURSIVE payments AS(
    SELECT  
        order_id,
        payment_sequential,
        1::INTEGER AS installment_number,
        payment_installments AS total_installments,
        (payment_value / payment_installments)::NUMERIC(16,2) AS installment_amount
    FROM {{ ref('stg_olist__order_payments') }}
    WHERE payment_installments > 1
),
orders AS(
    SELECT  
        order_id,
        order_purchase_at
    FROM {{ ref('stg_olist__orders') }}
),
payment_schedule AS(
    SELECT
        p.order_id,
        p.payment_sequential,
        p.installment_number,
        p.total_installments,
        p.installment_amount,
        o.order_purchase_at::DATE AS expected_payment_date
    FROM payments p
    INNER JOIN orders o 
        ON p.order_id = o.order_id

    UNION ALL 

    SELECT  
        ps.order_id,
        ps.payment_sequential,
        ps.installment_number + 1 AS installment_number,
        ps.total_installments,
        ps.installment_amount,
        (ps.expected_payment_date + INTERVAL '1 month')::DATE AS expected_payment_date
    FROM payment_schedule ps
    WHERE ps.installment_number < ps.total_installments
)
SELECT  
    order_id,
    payment_sequential,
    installment_number,
    total_installments,
    installment_amount,
    expected_payment_date
FROM payment_schedule
ORDER BY order_id,payment_sequential,installment_number


