-- PCMD Field Type Optimization Analysis - BATCH 2 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'procedure_marker_3' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_3 AS Int64)) as min_value,
    max(CAST(procedure_marker_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_3 AS Int64)) <= 255 AND min(CAST(procedure_marker_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_3 AS Int64)) <= 65535 AND min(CAST(procedure_marker_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_3 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_3 AS Int64)) <= 127 AND min(CAST(procedure_marker_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_3 AS Int64)) <= 32767 AND min(CAST(procedure_marker_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_3 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_3 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_4' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_4 AS Int64)) as min_value,
    max(CAST(procedure_marker_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_4 AS Int64)) <= 255 AND min(CAST(procedure_marker_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_4 AS Int64)) <= 65535 AND min(CAST(procedure_marker_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_4 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_4 AS Int64)) <= 127 AND min(CAST(procedure_marker_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_4 AS Int64)) <= 32767 AND min(CAST(procedure_marker_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_4 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_4 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_5' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_5 AS Int64)) as min_value,
    max(CAST(procedure_marker_5 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_5 AS Int64)) <= 255 AND min(CAST(procedure_marker_5 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_5 AS Int64)) <= 65535 AND min(CAST(procedure_marker_5 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_5 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_5 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_5 AS Int64)) <= 127 AND min(CAST(procedure_marker_5 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_5 AS Int64)) <= 32767 AND min(CAST(procedure_marker_5 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_5 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_5 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_5) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_5 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_6' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_6 AS Int64)) as min_value,
    max(CAST(procedure_marker_6 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_6 AS Int64)) <= 255 AND min(CAST(procedure_marker_6 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_6 AS Int64)) <= 65535 AND min(CAST(procedure_marker_6 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_6 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_6 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_6 AS Int64)) <= 127 AND min(CAST(procedure_marker_6 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_6 AS Int64)) <= 32767 AND min(CAST(procedure_marker_6 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_6 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_6 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_6) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_6 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_7' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_7 AS Int64)) as min_value,
    max(CAST(procedure_marker_7 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_7 AS Int64)) <= 255 AND min(CAST(procedure_marker_7 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_7 AS Int64)) <= 65535 AND min(CAST(procedure_marker_7 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_7 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_7 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_7 AS Int64)) <= 127 AND min(CAST(procedure_marker_7 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_7 AS Int64)) <= 32767 AND min(CAST(procedure_marker_7 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_7 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_7 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_7) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_7 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_8' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_8 AS Int64)) as min_value,
    max(CAST(procedure_marker_8 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_8 AS Int64)) <= 255 AND min(CAST(procedure_marker_8 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_8 AS Int64)) <= 65535 AND min(CAST(procedure_marker_8 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_8 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_8 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_8 AS Int64)) <= 127 AND min(CAST(procedure_marker_8 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_8 AS Int64)) <= 32767 AND min(CAST(procedure_marker_8 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_8 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_8 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_8) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_8 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_9' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_9 AS Int64)) as min_value,
    max(CAST(procedure_marker_9 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_9 AS Int64)) <= 255 AND min(CAST(procedure_marker_9 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_9 AS Int64)) <= 65535 AND min(CAST(procedure_marker_9 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_9 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_9 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_9 AS Int64)) <= 127 AND min(CAST(procedure_marker_9 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_9 AS Int64)) <= 32767 AND min(CAST(procedure_marker_9 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_9 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_9 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_9) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_9 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_10' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_10 AS Int64)) as min_value,
    max(CAST(procedure_marker_10 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_10 AS Int64)) <= 255 AND min(CAST(procedure_marker_10 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_10 AS Int64)) <= 65535 AND min(CAST(procedure_marker_10 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_10 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_10 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_10 AS Int64)) <= 127 AND min(CAST(procedure_marker_10 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_10 AS Int64)) <= 32767 AND min(CAST(procedure_marker_10 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_10 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_10 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_10) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_10 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_11' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_11 AS Int64)) as min_value,
    max(CAST(procedure_marker_11 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_11 AS Int64)) <= 255 AND min(CAST(procedure_marker_11 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_11 AS Int64)) <= 65535 AND min(CAST(procedure_marker_11 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_11 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_11 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_11 AS Int64)) <= 127 AND min(CAST(procedure_marker_11 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_11 AS Int64)) <= 32767 AND min(CAST(procedure_marker_11 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_11 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_11 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_11) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_11 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_12' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_12 AS Int64)) as min_value,
    max(CAST(procedure_marker_12 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_12 AS Int64)) <= 255 AND min(CAST(procedure_marker_12 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_12 AS Int64)) <= 65535 AND min(CAST(procedure_marker_12 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_12 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_12 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_12 AS Int64)) <= 127 AND min(CAST(procedure_marker_12 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_12 AS Int64)) <= 32767 AND min(CAST(procedure_marker_12 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_12 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_12 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_12) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_12 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_13' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_13 AS Int64)) as min_value,
    max(CAST(procedure_marker_13 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_13 AS Int64)) <= 255 AND min(CAST(procedure_marker_13 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_13 AS Int64)) <= 65535 AND min(CAST(procedure_marker_13 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_13 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_13 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_13 AS Int64)) <= 127 AND min(CAST(procedure_marker_13 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_13 AS Int64)) <= 32767 AND min(CAST(procedure_marker_13 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_13 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_13 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_13) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_13 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_14' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_14 AS Int64)) as min_value,
    max(CAST(procedure_marker_14 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_14 AS Int64)) <= 255 AND min(CAST(procedure_marker_14 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_14 AS Int64)) <= 65535 AND min(CAST(procedure_marker_14 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_14 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_14 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_14 AS Int64)) <= 127 AND min(CAST(procedure_marker_14 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_14 AS Int64)) <= 32767 AND min(CAST(procedure_marker_14 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_14 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_14 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_14) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_14 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_15' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_15 AS Int64)) as min_value,
    max(CAST(procedure_marker_15 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_15 AS Int64)) <= 255 AND min(CAST(procedure_marker_15 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_15 AS Int64)) <= 65535 AND min(CAST(procedure_marker_15 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_15 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_15 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_15 AS Int64)) <= 127 AND min(CAST(procedure_marker_15 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_15 AS Int64)) <= 32767 AND min(CAST(procedure_marker_15 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_15 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_15 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_15) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_15 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_16' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_16 AS Int64)) as min_value,
    max(CAST(procedure_marker_16 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_16 AS Int64)) <= 255 AND min(CAST(procedure_marker_16 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_16 AS Int64)) <= 65535 AND min(CAST(procedure_marker_16 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_16 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_16 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_16 AS Int64)) <= 127 AND min(CAST(procedure_marker_16 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_16 AS Int64)) <= 32767 AND min(CAST(procedure_marker_16 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_16 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_16 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_16) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_16 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_17' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_17 AS Int64)) as min_value,
    max(CAST(procedure_marker_17 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_17 AS Int64)) <= 255 AND min(CAST(procedure_marker_17 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_17 AS Int64)) <= 65535 AND min(CAST(procedure_marker_17 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_17 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_17 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_17 AS Int64)) <= 127 AND min(CAST(procedure_marker_17 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_17 AS Int64)) <= 32767 AND min(CAST(procedure_marker_17 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_17 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_17 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_17) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_17 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_18' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_18 AS Int64)) as min_value,
    max(CAST(procedure_marker_18 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_18 AS Int64)) <= 255 AND min(CAST(procedure_marker_18 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_18 AS Int64)) <= 65535 AND min(CAST(procedure_marker_18 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_18 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_18 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_18 AS Int64)) <= 127 AND min(CAST(procedure_marker_18 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_18 AS Int64)) <= 32767 AND min(CAST(procedure_marker_18 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_18 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_18 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_18) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_18 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_19' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_19 AS Int64)) as min_value,
    max(CAST(procedure_marker_19 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_19 AS Int64)) <= 255 AND min(CAST(procedure_marker_19 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_19 AS Int64)) <= 65535 AND min(CAST(procedure_marker_19 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_19 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_19 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_19 AS Int64)) <= 127 AND min(CAST(procedure_marker_19 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_19 AS Int64)) <= 32767 AND min(CAST(procedure_marker_19 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_19 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_19 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_19) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_19 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_20' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_20 AS Int64)) as min_value,
    max(CAST(procedure_marker_20 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_20 AS Int64)) <= 255 AND min(CAST(procedure_marker_20 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_20 AS Int64)) <= 65535 AND min(CAST(procedure_marker_20 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_20 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_20 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_20 AS Int64)) <= 127 AND min(CAST(procedure_marker_20 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_20 AS Int64)) <= 32767 AND min(CAST(procedure_marker_20 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_20 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_20 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_20) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_20 IS NOT NULL

UNION ALL

SELECT 
    'first_concurrent_procedure_id' as field_name,
    'primary' as record_type,
    min(CAST(first_concurrent_procedure_id AS Int64)) as min_value,
    max(CAST(first_concurrent_procedure_id AS Int64)) as max_value,
    CASE
        WHEN max(CAST(first_concurrent_procedure_id AS Int64)) <= 255 AND min(CAST(first_concurrent_procedure_id AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(first_concurrent_procedure_id AS Int64)) <= 65535 AND min(CAST(first_concurrent_procedure_id AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(first_concurrent_procedure_id AS Int64)) <= 4294967295 AND min(CAST(first_concurrent_procedure_id AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(first_concurrent_procedure_id AS Int64)) <= 127 AND min(CAST(first_concurrent_procedure_id AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(first_concurrent_procedure_id AS Int64)) <= 32767 AND min(CAST(first_concurrent_procedure_id AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(first_concurrent_procedure_id AS Int64)) <= 2147483647 AND min(CAST(first_concurrent_procedure_id AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(first_concurrent_procedure_id) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE first_concurrent_procedure_id IS NOT NULL

UNION ALL

SELECT 
    'first_concurrent_procedure_cfc' as field_name,
    'primary' as record_type,
    min(CAST(first_concurrent_procedure_cfc AS Int64)) as min_value,
    max(CAST(first_concurrent_procedure_cfc AS Int64)) as max_value,
    CASE
        WHEN max(CAST(first_concurrent_procedure_cfc AS Int64)) <= 255 AND min(CAST(first_concurrent_procedure_cfc AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(first_concurrent_procedure_cfc AS Int64)) <= 65535 AND min(CAST(first_concurrent_procedure_cfc AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(first_concurrent_procedure_cfc AS Int64)) <= 4294967295 AND min(CAST(first_concurrent_procedure_cfc AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(first_concurrent_procedure_cfc AS Int64)) <= 127 AND min(CAST(first_concurrent_procedure_cfc AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(first_concurrent_procedure_cfc AS Int64)) <= 32767 AND min(CAST(first_concurrent_procedure_cfc AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(first_concurrent_procedure_cfc AS Int64)) <= 2147483647 AND min(CAST(first_concurrent_procedure_cfc AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(first_concurrent_procedure_cfc) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE first_concurrent_procedure_cfc IS NOT NULL

UNION ALL

SELECT 
    'first_concurrent_procedure_cfcq' as field_name,
    'primary' as record_type,
    min(CAST(first_concurrent_procedure_cfcq AS Int64)) as min_value,
    max(CAST(first_concurrent_procedure_cfcq AS Int64)) as max_value,
    CASE
        WHEN max(CAST(first_concurrent_procedure_cfcq AS Int64)) <= 255 AND min(CAST(first_concurrent_procedure_cfcq AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(first_concurrent_procedure_cfcq AS Int64)) <= 65535 AND min(CAST(first_concurrent_procedure_cfcq AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(first_concurrent_procedure_cfcq AS Int64)) <= 4294967295 AND min(CAST(first_concurrent_procedure_cfcq AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(first_concurrent_procedure_cfcq AS Int64)) <= 127 AND min(CAST(first_concurrent_procedure_cfcq AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(first_concurrent_procedure_cfcq AS Int64)) <= 32767 AND min(CAST(first_concurrent_procedure_cfcq AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(first_concurrent_procedure_cfcq AS Int64)) <= 2147483647 AND min(CAST(first_concurrent_procedure_cfcq AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(first_concurrent_procedure_cfcq) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE first_concurrent_procedure_cfcq IS NOT NULL

UNION ALL

SELECT 
    'first_concurrent_procedure_scfcq' as field_name,
    'primary' as record_type,
    min(CAST(first_concurrent_procedure_scfcq AS Int64)) as min_value,
    max(CAST(first_concurrent_procedure_scfcq AS Int64)) as max_value,
    CASE
        WHEN max(CAST(first_concurrent_procedure_scfcq AS Int64)) <= 255 AND min(CAST(first_concurrent_procedure_scfcq AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(first_concurrent_procedure_scfcq AS Int64)) <= 65535 AND min(CAST(first_concurrent_procedure_scfcq AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(first_concurrent_procedure_scfcq AS Int64)) <= 4294967295 AND min(CAST(first_concurrent_procedure_scfcq AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(first_concurrent_procedure_scfcq AS Int64)) <= 127 AND min(CAST(first_concurrent_procedure_scfcq AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(first_concurrent_procedure_scfcq AS Int64)) <= 32767 AND min(CAST(first_concurrent_procedure_scfcq AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(first_concurrent_procedure_scfcq AS Int64)) <= 2147483647 AND min(CAST(first_concurrent_procedure_scfcq AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(first_concurrent_procedure_scfcq) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE first_concurrent_procedure_scfcq IS NOT NULL

UNION ALL

SELECT 
    'second_concurrent_procedure_id' as field_name,
    'primary' as record_type,
    min(CAST(second_concurrent_procedure_id AS Int64)) as min_value,
    max(CAST(second_concurrent_procedure_id AS Int64)) as max_value,
    CASE
        WHEN max(CAST(second_concurrent_procedure_id AS Int64)) <= 255 AND min(CAST(second_concurrent_procedure_id AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(second_concurrent_procedure_id AS Int64)) <= 65535 AND min(CAST(second_concurrent_procedure_id AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(second_concurrent_procedure_id AS Int64)) <= 4294967295 AND min(CAST(second_concurrent_procedure_id AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(second_concurrent_procedure_id AS Int64)) <= 127 AND min(CAST(second_concurrent_procedure_id AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(second_concurrent_procedure_id AS Int64)) <= 32767 AND min(CAST(second_concurrent_procedure_id AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(second_concurrent_procedure_id AS Int64)) <= 2147483647 AND min(CAST(second_concurrent_procedure_id AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(second_concurrent_procedure_id) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE second_concurrent_procedure_id IS NOT NULL

UNION ALL

SELECT 
    'second_concurrent_procedure_cfc' as field_name,
    'primary' as record_type,
    min(CAST(second_concurrent_procedure_cfc AS Int64)) as min_value,
    max(CAST(second_concurrent_procedure_cfc AS Int64)) as max_value,
    CASE
        WHEN max(CAST(second_concurrent_procedure_cfc AS Int64)) <= 255 AND min(CAST(second_concurrent_procedure_cfc AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(second_concurrent_procedure_cfc AS Int64)) <= 65535 AND min(CAST(second_concurrent_procedure_cfc AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(second_concurrent_procedure_cfc AS Int64)) <= 4294967295 AND min(CAST(second_concurrent_procedure_cfc AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(second_concurrent_procedure_cfc AS Int64)) <= 127 AND min(CAST(second_concurrent_procedure_cfc AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(second_concurrent_procedure_cfc AS Int64)) <= 32767 AND min(CAST(second_concurrent_procedure_cfc AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(second_concurrent_procedure_cfc AS Int64)) <= 2147483647 AND min(CAST(second_concurrent_procedure_cfc AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(second_concurrent_procedure_cfc) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE second_concurrent_procedure_cfc IS NOT NULL

UNION ALL

SELECT 
    'second_concurrent_procedure_cfcq' as field_name,
    'primary' as record_type,
    min(CAST(second_concurrent_procedure_cfcq AS Int64)) as min_value,
    max(CAST(second_concurrent_procedure_cfcq AS Int64)) as max_value,
    CASE
        WHEN max(CAST(second_concurrent_procedure_cfcq AS Int64)) <= 255 AND min(CAST(second_concurrent_procedure_cfcq AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(second_concurrent_procedure_cfcq AS Int64)) <= 65535 AND min(CAST(second_concurrent_procedure_cfcq AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(second_concurrent_procedure_cfcq AS Int64)) <= 4294967295 AND min(CAST(second_concurrent_procedure_cfcq AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(second_concurrent_procedure_cfcq AS Int64)) <= 127 AND min(CAST(second_concurrent_procedure_cfcq AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(second_concurrent_procedure_cfcq AS Int64)) <= 32767 AND min(CAST(second_concurrent_procedure_cfcq AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(second_concurrent_procedure_cfcq AS Int64)) <= 2147483647 AND min(CAST(second_concurrent_procedure_cfcq AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(second_concurrent_procedure_cfcq) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE second_concurrent_procedure_cfcq IS NOT NULL

UNION ALL

SELECT 
    'second_concurrent_procedure_scfcq' as field_name,
    'primary' as record_type,
    min(CAST(second_concurrent_procedure_scfcq AS Int64)) as min_value,
    max(CAST(second_concurrent_procedure_scfcq AS Int64)) as max_value,
    CASE
        WHEN max(CAST(second_concurrent_procedure_scfcq AS Int64)) <= 255 AND min(CAST(second_concurrent_procedure_scfcq AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(second_concurrent_procedure_scfcq AS Int64)) <= 65535 AND min(CAST(second_concurrent_procedure_scfcq AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(second_concurrent_procedure_scfcq AS Int64)) <= 4294967295 AND min(CAST(second_concurrent_procedure_scfcq AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(second_concurrent_procedure_scfcq AS Int64)) <= 127 AND min(CAST(second_concurrent_procedure_scfcq AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(second_concurrent_procedure_scfcq AS Int64)) <= 32767 AND min(CAST(second_concurrent_procedure_scfcq AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(second_concurrent_procedure_scfcq AS Int64)) <= 2147483647 AND min(CAST(second_concurrent_procedure_scfcq AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(second_concurrent_procedure_scfcq) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE second_concurrent_procedure_scfcq IS NOT NULL

UNION ALL

SELECT 
    'ue_vlr_index' as field_name,
    'primary' as record_type,
    min(CAST(ue_vlr_index AS Int64)) as min_value,
    max(CAST(ue_vlr_index AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_vlr_index AS Int64)) <= 255 AND min(CAST(ue_vlr_index AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_vlr_index AS Int64)) <= 65535 AND min(CAST(ue_vlr_index AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_vlr_index AS Int64)) <= 4294967295 AND min(CAST(ue_vlr_index AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_vlr_index AS Int64)) <= 127 AND min(CAST(ue_vlr_index AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_vlr_index AS Int64)) <= 32767 AND min(CAST(ue_vlr_index AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_vlr_index AS Int64)) <= 2147483647 AND min(CAST(ue_vlr_index AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_vlr_index) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_vlr_index IS NOT NULL

UNION ALL

SELECT 
    'enodeb_pcmd_start_time' as field_name,
    'primary' as record_type,
    min(CAST(enodeb_pcmd_start_time AS Int64)) as min_value,
    max(CAST(enodeb_pcmd_start_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(enodeb_pcmd_start_time AS Int64)) <= 255 AND min(CAST(enodeb_pcmd_start_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(enodeb_pcmd_start_time AS Int64)) <= 65535 AND min(CAST(enodeb_pcmd_start_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(enodeb_pcmd_start_time AS Int64)) <= 4294967295 AND min(CAST(enodeb_pcmd_start_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(enodeb_pcmd_start_time AS Int64)) <= 127 AND min(CAST(enodeb_pcmd_start_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(enodeb_pcmd_start_time AS Int64)) <= 32767 AND min(CAST(enodeb_pcmd_start_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(enodeb_pcmd_start_time AS Int64)) <= 2147483647 AND min(CAST(enodeb_pcmd_start_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(enodeb_pcmd_start_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE enodeb_pcmd_start_time IS NOT NULL

UNION ALL

SELECT 
    'enodeb_pcmd_stop_time' as field_name,
    'primary' as record_type,
    min(CAST(enodeb_pcmd_stop_time AS Int64)) as min_value,
    max(CAST(enodeb_pcmd_stop_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(enodeb_pcmd_stop_time AS Int64)) <= 255 AND min(CAST(enodeb_pcmd_stop_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(enodeb_pcmd_stop_time AS Int64)) <= 65535 AND min(CAST(enodeb_pcmd_stop_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(enodeb_pcmd_stop_time AS Int64)) <= 4294967295 AND min(CAST(enodeb_pcmd_stop_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(enodeb_pcmd_stop_time AS Int64)) <= 127 AND min(CAST(enodeb_pcmd_stop_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(enodeb_pcmd_stop_time AS Int64)) <= 32767 AND min(CAST(enodeb_pcmd_stop_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(enodeb_pcmd_stop_time AS Int64)) <= 2147483647 AND min(CAST(enodeb_pcmd_stop_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(enodeb_pcmd_stop_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE enodeb_pcmd_stop_time IS NOT NULL

UNION ALL

SELECT 
    'enodeb_call_final_class' as field_name,
    'primary' as record_type,
    min(CAST(enodeb_call_final_class AS Int64)) as min_value,
    max(CAST(enodeb_call_final_class AS Int64)) as max_value,
    CASE
        WHEN max(CAST(enodeb_call_final_class AS Int64)) <= 255 AND min(CAST(enodeb_call_final_class AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(enodeb_call_final_class AS Int64)) <= 65535 AND min(CAST(enodeb_call_final_class AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(enodeb_call_final_class AS Int64)) <= 4294967295 AND min(CAST(enodeb_call_final_class AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(enodeb_call_final_class AS Int64)) <= 127 AND min(CAST(enodeb_call_final_class AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(enodeb_call_final_class AS Int64)) <= 32767 AND min(CAST(enodeb_call_final_class AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(enodeb_call_final_class AS Int64)) <= 2147483647 AND min(CAST(enodeb_call_final_class AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(enodeb_call_final_class) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE enodeb_call_final_class IS NOT NULL

ORDER BY record_type, field_name;
