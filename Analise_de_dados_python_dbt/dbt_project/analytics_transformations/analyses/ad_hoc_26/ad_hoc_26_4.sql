-- 4. Selecione as linhas 40 a 42 e as seguintes colunas: "Restaurant_latitude”, "Restaurant_longitude”, "Delivery_location_latitude”, "Delivery_location_longitude”
-- A análise Python foi usado código df_raw.iloc[40:42][["Restaurant_latitude", "Restaurant_longitude", "Delivery_location_latitude","Delivery_location_longitude"]]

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
WHERE row_num >=6 AND row_num <= 31
ORDER BY "Delivery_person_ID"