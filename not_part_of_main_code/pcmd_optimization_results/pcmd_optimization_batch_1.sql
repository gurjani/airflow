-- PCMD Field Type Optimization Analysis - BATCH 1 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'pcmd_version' as field_name,
    'primary' as record_type,
    min(CAST(pcmd_version AS Int64)) as min_value,
    max(CAST(pcmd_version AS Int64)) as max_value,
    CASE
        WHEN max(CAST(pcmd_version AS Int64)) <= 255 AND min(CAST(pcmd_version AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(pcmd_version AS Int64)) <= 65535 AND min(CAST(pcmd_version AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(pcmd_version AS Int64)) <= 4294967295 AND min(CAST(pcmd_version AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(pcmd_version AS Int64)) <= 127 AND min(CAST(pcmd_version AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(pcmd_version AS Int64)) <= 32767 AND min(CAST(pcmd_version AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(pcmd_version AS Int64)) <= 2147483647 AND min(CAST(pcmd_version AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(pcmd_version) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE pcmd_version IS NOT NULL

UNION ALL

SELECT 
    'procedure_id' as field_name,
    'primary' as record_type,
    min(CAST(procedure_id AS Int64)) as min_value,
    max(CAST(procedure_id AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_id AS Int64)) <= 255 AND min(CAST(procedure_id AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_id AS Int64)) <= 65535 AND min(CAST(procedure_id AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_id AS Int64)) <= 4294967295 AND min(CAST(procedure_id AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_id AS Int64)) <= 127 AND min(CAST(procedure_id AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_id AS Int64)) <= 32767 AND min(CAST(procedure_id AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_id AS Int64)) <= 2147483647 AND min(CAST(procedure_id AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_id) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_id IS NOT NULL

UNION ALL

SELECT 
    'record_sequence_number' as field_name,
    'primary' as record_type,
    min(CAST(record_sequence_number AS Int64)) as min_value,
    max(CAST(record_sequence_number AS Int64)) as max_value,
    CASE
        WHEN max(CAST(record_sequence_number AS Int64)) <= 255 AND min(CAST(record_sequence_number AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(record_sequence_number AS Int64)) <= 65535 AND min(CAST(record_sequence_number AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(record_sequence_number AS Int64)) <= 4294967295 AND min(CAST(record_sequence_number AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(record_sequence_number AS Int64)) <= 127 AND min(CAST(record_sequence_number AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(record_sequence_number AS Int64)) <= 32767 AND min(CAST(record_sequence_number AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(record_sequence_number AS Int64)) <= 2147483647 AND min(CAST(record_sequence_number AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(record_sequence_number) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE record_sequence_number IS NOT NULL

UNION ALL

SELECT 
    'service_initiation_number' as field_name,
    'primary' as record_type,
    min(CAST(service_initiation_number AS Int64)) as min_value,
    max(CAST(service_initiation_number AS Int64)) as max_value,
    CASE
        WHEN max(CAST(service_initiation_number AS Int64)) <= 255 AND min(CAST(service_initiation_number AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(service_initiation_number AS Int64)) <= 65535 AND min(CAST(service_initiation_number AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(service_initiation_number AS Int64)) <= 4294967295 AND min(CAST(service_initiation_number AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(service_initiation_number AS Int64)) <= 127 AND min(CAST(service_initiation_number AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(service_initiation_number AS Int64)) <= 32767 AND min(CAST(service_initiation_number AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(service_initiation_number AS Int64)) <= 2147483647 AND min(CAST(service_initiation_number AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(service_initiation_number) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE service_initiation_number IS NOT NULL

UNION ALL

SELECT 
    'procedure_duration' as field_name,
    'primary' as record_type,
    min(CAST(procedure_duration AS Int64)) as min_value,
    max(CAST(procedure_duration AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_duration AS Int64)) <= 255 AND min(CAST(procedure_duration AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_duration AS Int64)) <= 65535 AND min(CAST(procedure_duration AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_duration AS Int64)) <= 4294967295 AND min(CAST(procedure_duration AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_duration AS Int64)) <= 127 AND min(CAST(procedure_duration AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_duration AS Int64)) <= 32767 AND min(CAST(procedure_duration AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_duration AS Int64)) <= 2147483647 AND min(CAST(procedure_duration AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_duration) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_duration IS NOT NULL

UNION ALL

SELECT 
    'procedure_cfc' as field_name,
    'primary' as record_type,
    min(CAST(procedure_cfc AS Int64)) as min_value,
    max(CAST(procedure_cfc AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_cfc AS Int64)) <= 255 AND min(CAST(procedure_cfc AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_cfc AS Int64)) <= 65535 AND min(CAST(procedure_cfc AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_cfc AS Int64)) <= 4294967295 AND min(CAST(procedure_cfc AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_cfc AS Int64)) <= 127 AND min(CAST(procedure_cfc AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_cfc AS Int64)) <= 32767 AND min(CAST(procedure_cfc AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_cfc AS Int64)) <= 2147483647 AND min(CAST(procedure_cfc AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_cfc) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_cfc IS NOT NULL

UNION ALL

SELECT 
    'procedure_cfcq' as field_name,
    'primary' as record_type,
    min(CAST(procedure_cfcq AS Int64)) as min_value,
    max(CAST(procedure_cfcq AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_cfcq AS Int64)) <= 255 AND min(CAST(procedure_cfcq AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_cfcq AS Int64)) <= 65535 AND min(CAST(procedure_cfcq AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_cfcq AS Int64)) <= 4294967295 AND min(CAST(procedure_cfcq AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_cfcq AS Int64)) <= 127 AND min(CAST(procedure_cfcq AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_cfcq AS Int64)) <= 32767 AND min(CAST(procedure_cfcq AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_cfcq AS Int64)) <= 2147483647 AND min(CAST(procedure_cfcq AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_cfcq) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_cfcq IS NOT NULL

UNION ALL

SELECT 
    'procedure_scfcq' as field_name,
    'primary' as record_type,
    min(CAST(procedure_scfcq AS Int64)) as min_value,
    max(CAST(procedure_scfcq AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_scfcq AS Int64)) <= 255 AND min(CAST(procedure_scfcq AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_scfcq AS Int64)) <= 65535 AND min(CAST(procedure_scfcq AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_scfcq AS Int64)) <= 4294967295 AND min(CAST(procedure_scfcq AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_scfcq AS Int64)) <= 127 AND min(CAST(procedure_scfcq AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_scfcq AS Int64)) <= 32767 AND min(CAST(procedure_scfcq AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_scfcq AS Int64)) <= 2147483647 AND min(CAST(procedure_scfcq AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_scfcq) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_scfcq IS NOT NULL

UNION ALL

SELECT 
    'type_of_initiation' as field_name,
    'primary' as record_type,
    min(CAST(type_of_initiation AS Int64)) as min_value,
    max(CAST(type_of_initiation AS Int64)) as max_value,
    CASE
        WHEN max(CAST(type_of_initiation AS Int64)) <= 255 AND min(CAST(type_of_initiation AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(type_of_initiation AS Int64)) <= 65535 AND min(CAST(type_of_initiation AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(type_of_initiation AS Int64)) <= 4294967295 AND min(CAST(type_of_initiation AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(type_of_initiation AS Int64)) <= 127 AND min(CAST(type_of_initiation AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(type_of_initiation AS Int64)) <= 32767 AND min(CAST(type_of_initiation AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(type_of_initiation AS Int64)) <= 2147483647 AND min(CAST(type_of_initiation AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(type_of_initiation) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE type_of_initiation IS NOT NULL

UNION ALL

SELECT 
    'time_of_s1_release' as field_name,
    'primary' as record_type,
    min(CAST(time_of_s1_release AS Int64)) as min_value,
    max(CAST(time_of_s1_release AS Int64)) as max_value,
    CASE
        WHEN max(CAST(time_of_s1_release AS Int64)) <= 255 AND min(CAST(time_of_s1_release AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(time_of_s1_release AS Int64)) <= 65535 AND min(CAST(time_of_s1_release AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(time_of_s1_release AS Int64)) <= 4294967295 AND min(CAST(time_of_s1_release AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(time_of_s1_release AS Int64)) <= 127 AND min(CAST(time_of_s1_release AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(time_of_s1_release AS Int64)) <= 32767 AND min(CAST(time_of_s1_release AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(time_of_s1_release AS Int64)) <= 2147483647 AND min(CAST(time_of_s1_release AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(time_of_s1_release) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE time_of_s1_release IS NOT NULL

UNION ALL

SELECT 
    'number_paging_attempts' as field_name,
    'primary' as record_type,
    min(CAST(number_paging_attempts AS Int64)) as min_value,
    max(CAST(number_paging_attempts AS Int64)) as max_value,
    CASE
        WHEN max(CAST(number_paging_attempts AS Int64)) <= 255 AND min(CAST(number_paging_attempts AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(number_paging_attempts AS Int64)) <= 65535 AND min(CAST(number_paging_attempts AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(number_paging_attempts AS Int64)) <= 4294967295 AND min(CAST(number_paging_attempts AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(number_paging_attempts AS Int64)) <= 127 AND min(CAST(number_paging_attempts AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(number_paging_attempts AS Int64)) <= 32767 AND min(CAST(number_paging_attempts AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(number_paging_attempts AS Int64)) <= 2147483647 AND min(CAST(number_paging_attempts AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(number_paging_attempts) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE number_paging_attempts IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_1' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_1 AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_1 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_1 AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_1 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_1 AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_1 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_1 AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_1 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_1 AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_1 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_1 AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_1 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_1 AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_1 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_1) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_1 IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_1_result' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_1_result AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_1_result AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_1_result AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_1_result AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_1_result AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_1_result AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_1_result AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_1_result AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_1_result AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_1_result AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_1_result AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_1_result AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_1_result AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_1_result AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_1_result) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_1_result IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_2' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_2 AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_2 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_2 AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_2 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_2 AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_2 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_2 AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_2 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_2 AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_2 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_2 AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_2 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_2 AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_2 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_2) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_2 IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_2_result' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_2_result AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_2_result AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_2_result AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_2_result AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_2_result AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_2_result AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_2_result AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_2_result AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_2_result AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_2_result AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_2_result AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_2_result AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_2_result AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_2_result AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_2_result) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_2_result IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_3' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_3 AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_3 AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_3 AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_3 AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_3 AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_3 AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_3 AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_3 IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_3_result' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_3_result AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_3_result AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_3_result AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_3_result AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_3_result AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_3_result AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_3_result AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_3_result AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_3_result AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_3_result AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_3_result AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_3_result AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_3_result AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_3_result AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_3_result) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_3_result IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_4' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_4 AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_4 AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_4 AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_4 AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_4 AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_4 AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_4 AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_4 IS NOT NULL

UNION ALL

SELECT 
    'paging_strategy_attempt_4_result' as field_name,
    'primary' as record_type,
    min(CAST(paging_strategy_attempt_4_result AS Int64)) as min_value,
    max(CAST(paging_strategy_attempt_4_result AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_strategy_attempt_4_result AS Int64)) <= 255 AND min(CAST(paging_strategy_attempt_4_result AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_strategy_attempt_4_result AS Int64)) <= 65535 AND min(CAST(paging_strategy_attempt_4_result AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_strategy_attempt_4_result AS Int64)) <= 4294967295 AND min(CAST(paging_strategy_attempt_4_result AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_strategy_attempt_4_result AS Int64)) <= 127 AND min(CAST(paging_strategy_attempt_4_result AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_strategy_attempt_4_result AS Int64)) <= 32767 AND min(CAST(paging_strategy_attempt_4_result AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_strategy_attempt_4_result AS Int64)) <= 2147483647 AND min(CAST(paging_strategy_attempt_4_result AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_strategy_attempt_4_result) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_strategy_attempt_4_result IS NOT NULL

UNION ALL

SELECT 
    'time_of_service_request' as field_name,
    'primary' as record_type,
    min(CAST(time_of_service_request AS Int64)) as min_value,
    max(CAST(time_of_service_request AS Int64)) as max_value,
    CASE
        WHEN max(CAST(time_of_service_request AS Int64)) <= 255 AND min(CAST(time_of_service_request AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(time_of_service_request AS Int64)) <= 65535 AND min(CAST(time_of_service_request AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(time_of_service_request AS Int64)) <= 4294967295 AND min(CAST(time_of_service_request AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(time_of_service_request AS Int64)) <= 127 AND min(CAST(time_of_service_request AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(time_of_service_request AS Int64)) <= 32767 AND min(CAST(time_of_service_request AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(time_of_service_request AS Int64)) <= 2147483647 AND min(CAST(time_of_service_request AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(time_of_service_request) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE time_of_service_request IS NOT NULL

UNION ALL

SELECT 
    'duration_to_reset_enodeb_sgw' as field_name,
    'primary' as record_type,
    min(CAST(duration_to_reset_enodeb_sgw AS Int64)) as min_value,
    max(CAST(duration_to_reset_enodeb_sgw AS Int64)) as max_value,
    CASE
        WHEN max(CAST(duration_to_reset_enodeb_sgw AS Int64)) <= 255 AND min(CAST(duration_to_reset_enodeb_sgw AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(duration_to_reset_enodeb_sgw AS Int64)) <= 65535 AND min(CAST(duration_to_reset_enodeb_sgw AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(duration_to_reset_enodeb_sgw AS Int64)) <= 4294967295 AND min(CAST(duration_to_reset_enodeb_sgw AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(duration_to_reset_enodeb_sgw AS Int64)) <= 127 AND min(CAST(duration_to_reset_enodeb_sgw AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(duration_to_reset_enodeb_sgw AS Int64)) <= 32767 AND min(CAST(duration_to_reset_enodeb_sgw AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(duration_to_reset_enodeb_sgw AS Int64)) <= 2147483647 AND min(CAST(duration_to_reset_enodeb_sgw AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(duration_to_reset_enodeb_sgw) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE duration_to_reset_enodeb_sgw IS NOT NULL

UNION ALL

SELECT 
    'authentication_duration_time_hss' as field_name,
    'primary' as record_type,
    min(CAST(authentication_duration_time_hss AS Int64)) as min_value,
    max(CAST(authentication_duration_time_hss AS Int64)) as max_value,
    CASE
        WHEN max(CAST(authentication_duration_time_hss AS Int64)) <= 255 AND min(CAST(authentication_duration_time_hss AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(authentication_duration_time_hss AS Int64)) <= 65535 AND min(CAST(authentication_duration_time_hss AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(authentication_duration_time_hss AS Int64)) <= 4294967295 AND min(CAST(authentication_duration_time_hss AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(authentication_duration_time_hss AS Int64)) <= 127 AND min(CAST(authentication_duration_time_hss AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(authentication_duration_time_hss AS Int64)) <= 32767 AND min(CAST(authentication_duration_time_hss AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(authentication_duration_time_hss AS Int64)) <= 2147483647 AND min(CAST(authentication_duration_time_hss AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(authentication_duration_time_hss) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE authentication_duration_time_hss IS NOT NULL

UNION ALL

SELECT 
    'authentication_duration_time_ue' as field_name,
    'primary' as record_type,
    min(CAST(authentication_duration_time_ue AS Int64)) as min_value,
    max(CAST(authentication_duration_time_ue AS Int64)) as max_value,
    CASE
        WHEN max(CAST(authentication_duration_time_ue AS Int64)) <= 255 AND min(CAST(authentication_duration_time_ue AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(authentication_duration_time_ue AS Int64)) <= 65535 AND min(CAST(authentication_duration_time_ue AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(authentication_duration_time_ue AS Int64)) <= 4294967295 AND min(CAST(authentication_duration_time_ue AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(authentication_duration_time_ue AS Int64)) <= 127 AND min(CAST(authentication_duration_time_ue AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(authentication_duration_time_ue AS Int64)) <= 32767 AND min(CAST(authentication_duration_time_ue AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(authentication_duration_time_ue AS Int64)) <= 2147483647 AND min(CAST(authentication_duration_time_ue AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(authentication_duration_time_ue) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE authentication_duration_time_ue IS NOT NULL

UNION ALL

SELECT 
    'ue_protocol_capability_ue' as field_name,
    'primary' as record_type,
    min(CAST(ue_protocol_capability_ue AS Int64)) as min_value,
    max(CAST(ue_protocol_capability_ue AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_protocol_capability_ue AS Int64)) <= 255 AND min(CAST(ue_protocol_capability_ue AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_protocol_capability_ue AS Int64)) <= 65535 AND min(CAST(ue_protocol_capability_ue AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_protocol_capability_ue AS Int64)) <= 4294967295 AND min(CAST(ue_protocol_capability_ue AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_protocol_capability_ue AS Int64)) <= 127 AND min(CAST(ue_protocol_capability_ue AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_protocol_capability_ue AS Int64)) <= 32767 AND min(CAST(ue_protocol_capability_ue AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_protocol_capability_ue AS Int64)) <= 2147483647 AND min(CAST(ue_protocol_capability_ue AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_protocol_capability_ue) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_protocol_capability_ue IS NOT NULL

UNION ALL

SELECT 
    'ue_protocol_capability_hss' as field_name,
    'primary' as record_type,
    min(CAST(ue_protocol_capability_hss AS Int64)) as min_value,
    max(CAST(ue_protocol_capability_hss AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_protocol_capability_hss AS Int64)) <= 255 AND min(CAST(ue_protocol_capability_hss AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_protocol_capability_hss AS Int64)) <= 65535 AND min(CAST(ue_protocol_capability_hss AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_protocol_capability_hss AS Int64)) <= 4294967295 AND min(CAST(ue_protocol_capability_hss AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_protocol_capability_hss AS Int64)) <= 127 AND min(CAST(ue_protocol_capability_hss AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_protocol_capability_hss AS Int64)) <= 32767 AND min(CAST(ue_protocol_capability_hss AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_protocol_capability_hss AS Int64)) <= 2147483647 AND min(CAST(ue_protocol_capability_hss AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_protocol_capability_hss) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_protocol_capability_hss IS NOT NULL

UNION ALL

SELECT 
    'lte_hrpd_capable' as field_name,
    'primary' as record_type,
    min(CAST(lte_hrpd_capable AS Int64)) as min_value,
    max(CAST(lte_hrpd_capable AS Int64)) as max_value,
    CASE
        WHEN max(CAST(lte_hrpd_capable AS Int64)) <= 255 AND min(CAST(lte_hrpd_capable AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(lte_hrpd_capable AS Int64)) <= 65535 AND min(CAST(lte_hrpd_capable AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(lte_hrpd_capable AS Int64)) <= 4294967295 AND min(CAST(lte_hrpd_capable AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(lte_hrpd_capable AS Int64)) <= 127 AND min(CAST(lte_hrpd_capable AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(lte_hrpd_capable AS Int64)) <= 32767 AND min(CAST(lte_hrpd_capable AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(lte_hrpd_capable AS Int64)) <= 2147483647 AND min(CAST(lte_hrpd_capable AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(lte_hrpd_capable) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE lte_hrpd_capable IS NOT NULL

UNION ALL

SELECT 
    'fb_capable' as field_name,
    'primary' as record_type,
    min(CAST(fb_capable AS Int64)) as min_value,
    max(CAST(fb_capable AS Int64)) as max_value,
    CASE
        WHEN max(CAST(fb_capable AS Int64)) <= 255 AND min(CAST(fb_capable AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(fb_capable AS Int64)) <= 65535 AND min(CAST(fb_capable AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(fb_capable AS Int64)) <= 4294967295 AND min(CAST(fb_capable AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(fb_capable AS Int64)) <= 127 AND min(CAST(fb_capable AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(fb_capable AS Int64)) <= 32767 AND min(CAST(fb_capable AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(fb_capable AS Int64)) <= 2147483647 AND min(CAST(fb_capable AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(fb_capable) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE fb_capable IS NOT NULL

UNION ALL

SELECT 
    'srvcc_capable' as field_name,
    'primary' as record_type,
    min(CAST(srvcc_capable AS Int64)) as min_value,
    max(CAST(srvcc_capable AS Int64)) as max_value,
    CASE
        WHEN max(CAST(srvcc_capable AS Int64)) <= 255 AND min(CAST(srvcc_capable AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(srvcc_capable AS Int64)) <= 65535 AND min(CAST(srvcc_capable AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(srvcc_capable AS Int64)) <= 4294967295 AND min(CAST(srvcc_capable AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(srvcc_capable AS Int64)) <= 127 AND min(CAST(srvcc_capable AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(srvcc_capable AS Int64)) <= 32767 AND min(CAST(srvcc_capable AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(srvcc_capable AS Int64)) <= 2147483647 AND min(CAST(srvcc_capable AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(srvcc_capable) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE srvcc_capable IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_1' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_1 AS Int64)) as min_value,
    max(CAST(procedure_marker_1 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_1 AS Int64)) <= 255 AND min(CAST(procedure_marker_1 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_1 AS Int64)) <= 65535 AND min(CAST(procedure_marker_1 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_1 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_1 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_1 AS Int64)) <= 127 AND min(CAST(procedure_marker_1 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_1 AS Int64)) <= 32767 AND min(CAST(procedure_marker_1 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_1 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_1 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_1) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_1 IS NOT NULL

UNION ALL

SELECT 
    'procedure_marker_2' as field_name,
    'primary' as record_type,
    min(CAST(procedure_marker_2 AS Int64)) as min_value,
    max(CAST(procedure_marker_2 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(procedure_marker_2 AS Int64)) <= 255 AND min(CAST(procedure_marker_2 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(procedure_marker_2 AS Int64)) <= 65535 AND min(CAST(procedure_marker_2 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(procedure_marker_2 AS Int64)) <= 4294967295 AND min(CAST(procedure_marker_2 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(procedure_marker_2 AS Int64)) <= 127 AND min(CAST(procedure_marker_2 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(procedure_marker_2 AS Int64)) <= 32767 AND min(CAST(procedure_marker_2 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(procedure_marker_2 AS Int64)) <= 2147483647 AND min(CAST(procedure_marker_2 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(procedure_marker_2) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE procedure_marker_2 IS NOT NULL

ORDER BY record_type, field_name;
