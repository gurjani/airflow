-- PCMD Field Type Optimization Analysis - BATCH 3 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'enodeb_call_final_class_qualifier' as field_name,
    'primary' as record_type,
    min(CAST(enodeb_call_final_class_qualifier AS Int64)) as min_value,
    max(CAST(enodeb_call_final_class_qualifier AS Int64)) as max_value,
    CASE
        WHEN max(CAST(enodeb_call_final_class_qualifier AS Int64)) <= 255 AND min(CAST(enodeb_call_final_class_qualifier AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(enodeb_call_final_class_qualifier AS Int64)) <= 65535 AND min(CAST(enodeb_call_final_class_qualifier AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(enodeb_call_final_class_qualifier AS Int64)) <= 4294967295 AND min(CAST(enodeb_call_final_class_qualifier AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(enodeb_call_final_class_qualifier AS Int64)) <= 127 AND min(CAST(enodeb_call_final_class_qualifier AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(enodeb_call_final_class_qualifier AS Int64)) <= 32767 AND min(CAST(enodeb_call_final_class_qualifier AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(enodeb_call_final_class_qualifier AS Int64)) <= 2147483647 AND min(CAST(enodeb_call_final_class_qualifier AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(enodeb_call_final_class_qualifier) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE enodeb_call_final_class_qualifier IS NOT NULL

UNION ALL

SELECT 
    'enodeb_secondary_call_final_class_qualifier' as field_name,
    'primary' as record_type,
    min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) as min_value,
    max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) as max_value,
    CASE
        WHEN max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) <= 255 AND min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) <= 65535 AND min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) <= 4294967295 AND min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) <= 127 AND min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) <= 32767 AND min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) <= 2147483647 AND min(CAST(enodeb_secondary_call_final_class_qualifier AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(enodeb_secondary_call_final_class_qualifier) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE enodeb_secondary_call_final_class_qualifier IS NOT NULL

UNION ALL

SELECT 
    'total_downlink_ttis_ue_scheduled' as field_name,
    'primary' as record_type,
    min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) as min_value,
    max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) as max_value,
    CASE
        WHEN max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) <= 255 AND min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) <= 65535 AND min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) <= 4294967295 AND min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) <= 127 AND min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) <= 32767 AND min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(total_downlink_ttis_ue_scheduled AS Int64)) <= 2147483647 AND min(CAST(total_downlink_ttis_ue_scheduled AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(total_downlink_ttis_ue_scheduled) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE total_downlink_ttis_ue_scheduled IS NOT NULL

UNION ALL

SELECT 
    'last_intercell_intra_enodeb_ho_start_time' as field_name,
    'primary' as record_type,
    min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) as min_value,
    max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) <= 255 AND min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) <= 65535 AND min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) <= 4294967295 AND min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) <= 127 AND min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) <= 32767 AND min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) <= 2147483647 AND min(CAST(last_intercell_intra_enodeb_ho_start_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_intercell_intra_enodeb_ho_start_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_intercell_intra_enodeb_ho_start_time IS NOT NULL

UNION ALL

SELECT 
    'last_intercell_intra_enodeb_ho_failure_code' as field_name,
    'primary' as record_type,
    min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) as min_value,
    max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) <= 255 AND min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) <= 65535 AND min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) <= 4294967295 AND min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) <= 127 AND min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) <= 32767 AND min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) <= 2147483647 AND min(CAST(last_intercell_intra_enodeb_ho_failure_code AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_intercell_intra_enodeb_ho_failure_code) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_intercell_intra_enodeb_ho_failure_code IS NOT NULL

UNION ALL

SELECT 
    'last_inter_enodeb_x2_ho_start_time' as field_name,
    'primary' as record_type,
    min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) as min_value,
    max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) <= 255 AND min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) <= 65535 AND min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) <= 4294967295 AND min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) <= 127 AND min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) <= 32767 AND min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) <= 2147483647 AND min(CAST(last_inter_enodeb_x2_ho_start_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_inter_enodeb_x2_ho_start_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_inter_enodeb_x2_ho_start_time IS NOT NULL

UNION ALL

SELECT 
    'last_inter_enodeb_s1_ho_start_time' as field_name,
    'primary' as record_type,
    min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) as min_value,
    max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) <= 255 AND min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) <= 65535 AND min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) <= 4294967295 AND min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) <= 127 AND min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) <= 32767 AND min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) <= 2147483647 AND min(CAST(last_inter_enodeb_s1_ho_start_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_inter_enodeb_s1_ho_start_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_inter_enodeb_s1_ho_start_time IS NOT NULL

UNION ALL

SELECT 
    'last_intracell_intra_enodeb_ho_start_time' as field_name,
    'primary' as record_type,
    min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) as min_value,
    max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) <= 255 AND min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) <= 65535 AND min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) <= 4294967295 AND min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) <= 127 AND min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) <= 32767 AND min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) <= 2147483647 AND min(CAST(last_intracell_intra_enodeb_ho_start_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_intracell_intra_enodeb_ho_start_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_intracell_intra_enodeb_ho_start_time IS NOT NULL

UNION ALL

SELECT 
    'lte_to_utra_mobility_time' as field_name,
    'primary' as record_type,
    min(CAST(lte_to_utra_mobility_time AS Int64)) as min_value,
    max(CAST(lte_to_utra_mobility_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(lte_to_utra_mobility_time AS Int64)) <= 255 AND min(CAST(lte_to_utra_mobility_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(lte_to_utra_mobility_time AS Int64)) <= 65535 AND min(CAST(lte_to_utra_mobility_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(lte_to_utra_mobility_time AS Int64)) <= 4294967295 AND min(CAST(lte_to_utra_mobility_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(lte_to_utra_mobility_time AS Int64)) <= 127 AND min(CAST(lte_to_utra_mobility_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(lte_to_utra_mobility_time AS Int64)) <= 32767 AND min(CAST(lte_to_utra_mobility_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(lte_to_utra_mobility_time AS Int64)) <= 2147483647 AND min(CAST(lte_to_utra_mobility_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(lte_to_utra_mobility_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE lte_to_utra_mobility_time IS NOT NULL

UNION ALL

SELECT 
    'lte_to_geran_mobility_time' as field_name,
    'primary' as record_type,
    min(CAST(lte_to_geran_mobility_time AS Int64)) as min_value,
    max(CAST(lte_to_geran_mobility_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(lte_to_geran_mobility_time AS Int64)) <= 255 AND min(CAST(lte_to_geran_mobility_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(lte_to_geran_mobility_time AS Int64)) <= 65535 AND min(CAST(lte_to_geran_mobility_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(lte_to_geran_mobility_time AS Int64)) <= 4294967295 AND min(CAST(lte_to_geran_mobility_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(lte_to_geran_mobility_time AS Int64)) <= 127 AND min(CAST(lte_to_geran_mobility_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(lte_to_geran_mobility_time AS Int64)) <= 32767 AND min(CAST(lte_to_geran_mobility_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(lte_to_geran_mobility_time AS Int64)) <= 2147483647 AND min(CAST(lte_to_geran_mobility_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(lte_to_geran_mobility_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE lte_to_geran_mobility_time IS NOT NULL

UNION ALL

SELECT 
    'ehrpd_handover_ue_redirection_time' as field_name,
    'primary' as record_type,
    min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) as min_value,
    max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) <= 255 AND min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) <= 65535 AND min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) <= 4294967295 AND min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) <= 127 AND min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) <= 32767 AND min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ehrpd_handover_ue_redirection_time AS Int64)) <= 2147483647 AND min(CAST(ehrpd_handover_ue_redirection_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ehrpd_handover_ue_redirection_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ehrpd_handover_ue_redirection_time IS NOT NULL

UNION ALL

SELECT 
    'first_round_trip_delay' as field_name,
    'primary' as record_type,
    min(CAST(first_round_trip_delay AS Int64)) as min_value,
    max(CAST(first_round_trip_delay AS Int64)) as max_value,
    CASE
        WHEN max(CAST(first_round_trip_delay AS Int64)) <= 255 AND min(CAST(first_round_trip_delay AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(first_round_trip_delay AS Int64)) <= 65535 AND min(CAST(first_round_trip_delay AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(first_round_trip_delay AS Int64)) <= 4294967295 AND min(CAST(first_round_trip_delay AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(first_round_trip_delay AS Int64)) <= 127 AND min(CAST(first_round_trip_delay AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(first_round_trip_delay AS Int64)) <= 32767 AND min(CAST(first_round_trip_delay AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(first_round_trip_delay AS Int64)) <= 2147483647 AND min(CAST(first_round_trip_delay AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(first_round_trip_delay) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE first_round_trip_delay IS NOT NULL

UNION ALL

SELECT 
    'last_round_trip_delay' as field_name,
    'primary' as record_type,
    min(CAST(last_round_trip_delay AS Int64)) as min_value,
    max(CAST(last_round_trip_delay AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_round_trip_delay AS Int64)) <= 255 AND min(CAST(last_round_trip_delay AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_round_trip_delay AS Int64)) <= 65535 AND min(CAST(last_round_trip_delay AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_round_trip_delay AS Int64)) <= 4294967295 AND min(CAST(last_round_trip_delay AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_round_trip_delay AS Int64)) <= 127 AND min(CAST(last_round_trip_delay AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_round_trip_delay AS Int64)) <= 32767 AND min(CAST(last_round_trip_delay AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_round_trip_delay AS Int64)) <= 2147483647 AND min(CAST(last_round_trip_delay AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_round_trip_delay) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_round_trip_delay IS NOT NULL

UNION ALL

SELECT 
    'format_signaling_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(format_signaling_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(format_signaling_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(format_signaling_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(format_signaling_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(format_signaling_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(format_signaling_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(format_signaling_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(format_signaling_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(format_signaling_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(format_signaling_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(format_signaling_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(format_signaling_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(format_signaling_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(format_signaling_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(format_signaling_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE format_signaling_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'aggregate_signaling_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(aggregate_signaling_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(aggregate_signaling_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE aggregate_signaling_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'format_gbr_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(format_gbr_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(format_gbr_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(format_gbr_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(format_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(format_gbr_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(format_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(format_gbr_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(format_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(format_gbr_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(format_gbr_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(format_gbr_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(format_gbr_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(format_gbr_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(format_gbr_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(format_gbr_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE format_gbr_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'format_non_gbr_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(format_non_gbr_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(format_non_gbr_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(format_non_gbr_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE format_non_gbr_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'aggregate_non_gbr_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(aggregate_non_gbr_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(aggregate_non_gbr_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE aggregate_non_gbr_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'cell_measurement_reports' as field_name,
    'primary' as record_type,
    min(CAST(cell_measurement_reports AS Int64)) as min_value,
    max(CAST(cell_measurement_reports AS Int64)) as max_value,
    CASE
        WHEN max(CAST(cell_measurement_reports AS Int64)) <= 255 AND min(CAST(cell_measurement_reports AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(cell_measurement_reports AS Int64)) <= 65535 AND min(CAST(cell_measurement_reports AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(cell_measurement_reports AS Int64)) <= 4294967295 AND min(CAST(cell_measurement_reports AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(cell_measurement_reports AS Int64)) <= 127 AND min(CAST(cell_measurement_reports AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(cell_measurement_reports AS Int64)) <= 32767 AND min(CAST(cell_measurement_reports AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(cell_measurement_reports AS Int64)) <= 2147483647 AND min(CAST(cell_measurement_reports AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(cell_measurement_reports) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE cell_measurement_reports IS NOT NULL

UNION ALL

SELECT 
    'ue_release_number' as field_name,
    'primary' as record_type,
    min(CAST(ue_release_number AS Int64)) as min_value,
    max(CAST(ue_release_number AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_release_number AS Int64)) <= 255 AND min(CAST(ue_release_number AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_release_number AS Int64)) <= 65535 AND min(CAST(ue_release_number AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_release_number AS Int64)) <= 4294967295 AND min(CAST(ue_release_number AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_release_number AS Int64)) <= 127 AND min(CAST(ue_release_number AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_release_number AS Int64)) <= 32767 AND min(CAST(ue_release_number AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_release_number AS Int64)) <= 2147483647 AND min(CAST(ue_release_number AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_release_number) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_release_number IS NOT NULL

UNION ALL

SELECT 
    'last_rtd_report_time' as field_name,
    'primary' as record_type,
    min(CAST(last_rtd_report_time AS Int64)) as min_value,
    max(CAST(last_rtd_report_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_rtd_report_time AS Int64)) <= 255 AND min(CAST(last_rtd_report_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_rtd_report_time AS Int64)) <= 65535 AND min(CAST(last_rtd_report_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_rtd_report_time AS Int64)) <= 4294967295 AND min(CAST(last_rtd_report_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_rtd_report_time AS Int64)) <= 127 AND min(CAST(last_rtd_report_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_rtd_report_time AS Int64)) <= 32767 AND min(CAST(last_rtd_report_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_rtd_report_time AS Int64)) <= 2147483647 AND min(CAST(last_rtd_report_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_rtd_report_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_rtd_report_time IS NOT NULL

UNION ALL

SELECT 
    'first_measurement_report_time' as field_name,
    'primary' as record_type,
    min(CAST(first_measurement_report_time AS Int64)) as min_value,
    max(CAST(first_measurement_report_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(first_measurement_report_time AS Int64)) <= 255 AND min(CAST(first_measurement_report_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(first_measurement_report_time AS Int64)) <= 65535 AND min(CAST(first_measurement_report_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(first_measurement_report_time AS Int64)) <= 4294967295 AND min(CAST(first_measurement_report_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(first_measurement_report_time AS Int64)) <= 127 AND min(CAST(first_measurement_report_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(first_measurement_report_time AS Int64)) <= 32767 AND min(CAST(first_measurement_report_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(first_measurement_report_time AS Int64)) <= 2147483647 AND min(CAST(first_measurement_report_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(first_measurement_report_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE first_measurement_report_time IS NOT NULL

UNION ALL

SELECT 
    'last_measurement_report_time' as field_name,
    'primary' as record_type,
    min(CAST(last_measurement_report_time AS Int64)) as min_value,
    max(CAST(last_measurement_report_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(last_measurement_report_time AS Int64)) <= 255 AND min(CAST(last_measurement_report_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(last_measurement_report_time AS Int64)) <= 65535 AND min(CAST(last_measurement_report_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(last_measurement_report_time AS Int64)) <= 4294967295 AND min(CAST(last_measurement_report_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(last_measurement_report_time AS Int64)) <= 127 AND min(CAST(last_measurement_report_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(last_measurement_report_time AS Int64)) <= 32767 AND min(CAST(last_measurement_report_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(last_measurement_report_time AS Int64)) <= 2147483647 AND min(CAST(last_measurement_report_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(last_measurement_report_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE last_measurement_report_time IS NOT NULL

UNION ALL

SELECT 
    'ue_location_capabilities' as field_name,
    'primary' as record_type,
    min(CAST(ue_location_capabilities AS Int64)) as min_value,
    max(CAST(ue_location_capabilities AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_location_capabilities AS Int64)) <= 255 AND min(CAST(ue_location_capabilities AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_location_capabilities AS Int64)) <= 65535 AND min(CAST(ue_location_capabilities AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_location_capabilities AS Int64)) <= 4294967295 AND min(CAST(ue_location_capabilities AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_location_capabilities AS Int64)) <= 127 AND min(CAST(ue_location_capabilities AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_location_capabilities AS Int64)) <= 32767 AND min(CAST(ue_location_capabilities AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_location_capabilities AS Int64)) <= 2147483647 AND min(CAST(ue_location_capabilities AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_location_capabilities) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_location_capabilities IS NOT NULL

UNION ALL

SELECT 
    'ue_emergency_call' as field_name,
    'primary' as record_type,
    min(CAST(ue_emergency_call AS Int64)) as min_value,
    max(CAST(ue_emergency_call AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_emergency_call AS Int64)) <= 255 AND min(CAST(ue_emergency_call AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_emergency_call AS Int64)) <= 65535 AND min(CAST(ue_emergency_call AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_emergency_call AS Int64)) <= 4294967295 AND min(CAST(ue_emergency_call AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_emergency_call AS Int64)) <= 127 AND min(CAST(ue_emergency_call AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_emergency_call AS Int64)) <= 32767 AND min(CAST(ue_emergency_call AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_emergency_call AS Int64)) <= 2147483647 AND min(CAST(ue_emergency_call AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_emergency_call) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_emergency_call IS NOT NULL

UNION ALL

SELECT 
    'ue_access_priority_type' as field_name,
    'primary' as record_type,
    min(CAST(ue_access_priority_type AS Int64)) as min_value,
    max(CAST(ue_access_priority_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_access_priority_type AS Int64)) <= 255 AND min(CAST(ue_access_priority_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_access_priority_type AS Int64)) <= 65535 AND min(CAST(ue_access_priority_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_access_priority_type AS Int64)) <= 4294967295 AND min(CAST(ue_access_priority_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_access_priority_type AS Int64)) <= 127 AND min(CAST(ue_access_priority_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_access_priority_type AS Int64)) <= 32767 AND min(CAST(ue_access_priority_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_access_priority_type AS Int64)) <= 2147483647 AND min(CAST(ue_access_priority_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_access_priority_type) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_access_priority_type IS NOT NULL

UNION ALL

SELECT 
    'handover_cmd_start_time_source_enb' as field_name,
    'primary' as record_type,
    min(CAST(handover_cmd_start_time_source_enb AS Int64)) as min_value,
    max(CAST(handover_cmd_start_time_source_enb AS Int64)) as max_value,
    CASE
        WHEN max(CAST(handover_cmd_start_time_source_enb AS Int64)) <= 255 AND min(CAST(handover_cmd_start_time_source_enb AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(handover_cmd_start_time_source_enb AS Int64)) <= 65535 AND min(CAST(handover_cmd_start_time_source_enb AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(handover_cmd_start_time_source_enb AS Int64)) <= 4294967295 AND min(CAST(handover_cmd_start_time_source_enb AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(handover_cmd_start_time_source_enb AS Int64)) <= 127 AND min(CAST(handover_cmd_start_time_source_enb AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(handover_cmd_start_time_source_enb AS Int64)) <= 32767 AND min(CAST(handover_cmd_start_time_source_enb AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(handover_cmd_start_time_source_enb AS Int64)) <= 2147483647 AND min(CAST(handover_cmd_start_time_source_enb AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(handover_cmd_start_time_source_enb) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE handover_cmd_start_time_source_enb IS NOT NULL

UNION ALL

SELECT 
    'ue_context_release_time_target_enb' as field_name,
    'primary' as record_type,
    min(CAST(ue_context_release_time_target_enb AS Int64)) as min_value,
    max(CAST(ue_context_release_time_target_enb AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_context_release_time_target_enb AS Int64)) <= 255 AND min(CAST(ue_context_release_time_target_enb AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_context_release_time_target_enb AS Int64)) <= 65535 AND min(CAST(ue_context_release_time_target_enb AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_context_release_time_target_enb AS Int64)) <= 4294967295 AND min(CAST(ue_context_release_time_target_enb AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_context_release_time_target_enb AS Int64)) <= 127 AND min(CAST(ue_context_release_time_target_enb AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_context_release_time_target_enb AS Int64)) <= 32767 AND min(CAST(ue_context_release_time_target_enb AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_context_release_time_target_enb AS Int64)) <= 2147483647 AND min(CAST(ue_context_release_time_target_enb AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_context_release_time_target_enb) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_context_release_time_target_enb IS NOT NULL

UNION ALL

SELECT 
    'ue_context_modification_request_time' as field_name,
    'primary' as record_type,
    min(CAST(ue_context_modification_request_time AS Int64)) as min_value,
    max(CAST(ue_context_modification_request_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ue_context_modification_request_time AS Int64)) <= 255 AND min(CAST(ue_context_modification_request_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ue_context_modification_request_time AS Int64)) <= 65535 AND min(CAST(ue_context_modification_request_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ue_context_modification_request_time AS Int64)) <= 4294967295 AND min(CAST(ue_context_modification_request_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ue_context_modification_request_time AS Int64)) <= 127 AND min(CAST(ue_context_modification_request_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ue_context_modification_request_time AS Int64)) <= 32767 AND min(CAST(ue_context_modification_request_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ue_context_modification_request_time AS Int64)) <= 2147483647 AND min(CAST(ue_context_modification_request_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ue_context_modification_request_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ue_context_modification_request_time IS NOT NULL

UNION ALL

SELECT 
    'num_secondary_records' as field_name,
    'primary' as record_type,
    min(CAST(num_secondary_records AS Int64)) as min_value,
    max(CAST(num_secondary_records AS Int64)) as max_value,
    CASE
        WHEN max(CAST(num_secondary_records AS Int64)) <= 255 AND min(CAST(num_secondary_records AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(num_secondary_records AS Int64)) <= 65535 AND min(CAST(num_secondary_records AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(num_secondary_records AS Int64)) <= 4294967295 AND min(CAST(num_secondary_records AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(num_secondary_records AS Int64)) <= 127 AND min(CAST(num_secondary_records AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(num_secondary_records AS Int64)) <= 32767 AND min(CAST(num_secondary_records AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(num_secondary_records AS Int64)) <= 2147483647 AND min(CAST(num_secondary_records AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(num_secondary_records) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE num_secondary_records IS NOT NULL

ORDER BY record_type, field_name;
