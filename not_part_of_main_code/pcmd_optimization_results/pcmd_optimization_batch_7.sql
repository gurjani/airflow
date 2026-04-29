-- PCMD Field Type Optimization Analysis - BATCH 7 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'default_bearer_final_class_qualifier' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_final_class_qualifier AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_final_class_qualifier IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_secondary_final_class_qualifier' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_secondary_final_class_qualifier AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_secondary_final_class_qualifier IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'modify_bearer_fail_code' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.modify_bearer_fail_code AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.modify_bearer_fail_code IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_ul_rlc_pdu_tx_volume' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_ul_rlc_pdu_tx_volume IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_num_ttis_ue_ul_rlc_pdu' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_num_ttis_ue_ul_rlc_pdu IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_ul_rlc_sdu_tx_volume' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_ul_rlc_sdu_tx_volume IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_dl_rlc_tx_volume' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_volume AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_dl_rlc_tx_volume IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_dl_rlc_retx_volume' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_retx_volume AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_dl_rlc_retx_volume IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_dl_rlc_tx_time' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_rlc_tx_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_dl_rlc_tx_time IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'total_pdcp_pdus_received_for_tx' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.total_pdcp_pdus_received_for_tx AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.total_pdcp_pdus_received_for_tx IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'num_pdcp_pdus_discarded' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.num_pdcp_pdus_discarded AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.num_pdcp_pdus_discarded IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'num_tertiary_records' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.num_tertiary_records AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.num_tertiary_records IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_is_local_ip_access' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_is_local_ip_access AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_is_local_ip_access IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_dl_non_gbr_unsatisfied_time' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_dl_non_gbr_unsatisfied_time IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_ul_non_gbr_unsatisfied_time' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_ul_non_gbr_unsatisfied_time IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_arp_priority_level' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_priority_level AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_arp_priority_level IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_arp_preemption_capability' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_capability AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_arp_preemption_capability IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_arp_preemption_vulnerability' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_arp_preemption_vulnerability AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_arp_preemption_vulnerability IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_is_low_access_priority' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_is_low_access_priority AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_is_low_access_priority IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_failopen_profile_based_pdn' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_failopen_profile_based_pdn AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_failopen_profile_based_pdn IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_pdn_type' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_pdn_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_pdn_type IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_scef_index' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_scef_index AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_scef_index IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_allowed_apn_qci' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_apn_qci AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_allowed_apn_qci IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_allowed_arp_priority' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_priority AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_allowed_arp_priority IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_allowed_arp_preemption_cap' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_allowed_arp_preemption_cap IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_allowed_arp_preemption_vuln' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_allowed_arp_preemption_vuln IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_pgw_control_teid_value' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_value AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_pgw_control_teid_value IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_pgw_control_teid_pdn_type' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_pgw_control_teid_pdn_type IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_pgw_user_teid_value' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_pgw_user_teid_value AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_pgw_user_teid_value IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_sgw_user_teid_value' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_value AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_sgw_user_teid_value IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

ORDER BY record_type, field_name;
