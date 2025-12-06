-- 1. Qual o valor da informação armazenada na linha 30 e na coluna 10?
-- A análise em python foi usado código df_raw.iloc[30,10]

WITH orderById AS (
    SELECT *, 
           ROW_NUMBER() OVER (ORDER BY "ID") AS row_num
    FROM {{ source('raw', 'train') }}
    ORDER BY "ID"
)

SELECT "Time_Order_picked"
FROM orderById
WHERE row_num = 31;