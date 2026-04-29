-- PCMD Field Type Optimization Analysis - BATCH 6 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'concurrent_procedure_cfc_3' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfc_3 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfc_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfc_3 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfc_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfc_3 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfc_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfc_3 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfc_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfc_3 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfc_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfc_3 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfc_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfc_3 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfc_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfc_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfc_3 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfcq_3' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfcq_3 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfcq_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfcq_3 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfcq_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfcq_3 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfcq_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfcq_3 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfcq_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfcq_3 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfcq_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfcq_3 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfcq_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfcq_3 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfcq_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfcq_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfcq_3 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_scfcq_3' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_scfcq_3 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_scfcq_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_scfcq_3 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_scfcq_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_scfcq_3 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_scfcq_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_scfcq_3 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_scfcq_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_scfcq_3 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_scfcq_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_scfcq_3 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_scfcq_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_scfcq_3 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_scfcq_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_scfcq_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_scfcq_3 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_id_4' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_id_4 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_id_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_id_4 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_id_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_id_4 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_id_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_id_4 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_id_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_id_4 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_id_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_id_4 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_id_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_id_4 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_id_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_id_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_id_4 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfc_4' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfc_4 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfc_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfc_4 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfc_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfc_4 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfc_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfc_4 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfc_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfc_4 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfc_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfc_4 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfc_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfc_4 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfc_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfc_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfc_4 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfcq_4' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfcq_4 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfcq_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfcq_4 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfcq_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfcq_4 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfcq_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfcq_4 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfcq_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfcq_4 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfcq_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfcq_4 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfcq_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfcq_4 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfcq_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfcq_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfcq_4 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_scfcq_4' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_scfcq_4 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_scfcq_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_scfcq_4 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_scfcq_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_scfcq_4 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_scfcq_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_scfcq_4 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_scfcq_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_scfcq_4 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_scfcq_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_scfcq_4 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_scfcq_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_scfcq_4 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_scfcq_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_scfcq_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_scfcq_4 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_id_5' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_id_5 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_id_5 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_id_5 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_id_5 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_id_5 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_id_5 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_id_5 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_id_5 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_id_5 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_id_5 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_id_5 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_id_5 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_id_5 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_id_5 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_id_5) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_id_5 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfc_5' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfc_5 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfc_5 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfc_5 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfc_5 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfc_5 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfc_5 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfc_5 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfc_5 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfc_5 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfc_5 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfc_5 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfc_5 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfc_5 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfc_5 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfc_5) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfc_5 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfcq_5' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfcq_5 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfcq_5 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfcq_5 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfcq_5 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfcq_5 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfcq_5 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfcq_5 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfcq_5 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfcq_5 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfcq_5 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfcq_5 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfcq_5 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfcq_5 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfcq_5 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfcq_5) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfcq_5 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_scfcq_5' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_scfcq_5 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_scfcq_5 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_scfcq_5 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_scfcq_5 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_scfcq_5 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_scfcq_5 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_scfcq_5 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_scfcq_5 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_scfcq_5 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_scfcq_5 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_scfcq_5 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_scfcq_5 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_scfcq_5 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_scfcq_5 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_scfcq_5) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_scfcq_5 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_id_6' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_id_6 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_id_6 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_id_6 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_id_6 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_id_6 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_id_6 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_id_6 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_id_6 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_id_6 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_id_6 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_id_6 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_id_6 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_id_6 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_id_6 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_id_6) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_id_6 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfc_6' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfc_6 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfc_6 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfc_6 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfc_6 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfc_6 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfc_6 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfc_6 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfc_6 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfc_6 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfc_6 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfc_6 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfc_6 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfc_6 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfc_6 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfc_6) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfc_6 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfcq_6' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfcq_6 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfcq_6 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfcq_6 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfcq_6 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfcq_6 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfcq_6 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfcq_6 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfcq_6 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfcq_6 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfcq_6 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfcq_6 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfcq_6 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfcq_6 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfcq_6 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfcq_6) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfcq_6 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_scfcq_6' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_scfcq_6 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_scfcq_6 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_scfcq_6 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_scfcq_6 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_scfcq_6 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_scfcq_6 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_scfcq_6 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_scfcq_6 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_scfcq_6 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_scfcq_6 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_scfcq_6 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_scfcq_6 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_scfcq_6 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_scfcq_6 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_scfcq_6) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_scfcq_6 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_id_7' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_id_7 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_id_7 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_id_7 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_id_7 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_id_7 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_id_7 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_id_7 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_id_7 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_id_7 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_id_7 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_id_7 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_id_7 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_id_7 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_id_7 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_id_7) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_id_7 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfc_7' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfc_7 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfc_7 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfc_7 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfc_7 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfc_7 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfc_7 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfc_7 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfc_7 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfc_7 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfc_7 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfc_7 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfc_7 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfc_7 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfc_7 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfc_7) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfc_7 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfcq_7' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfcq_7 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfcq_7 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfcq_7 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfcq_7 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfcq_7 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfcq_7 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfcq_7 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfcq_7 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfcq_7 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfcq_7 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfcq_7 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfcq_7 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfcq_7 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfcq_7 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfcq_7) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfcq_7 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_scfcq_7' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_scfcq_7 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_scfcq_7 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_scfcq_7 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_scfcq_7 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_scfcq_7 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_scfcq_7 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_scfcq_7 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_scfcq_7 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_scfcq_7 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_scfcq_7 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_scfcq_7 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_scfcq_7 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_scfcq_7 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_scfcq_7 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_scfcq_7) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_scfcq_7 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_id_8' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_id_8 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_id_8 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_id_8 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_id_8 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_id_8 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_id_8 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_id_8 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_id_8 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_id_8 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_id_8 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_id_8 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_id_8 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_id_8 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_id_8 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_id_8) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_id_8 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfc_8' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfc_8 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfc_8 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfc_8 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfc_8 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfc_8 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfc_8 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfc_8 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfc_8 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfc_8 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfc_8 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfc_8 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfc_8 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfc_8 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfc_8 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfc_8) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfc_8 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_cfcq_8' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_cfcq_8 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_cfcq_8 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_cfcq_8 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_cfcq_8 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_cfcq_8 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_cfcq_8 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_cfcq_8 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_cfcq_8 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_cfcq_8 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_cfcq_8 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_cfcq_8 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_cfcq_8 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_cfcq_8 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_cfcq_8 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_cfcq_8) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_cfcq_8 IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_scfcq_8' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_scfcq_8 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_scfcq_8 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_scfcq_8 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_scfcq_8 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_scfcq_8 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_scfcq_8 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_scfcq_8 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_scfcq_8 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_scfcq_8 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_scfcq_8 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_scfcq_8 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_scfcq_8 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_scfcq_8 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_scfcq_8 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_scfcq_8) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_scfcq_8 IS NOT NULL

UNION ALL

SELECT 
    'default_bearer_create_time' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_create_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_create_time IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_deactivate_time' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_deactivate_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_deactivate_time IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'pmip_or_gtp' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.pmip_or_gtp AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.pmip_or_gtp IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_qci' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_qci AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_qci IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_setup_duration' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_setup_duration AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_setup_duration IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_id' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_id AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_id AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_id IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_final_class' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_final_class IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

ORDER BY record_type, field_name;
