-- 2. Selecione as linhas 0 a 20 e as colunas 0 a 2
-- A análise em python foi usado código df_raw.iloc[0:30,0:2]

WITH orderById AS (
    SELECT *, 
           ROW_NUMBER() OVER (ORDER BY "ID") AS row_num
    FROM {{ source('raw', 'train') }}
    ORDER BY "ID"
)

SELECT "ID",
       "Delivery_person_ID"
FROM orderById
WHERE row_num <= 30