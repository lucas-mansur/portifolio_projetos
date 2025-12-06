-- 3. Seleciona as linhas 5 a 30 e a coluna “Delivery_person_Age”
-- A análise em python foi usado código df_raw.iloc[5:31][["Delivery_person_ID", "Delivery_person_Age"]].sort_values(by="Delivery_person_ID")

WITH orderById AS (
    SELECT *, 
           ROW_NUMBER() OVER (ORDER BY "ID") AS row_num
    FROM {{source('raw','train')}}
    ORDER BY "ID"
)

SELECT 
        "Delivery_person_ID",
        "Delivery_person_Age"
FROM orderById
WHERE row_num >=5 AND row_num <= 30
ORDER BY "Delivery_person_ID"