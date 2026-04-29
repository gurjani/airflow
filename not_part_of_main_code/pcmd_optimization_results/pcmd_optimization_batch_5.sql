-- PCMD Field Type Optimization Analysis - BATCH 5 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'tau_active_flag' as field_name,
    'primary' as record_type,
    min(CAST(tau_active_flag AS Int64)) as min_value,
    max(CAST(tau_active_flag AS Int64)) as max_value,
    CASE
        WHEN max(CAST(tau_active_flag AS Int64)) <= 255 AND min(CAST(tau_active_flag AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(tau_active_flag AS Int64)) <= 65535 AND min(CAST(tau_active_flag AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(tau_active_flag AS Int64)) <= 4294967295 AND min(CAST(tau_active_flag AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(tau_active_flag AS Int64)) <= 127 AND min(CAST(tau_active_flag AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(tau_active_flag AS Int64)) <= 32767 AND min(CAST(tau_active_flag AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(tau_active_flag AS Int64)) <= 2147483647 AND min(CAST(tau_active_flag AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(tau_active_flag) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE tau_active_flag IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_duration_6dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_duration_6dl AS Int64)) as min_value,
    max(CAST(ca_activation_duration_6dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_duration_6dl AS Int64)) <= 255 AND min(CAST(ca_activation_duration_6dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_duration_6dl AS Int64)) <= 65535 AND min(CAST(ca_activation_duration_6dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_duration_6dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_duration_6dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_duration_6dl AS Int64)) <= 127 AND min(CAST(ca_activation_duration_6dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_duration_6dl AS Int64)) <= 32767 AND min(CAST(ca_activation_duration_6dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_duration_6dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_duration_6dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_duration_6dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_duration_6dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_tx_vol_6dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_tx_vol_6dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_tx_vol_6dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_tx_vol_6dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_retx_vol_6dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_retx_vol_6dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_retx_vol_6dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_retx_vol_6dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_duration_7dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_duration_7dl AS Int64)) as min_value,
    max(CAST(ca_activation_duration_7dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_duration_7dl AS Int64)) <= 255 AND min(CAST(ca_activation_duration_7dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_duration_7dl AS Int64)) <= 65535 AND min(CAST(ca_activation_duration_7dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_duration_7dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_duration_7dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_duration_7dl AS Int64)) <= 127 AND min(CAST(ca_activation_duration_7dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_duration_7dl AS Int64)) <= 32767 AND min(CAST(ca_activation_duration_7dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_duration_7dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_duration_7dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_duration_7dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_duration_7dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_tx_vol_7dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_tx_vol_7dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_tx_vol_7dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_tx_vol_7dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_retx_vol_7dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_retx_vol_7dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_retx_vol_7dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_retx_vol_7dl IS NOT NULL

UNION ALL

SELECT 
    'qci1_scheduler_delay_histogram_dl' as field_name,
    'primary' as record_type,
    min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) as min_value,
    max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) <= 255 AND min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) <= 65535 AND min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) <= 4294967295 AND min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) <= 127 AND min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) <= 32767 AND min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) <= 2147483647 AND min(CAST(qci1_scheduler_delay_histogram_dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(qci1_scheduler_delay_histogram_dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE qci1_scheduler_delay_histogram_dl IS NOT NULL

UNION ALL

SELECT 
    'qci1_scheduler_delay_histogram_ul' as field_name,
    'primary' as record_type,
    min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) as min_value,
    max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) as max_value,
    CASE
        WHEN max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) <= 255 AND min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) <= 65535 AND min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) <= 4294967295 AND min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) <= 127 AND min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) <= 32767 AND min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) <= 2147483647 AND min(CAST(qci1_scheduler_delay_histogram_ul AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(qci1_scheduler_delay_histogram_ul) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE qci1_scheduler_delay_histogram_ul IS NOT NULL

UNION ALL

SELECT 
    'qci1_muting_time_info' as field_name,
    'primary' as record_type,
    min(CAST(qci1_muting_time_info AS Int64)) as min_value,
    max(CAST(qci1_muting_time_info AS Int64)) as max_value,
    CASE
        WHEN max(CAST(qci1_muting_time_info AS Int64)) <= 255 AND min(CAST(qci1_muting_time_info AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(qci1_muting_time_info AS Int64)) <= 65535 AND min(CAST(qci1_muting_time_info AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(qci1_muting_time_info AS Int64)) <= 4294967295 AND min(CAST(qci1_muting_time_info AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(qci1_muting_time_info AS Int64)) <= 127 AND min(CAST(qci1_muting_time_info AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(qci1_muting_time_info AS Int64)) <= 32767 AND min(CAST(qci1_muting_time_info AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(qci1_muting_time_info AS Int64)) <= 2147483647 AND min(CAST(qci1_muting_time_info AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(qci1_muting_time_info) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE qci1_muting_time_info IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_duration_4dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_duration_4dl AS Int64)) as min_value,
    max(CAST(ca_activation_duration_4dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_duration_4dl AS Int64)) <= 255 AND min(CAST(ca_activation_duration_4dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_duration_4dl AS Int64)) <= 65535 AND min(CAST(ca_activation_duration_4dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_duration_4dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_duration_4dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_duration_4dl AS Int64)) <= 127 AND min(CAST(ca_activation_duration_4dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_duration_4dl AS Int64)) <= 32767 AND min(CAST(ca_activation_duration_4dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_duration_4dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_duration_4dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_duration_4dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_duration_4dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_tx_vol_4dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_tx_vol_4dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_tx_vol_4dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_tx_vol_4dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_retx_vol_4dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_retx_vol_4dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_retx_vol_4dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_retx_vol_4dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_retx_vol_2dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_retx_vol_2dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_retx_vol_2dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_retx_vol_2dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_retx_vol_3dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_retx_vol_3dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_retx_vol_3dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_retx_vol_3dl IS NOT NULL

UNION ALL

SELECT 
    'psm_capable' as field_name,
    'primary' as record_type,
    min(CAST(psm_capable AS Int64)) as min_value,
    max(CAST(psm_capable AS Int64)) as max_value,
    CASE
        WHEN max(CAST(psm_capable AS Int64)) <= 255 AND min(CAST(psm_capable AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(psm_capable AS Int64)) <= 65535 AND min(CAST(psm_capable AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(psm_capable AS Int64)) <= 4294967295 AND min(CAST(psm_capable AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(psm_capable AS Int64)) <= 127 AND min(CAST(psm_capable AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(psm_capable AS Int64)) <= 32767 AND min(CAST(psm_capable AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(psm_capable AS Int64)) <= 2147483647 AND min(CAST(psm_capable AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(psm_capable) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE psm_capable IS NOT NULL

UNION ALL

SELECT 
    'voice_domain_preference' as field_name,
    'primary' as record_type,
    min(CAST(voice_domain_preference AS Int64)) as min_value,
    max(CAST(voice_domain_preference AS Int64)) as max_value,
    CASE
        WHEN max(CAST(voice_domain_preference AS Int64)) <= 255 AND min(CAST(voice_domain_preference AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(voice_domain_preference AS Int64)) <= 65535 AND min(CAST(voice_domain_preference AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(voice_domain_preference AS Int64)) <= 4294967295 AND min(CAST(voice_domain_preference AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(voice_domain_preference AS Int64)) <= 127 AND min(CAST(voice_domain_preference AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(voice_domain_preference AS Int64)) <= 32767 AND min(CAST(voice_domain_preference AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(voice_domain_preference AS Int64)) <= 2147483647 AND min(CAST(voice_domain_preference AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(voice_domain_preference) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE voice_domain_preference IS NOT NULL

UNION ALL

SELECT 
    'ue_usage_type' as field_name,
    'primary' as record_type,
    min(CAST(ue_usage_type AS Int64)) as min_value,
    max(CAST(ue_usage_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_usage_type AS Int64)) <= 255 AND min(CAST(ue_usage_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_usage_type AS Int64)) <= 65535 AND min(CAST(ue_usage_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_usage_type AS Int64)) <= 4294967295 AND min(CAST(ue_usage_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_usage_type AS Int64)) <= 127 AND min(CAST(ue_usage_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_usage_type AS Int64)) <= 32767 AND min(CAST(ue_usage_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_usage_type AS Int64)) <= 2147483647 AND min(CAST(ue_usage_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_usage_type) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_usage_type IS NOT NULL

UNION ALL

SELECT 
    'edrx_cycle_length' as field_name,
    'primary' as record_type,
    min(CAST(edrx_cycle_length AS Int64)) as min_value,
    max(CAST(edrx_cycle_length AS Int64)) as max_value,
    CASE
        WHEN max(CAST(edrx_cycle_length AS Int64)) <= 255 AND min(CAST(edrx_cycle_length AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(edrx_cycle_length AS Int64)) <= 65535 AND min(CAST(edrx_cycle_length AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(edrx_cycle_length AS Int64)) <= 4294967295 AND min(CAST(edrx_cycle_length AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(edrx_cycle_length AS Int64)) <= 127 AND min(CAST(edrx_cycle_length AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(edrx_cycle_length AS Int64)) <= 32767 AND min(CAST(edrx_cycle_length AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(edrx_cycle_length AS Int64)) <= 2147483647 AND min(CAST(edrx_cycle_length AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(edrx_cycle_length) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE edrx_cycle_length IS NOT NULL

UNION ALL

SELECT 
    'edrx_paging_time_window_length' as field_name,
    'primary' as record_type,
    min(CAST(edrx_paging_time_window_length AS Int64)) as min_value,
    max(CAST(edrx_paging_time_window_length AS Int64)) as max_value,
    CASE
        WHEN max(CAST(edrx_paging_time_window_length AS Int64)) <= 255 AND min(CAST(edrx_paging_time_window_length AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(edrx_paging_time_window_length AS Int64)) <= 65535 AND min(CAST(edrx_paging_time_window_length AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(edrx_paging_time_window_length AS Int64)) <= 4294967295 AND min(CAST(edrx_paging_time_window_length AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(edrx_paging_time_window_length AS Int64)) <= 127 AND min(CAST(edrx_paging_time_window_length AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(edrx_paging_time_window_length AS Int64)) <= 32767 AND min(CAST(edrx_paging_time_window_length AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(edrx_paging_time_window_length AS Int64)) <= 2147483647 AND min(CAST(edrx_paging_time_window_length AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(edrx_paging_time_window_length) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE edrx_paging_time_window_length IS NOT NULL

UNION ALL

SELECT 
    'edrx_paging_opportunity_time' as field_name,
    'primary' as record_type,
    min(CAST(edrx_paging_opportunity_time AS Int64)) as min_value,
    max(CAST(edrx_paging_opportunity_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(edrx_paging_opportunity_time AS Int64)) <= 255 AND min(CAST(edrx_paging_opportunity_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(edrx_paging_opportunity_time AS Int64)) <= 65535 AND min(CAST(edrx_paging_opportunity_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(edrx_paging_opportunity_time AS Int64)) <= 4294967295 AND min(CAST(edrx_paging_opportunity_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(edrx_paging_opportunity_time AS Int64)) <= 127 AND min(CAST(edrx_paging_opportunity_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(edrx_paging_opportunity_time AS Int64)) <= 32767 AND min(CAST(edrx_paging_opportunity_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(edrx_paging_opportunity_time AS Int64)) <= 2147483647 AND min(CAST(edrx_paging_opportunity_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(edrx_paging_opportunity_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE edrx_paging_opportunity_time IS NOT NULL

UNION ALL

SELECT 
    'subscription_ue_usage_type' as field_name,
    'primary' as record_type,
    min(CAST(subscription_ue_usage_type AS Int64)) as min_value,
    max(CAST(subscription_ue_usage_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(subscription_ue_usage_type AS Int64)) <= 255 AND min(CAST(subscription_ue_usage_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(subscription_ue_usage_type AS Int64)) <= 65535 AND min(CAST(subscription_ue_usage_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(subscription_ue_usage_type AS Int64)) <= 4294967295 AND min(CAST(subscription_ue_usage_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(subscription_ue_usage_type AS Int64)) <= 127 AND min(CAST(subscription_ue_usage_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(subscription_ue_usage_type AS Int64)) <= 32767 AND min(CAST(subscription_ue_usage_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(subscription_ue_usage_type AS Int64)) <= 2147483647 AND min(CAST(subscription_ue_usage_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(subscription_ue_usage_type) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE subscription_ue_usage_type IS NOT NULL

UNION ALL

SELECT 
    'override_paging_gap_timer' as field_name,
    'primary' as record_type,
    min(CAST(override_paging_gap_timer AS Int64)) as min_value,
    max(CAST(override_paging_gap_timer AS Int64)) as max_value,
    CASE
        WHEN max(CAST(override_paging_gap_timer AS Int64)) <= 255 AND min(CAST(override_paging_gap_timer AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(override_paging_gap_timer AS Int64)) <= 65535 AND min(CAST(override_paging_gap_timer AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(override_paging_gap_timer AS Int64)) <= 4294967295 AND min(CAST(override_paging_gap_timer AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(override_paging_gap_timer AS Int64)) <= 127 AND min(CAST(override_paging_gap_timer AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(override_paging_gap_timer AS Int64)) <= 32767 AND min(CAST(override_paging_gap_timer AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(override_paging_gap_timer AS Int64)) <= 2147483647 AND min(CAST(override_paging_gap_timer AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(override_paging_gap_timer) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE override_paging_gap_timer IS NOT NULL

UNION ALL

SELECT 
    'remaining_service_gap_time' as field_name,
    'primary' as record_type,
    min(CAST(remaining_service_gap_time AS Int64)) as min_value,
    max(CAST(remaining_service_gap_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(remaining_service_gap_time AS Int64)) <= 255 AND min(CAST(remaining_service_gap_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(remaining_service_gap_time AS Int64)) <= 65535 AND min(CAST(remaining_service_gap_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(remaining_service_gap_time AS Int64)) <= 4294967295 AND min(CAST(remaining_service_gap_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(remaining_service_gap_time AS Int64)) <= 127 AND min(CAST(remaining_service_gap_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(remaining_service_gap_time AS Int64)) <= 32767 AND min(CAST(remaining_service_gap_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(remaining_service_gap_time AS Int64)) <= 2147483647 AND min(CAST(remaining_service_gap_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(remaining_service_gap_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE remaining_service_gap_time IS NOT NULL

UNION ALL

SELECT 
    'tau_type' as field_name,
    'primary' as record_type,
    min(CAST(tau_type AS Int64)) as min_value,
    max(CAST(tau_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(tau_type AS Int64)) <= 255 AND min(CAST(tau_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(tau_type AS Int64)) <= 65535 AND min(CAST(tau_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(tau_type AS Int64)) <= 4294967295 AND min(CAST(tau_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(tau_type AS Int64)) <= 127 AND min(CAST(tau_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(tau_type AS Int64)) <= 32767 AND min(CAST(tau_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(tau_type AS Int64)) <= 2147483647 AND min(CAST(tau_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(tau_type) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE tau_type IS NOT NULL

UNION ALL

SELECT 
    'used_ue_usage_type' as field_name,
    'primary' as record_type,
    min(CAST(used_ue_usage_type AS Int64)) as min_value,
    max(CAST(used_ue_usage_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(used_ue_usage_type AS Int64)) <= 255 AND min(CAST(used_ue_usage_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(used_ue_usage_type AS Int64)) <= 65535 AND min(CAST(used_ue_usage_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(used_ue_usage_type AS Int64)) <= 4294967295 AND min(CAST(used_ue_usage_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(used_ue_usage_type AS Int64)) <= 127 AND min(CAST(used_ue_usage_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(used_ue_usage_type AS Int64)) <= 32767 AND min(CAST(used_ue_usage_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(used_ue_usage_type AS Int64)) <= 2147483647 AND min(CAST(used_ue_usage_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(used_ue_usage_type) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE used_ue_usage_type IS NOT NULL

UNION ALL

SELECT 
    'scef_link_index' as field_name,
    'primary' as record_type,
    min(CAST(scef_link_index AS Int64)) as min_value,
    max(CAST(scef_link_index AS Int64)) as max_value,
    CASE
        WHEN max(CAST(scef_link_index AS Int64)) <= 255 AND min(CAST(scef_link_index AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(scef_link_index AS Int64)) <= 65535 AND min(CAST(scef_link_index AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(scef_link_index AS Int64)) <= 4294967295 AND min(CAST(scef_link_index AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(scef_link_index AS Int64)) <= 127 AND min(CAST(scef_link_index AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(scef_link_index AS Int64)) <= 32767 AND min(CAST(scef_link_index AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(scef_link_index AS Int64)) <= 2147483647 AND min(CAST(scef_link_index AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(scef_link_index) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE scef_link_index IS NOT NULL

UNION ALL

SELECT 
    'n1_mode_supported' as field_name,
    'primary' as record_type,
    min(CAST(n1_mode_supported AS Int64)) as min_value,
    max(CAST(n1_mode_supported AS Int64)) as max_value,
    CASE
        WHEN max(CAST(n1_mode_supported AS Int64)) <= 255 AND min(CAST(n1_mode_supported AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(n1_mode_supported AS Int64)) <= 65535 AND min(CAST(n1_mode_supported AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(n1_mode_supported AS Int64)) <= 4294967295 AND min(CAST(n1_mode_supported AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(n1_mode_supported AS Int64)) <= 127 AND min(CAST(n1_mode_supported AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(n1_mode_supported AS Int64)) <= 32767 AND min(CAST(n1_mode_supported AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(n1_mode_supported AS Int64)) <= 2147483647 AND min(CAST(n1_mode_supported AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(n1_mode_supported) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE n1_mode_supported IS NOT NULL

UNION ALL

SELECT 
    'ue_radio_capability_ie_length' as field_name,
    'primary' as record_type,
    min(CAST(ue_radio_capability_ie_length AS Int64)) as min_value,
    max(CAST(ue_radio_capability_ie_length AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_radio_capability_ie_length AS Int64)) <= 255 AND min(CAST(ue_radio_capability_ie_length AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_radio_capability_ie_length AS Int64)) <= 65535 AND min(CAST(ue_radio_capability_ie_length AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_radio_capability_ie_length AS Int64)) <= 4294967295 AND min(CAST(ue_radio_capability_ie_length AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_radio_capability_ie_length AS Int64)) <= 127 AND min(CAST(ue_radio_capability_ie_length AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_radio_capability_ie_length AS Int64)) <= 32767 AND min(CAST(ue_radio_capability_ie_length AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_radio_capability_ie_length AS Int64)) <= 2147483647 AND min(CAST(ue_radio_capability_ie_length AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_radio_capability_ie_length) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_radio_capability_ie_length IS NOT NULL

UNION ALL

SELECT 
    'concurrent_procedure_id_3' as field_name,
    'primary' as record_type,
    min(CAST(concurrent_procedure_id_3 AS Int64)) as min_value,
    max(CAST(concurrent_procedure_id_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(concurrent_procedure_id_3 AS Int64)) <= 255 AND min(CAST(concurrent_procedure_id_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(concurrent_procedure_id_3 AS Int64)) <= 65535 AND min(CAST(concurrent_procedure_id_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(concurrent_procedure_id_3 AS Int64)) <= 4294967295 AND min(CAST(concurrent_procedure_id_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(concurrent_procedure_id_3 AS Int64)) <= 127 AND min(CAST(concurrent_procedure_id_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(concurrent_procedure_id_3 AS Int64)) <= 32767 AND min(CAST(concurrent_procedure_id_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(concurrent_procedure_id_3 AS Int64)) <= 2147483647 AND min(CAST(concurrent_procedure_id_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(concurrent_procedure_id_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE concurrent_procedure_id_3 IS NOT NULL

ORDER BY record_type, field_name;
