-- models/staging/stg_train.sql

-- 1. Definição da fonte de dados bruta (raw_data)
WITH source AS (
    SELECT * FROM {{ source('raw', 'train') }}
)

-- 2. Seleção e Transformação (Limpeza)
SELECT
    -- Aplica a limpeza da chave primária (equivalente ao .strip() do Pandas)
    TRIM("ID") AS "ID_TRIM",

    -- Retém todas as outras colunas sem alteração (para o próximo passo)
    *

FROM source