-- PCMD Field Type Optimization Analysis - BATCH 4 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'rfsp_index' as field_name,
    'primary' as record_type,
    min(CAST(rfsp_index AS Int64)) as min_value,
    max(CAST(rfsp_index AS Int64)) as max_value,
    CASE
        WHEN max(CAST(rfsp_index AS Int64)) <= 255 AND min(CAST(rfsp_index AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(rfsp_index AS Int64)) <= 65535 AND min(CAST(rfsp_index AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(rfsp_index AS Int64)) <= 4294967295 AND min(CAST(rfsp_index AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(rfsp_index AS Int64)) <= 127 AND min(CAST(rfsp_index AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(rfsp_index AS Int64)) <= 32767 AND min(CAST(rfsp_index AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(rfsp_index AS Int64)) <= 2147483647 AND min(CAST(rfsp_index AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(rfsp_index) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE rfsp_index IS NOT NULL

UNION ALL

SELECT 
    'paging_enb_count_1' as field_name,
    'primary' as record_type,
    min(CAST(paging_enb_count_1 AS Int64)) as min_value,
    max(CAST(paging_enb_count_1 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_enb_count_1 AS Int64)) <= 255 AND min(CAST(paging_enb_count_1 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_enb_count_1 AS Int64)) <= 65535 AND min(CAST(paging_enb_count_1 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_enb_count_1 AS Int64)) <= 4294967295 AND min(CAST(paging_enb_count_1 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_enb_count_1 AS Int64)) <= 127 AND min(CAST(paging_enb_count_1 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_enb_count_1 AS Int64)) <= 32767 AND min(CAST(paging_enb_count_1 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_enb_count_1 AS Int64)) <= 2147483647 AND min(CAST(paging_enb_count_1 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_enb_count_1) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_enb_count_1 IS NOT NULL

UNION ALL

SELECT 
    'paging_enb_count_2' as field_name,
    'primary' as record_type,
    min(CAST(paging_enb_count_2 AS Int64)) as min_value,
    max(CAST(paging_enb_count_2 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_enb_count_2 AS Int64)) <= 255 AND min(CAST(paging_enb_count_2 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_enb_count_2 AS Int64)) <= 65535 AND min(CAST(paging_enb_count_2 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_enb_count_2 AS Int64)) <= 4294967295 AND min(CAST(paging_enb_count_2 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_enb_count_2 AS Int64)) <= 127 AND min(CAST(paging_enb_count_2 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_enb_count_2 AS Int64)) <= 32767 AND min(CAST(paging_enb_count_2 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_enb_count_2 AS Int64)) <= 2147483647 AND min(CAST(paging_enb_count_2 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_enb_count_2) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_enb_count_2 IS NOT NULL

UNION ALL

SELECT 
    'paging_enb_count_3' as field_name,
    'primary' as record_type,
    min(CAST(paging_enb_count_3 AS Int64)) as min_value,
    max(CAST(paging_enb_count_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_enb_count_3 AS Int64)) <= 255 AND min(CAST(paging_enb_count_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_enb_count_3 AS Int64)) <= 65535 AND min(CAST(paging_enb_count_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_enb_count_3 AS Int64)) <= 4294967295 AND min(CAST(paging_enb_count_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_enb_count_3 AS Int64)) <= 127 AND min(CAST(paging_enb_count_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_enb_count_3 AS Int64)) <= 32767 AND min(CAST(paging_enb_count_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_enb_count_3 AS Int64)) <= 2147483647 AND min(CAST(paging_enb_count_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_enb_count_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_enb_count_3 IS NOT NULL

UNION ALL

SELECT 
    'paging_enb_count_4' as field_name,
    'primary' as record_type,
    min(CAST(paging_enb_count_4 AS Int64)) as min_value,
    max(CAST(paging_enb_count_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(paging_enb_count_4 AS Int64)) <= 255 AND min(CAST(paging_enb_count_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(paging_enb_count_4 AS Int64)) <= 65535 AND min(CAST(paging_enb_count_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(paging_enb_count_4 AS Int64)) <= 4294967295 AND min(CAST(paging_enb_count_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(paging_enb_count_4 AS Int64)) <= 127 AND min(CAST(paging_enb_count_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(paging_enb_count_4 AS Int64)) <= 32767 AND min(CAST(paging_enb_count_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(paging_enb_count_4 AS Int64)) <= 2147483647 AND min(CAST(paging_enb_count_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(paging_enb_count_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE paging_enb_count_4 IS NOT NULL

UNION ALL

SELECT 
    'signaling_only_ue' as field_name,
    'primary' as record_type,
    min(CAST(signaling_only_ue AS Int64)) as min_value,
    max(CAST(signaling_only_ue AS Int64)) as max_value,
    CASE
        WHEN max(CAST(signaling_only_ue AS Int64)) <= 255 AND min(CAST(signaling_only_ue AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(signaling_only_ue AS Int64)) <= 65535 AND min(CAST(signaling_only_ue AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(signaling_only_ue AS Int64)) <= 4294967295 AND min(CAST(signaling_only_ue AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(signaling_only_ue AS Int64)) <= 127 AND min(CAST(signaling_only_ue AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(signaling_only_ue AS Int64)) <= 32767 AND min(CAST(signaling_only_ue AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(signaling_only_ue AS Int64)) <= 2147483647 AND min(CAST(signaling_only_ue AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(signaling_only_ue) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE signaling_only_ue IS NOT NULL

UNION ALL

SELECT 
    'num_carrier_aggregation_records' as field_name,
    'primary' as record_type,
    min(CAST(num_carrier_aggregation_records AS Int64)) as min_value,
    max(CAST(num_carrier_aggregation_records AS Int64)) as max_value,
    CASE
        WHEN max(CAST(num_carrier_aggregation_records AS Int64)) <= 255 AND min(CAST(num_carrier_aggregation_records AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(num_carrier_aggregation_records AS Int64)) <= 65535 AND min(CAST(num_carrier_aggregation_records AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(num_carrier_aggregation_records AS Int64)) <= 4294967295 AND min(CAST(num_carrier_aggregation_records AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(num_carrier_aggregation_records AS Int64)) <= 127 AND min(CAST(num_carrier_aggregation_records AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(num_carrier_aggregation_records AS Int64)) <= 32767 AND min(CAST(num_carrier_aggregation_records AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(num_carrier_aggregation_records AS Int64)) <= 2147483647 AND min(CAST(num_carrier_aggregation_records AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(num_carrier_aggregation_records) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE num_carrier_aggregation_records IS NOT NULL

UNION ALL

SELECT 
    'aggregate_voip_gbr_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(aggregate_voip_gbr_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(aggregate_voip_gbr_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE aggregate_voip_gbr_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'format_voip_gbr_lcg_buffer_size' as field_name,
    'primary' as record_type,
    min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) as min_value,
    max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) as max_value,
    CASE
        WHEN max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) <= 255 AND min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) <= 65535 AND min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) <= 4294967295 AND min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) <= 127 AND min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) <= 32767 AND min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) <= 2147483647 AND min(CAST(format_voip_gbr_lcg_buffer_size AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(format_voip_gbr_lcg_buffer_size) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE format_voip_gbr_lcg_buffer_size IS NOT NULL

UNION ALL

SELECT 
    'csg_not_paged_enodeb_count_1' as field_name,
    'primary' as record_type,
    min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) as min_value,
    max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) <= 255 AND min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) <= 65535 AND min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) <= 4294967295 AND min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) <= 127 AND min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) <= 32767 AND min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(csg_not_paged_enodeb_count_1 AS Int64)) <= 2147483647 AND min(CAST(csg_not_paged_enodeb_count_1 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(csg_not_paged_enodeb_count_1) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE csg_not_paged_enodeb_count_1 IS NOT NULL

UNION ALL

SELECT 
    'csg_not_paged_enodeb_count_2' as field_name,
    'primary' as record_type,
    min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) as min_value,
    max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) <= 255 AND min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) <= 65535 AND min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) <= 4294967295 AND min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) <= 127 AND min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) <= 32767 AND min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(csg_not_paged_enodeb_count_2 AS Int64)) <= 2147483647 AND min(CAST(csg_not_paged_enodeb_count_2 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(csg_not_paged_enodeb_count_2) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE csg_not_paged_enodeb_count_2 IS NOT NULL

UNION ALL

SELECT 
    'csg_not_paged_enodeb_count_3' as field_name,
    'primary' as record_type,
    min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) as min_value,
    max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) <= 255 AND min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) <= 65535 AND min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) <= 4294967295 AND min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) <= 127 AND min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) <= 32767 AND min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(csg_not_paged_enodeb_count_3 AS Int64)) <= 2147483647 AND min(CAST(csg_not_paged_enodeb_count_3 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(csg_not_paged_enodeb_count_3) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE csg_not_paged_enodeb_count_3 IS NOT NULL

UNION ALL

SELECT 
    'csg_not_paged_enodeb_count_4' as field_name,
    'primary' as record_type,
    min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) as min_value,
    max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) as max_value,
    CASE
        WHEN max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) <= 255 AND min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) <= 65535 AND min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) <= 4294967295 AND min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) <= 127 AND min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) <= 32767 AND min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(csg_not_paged_enodeb_count_4 AS Int64)) <= 2147483647 AND min(CAST(csg_not_paged_enodeb_count_4 AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(csg_not_paged_enodeb_count_4) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE csg_not_paged_enodeb_count_4 IS NOT NULL

UNION ALL

SELECT 
    'srs_recovery_procedure' as field_name,
    'primary' as record_type,
    min(CAST(srs_recovery_procedure AS Int64)) as min_value,
    max(CAST(srs_recovery_procedure AS Int64)) as max_value,
    CASE
        WHEN max(CAST(srs_recovery_procedure AS Int64)) <= 255 AND min(CAST(srs_recovery_procedure AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(srs_recovery_procedure AS Int64)) <= 65535 AND min(CAST(srs_recovery_procedure AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(srs_recovery_procedure AS Int64)) <= 4294967295 AND min(CAST(srs_recovery_procedure AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(srs_recovery_procedure AS Int64)) <= 127 AND min(CAST(srs_recovery_procedure AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(srs_recovery_procedure AS Int64)) <= 32767 AND min(CAST(srs_recovery_procedure AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(srs_recovery_procedure AS Int64)) <= 2147483647 AND min(CAST(srs_recovery_procedure AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(srs_recovery_procedure) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE srs_recovery_procedure IS NOT NULL

UNION ALL

SELECT 
    'hss_remote_endpoint_index' as field_name,
    'primary' as record_type,
    min(CAST(hss_remote_endpoint_index AS Int64)) as min_value,
    max(CAST(hss_remote_endpoint_index AS Int64)) as max_value,
    CASE
        WHEN max(CAST(hss_remote_endpoint_index AS Int64)) <= 255 AND min(CAST(hss_remote_endpoint_index AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(hss_remote_endpoint_index AS Int64)) <= 65535 AND min(CAST(hss_remote_endpoint_index AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(hss_remote_endpoint_index AS Int64)) <= 4294967295 AND min(CAST(hss_remote_endpoint_index AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(hss_remote_endpoint_index AS Int64)) <= 127 AND min(CAST(hss_remote_endpoint_index AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(hss_remote_endpoint_index AS Int64)) <= 32767 AND min(CAST(hss_remote_endpoint_index AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(hss_remote_endpoint_index AS Int64)) <= 2147483647 AND min(CAST(hss_remote_endpoint_index AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(hss_remote_endpoint_index) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE hss_remote_endpoint_index IS NOT NULL

UNION ALL

SELECT 
    'mme_ue_s1_ap_id' as field_name,
    'primary' as record_type,
    min(CAST(mme_ue_s1_ap_id AS Int64)) as min_value,
    max(CAST(mme_ue_s1_ap_id AS Int64)) as max_value,
    CASE
        WHEN max(CAST(mme_ue_s1_ap_id AS Int64)) <= 255 AND min(CAST(mme_ue_s1_ap_id AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(mme_ue_s1_ap_id AS Int64)) <= 65535 AND min(CAST(mme_ue_s1_ap_id AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(mme_ue_s1_ap_id AS Int64)) <= 4294967295 AND min(CAST(mme_ue_s1_ap_id AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(mme_ue_s1_ap_id AS Int64)) <= 127 AND min(CAST(mme_ue_s1_ap_id AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(mme_ue_s1_ap_id AS Int64)) <= 32767 AND min(CAST(mme_ue_s1_ap_id AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(mme_ue_s1_ap_id AS Int64)) <= 2147483647 AND min(CAST(mme_ue_s1_ap_id AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(mme_ue_s1_ap_id) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE mme_ue_s1_ap_id IS NOT NULL

UNION ALL

SELECT 
    'enodeb_ue_s1_ap_id' as field_name,
    'primary' as record_type,
    min(CAST(enodeb_ue_s1_ap_id AS Int64)) as min_value,
    max(CAST(enodeb_ue_s1_ap_id AS Int64)) as max_value,
    CASE
        WHEN max(CAST(enodeb_ue_s1_ap_id AS Int64)) <= 255 AND min(CAST(enodeb_ue_s1_ap_id AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(enodeb_ue_s1_ap_id AS Int64)) <= 65535 AND min(CAST(enodeb_ue_s1_ap_id AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(enodeb_ue_s1_ap_id AS Int64)) <= 4294967295 AND min(CAST(enodeb_ue_s1_ap_id AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(enodeb_ue_s1_ap_id AS Int64)) <= 127 AND min(CAST(enodeb_ue_s1_ap_id AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(enodeb_ue_s1_ap_id AS Int64)) <= 32767 AND min(CAST(enodeb_ue_s1_ap_id AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(enodeb_ue_s1_ap_id AS Int64)) <= 2147483647 AND min(CAST(enodeb_ue_s1_ap_id AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(enodeb_ue_s1_ap_id) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE enodeb_ue_s1_ap_id IS NOT NULL

UNION ALL

SELECT 
    'ho_from_eutra_prep_request_time' as field_name,
    'primary' as record_type,
    min(CAST(ho_from_eutra_prep_request_time AS Int64)) as min_value,
    max(CAST(ho_from_eutra_prep_request_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ho_from_eutra_prep_request_time AS Int64)) <= 255 AND min(CAST(ho_from_eutra_prep_request_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ho_from_eutra_prep_request_time AS Int64)) <= 65535 AND min(CAST(ho_from_eutra_prep_request_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ho_from_eutra_prep_request_time AS Int64)) <= 4294967295 AND min(CAST(ho_from_eutra_prep_request_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ho_from_eutra_prep_request_time AS Int64)) <= 127 AND min(CAST(ho_from_eutra_prep_request_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ho_from_eutra_prep_request_time AS Int64)) <= 32767 AND min(CAST(ho_from_eutra_prep_request_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ho_from_eutra_prep_request_time AS Int64)) <= 2147483647 AND min(CAST(ho_from_eutra_prep_request_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ho_from_eutra_prep_request_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ho_from_eutra_prep_request_time IS NOT NULL

UNION ALL

SELECT 
    'rrc_connection_setup_request_time' as field_name,
    'primary' as record_type,
    min(CAST(rrc_connection_setup_request_time AS Int64)) as min_value,
    max(CAST(rrc_connection_setup_request_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(rrc_connection_setup_request_time AS Int64)) <= 255 AND min(CAST(rrc_connection_setup_request_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(rrc_connection_setup_request_time AS Int64)) <= 65535 AND min(CAST(rrc_connection_setup_request_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(rrc_connection_setup_request_time AS Int64)) <= 4294967295 AND min(CAST(rrc_connection_setup_request_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(rrc_connection_setup_request_time AS Int64)) <= 127 AND min(CAST(rrc_connection_setup_request_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(rrc_connection_setup_request_time AS Int64)) <= 32767 AND min(CAST(rrc_connection_setup_request_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(rrc_connection_setup_request_time AS Int64)) <= 2147483647 AND min(CAST(rrc_connection_setup_request_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(rrc_connection_setup_request_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE rrc_connection_setup_request_time IS NOT NULL

UNION ALL

SELECT 
    'initial_context_setup_request_time' as field_name,
    'primary' as record_type,
    min(CAST(initial_context_setup_request_time AS Int64)) as min_value,
    max(CAST(initial_context_setup_request_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(initial_context_setup_request_time AS Int64)) <= 255 AND min(CAST(initial_context_setup_request_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(initial_context_setup_request_time AS Int64)) <= 65535 AND min(CAST(initial_context_setup_request_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(initial_context_setup_request_time AS Int64)) <= 4294967295 AND min(CAST(initial_context_setup_request_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(initial_context_setup_request_time AS Int64)) <= 127 AND min(CAST(initial_context_setup_request_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(initial_context_setup_request_time AS Int64)) <= 32767 AND min(CAST(initial_context_setup_request_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(initial_context_setup_request_time AS Int64)) <= 2147483647 AND min(CAST(initial_context_setup_request_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(initial_context_setup_request_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE initial_context_setup_request_time IS NOT NULL

UNION ALL

SELECT 
    'initial_context_setup_response_time' as field_name,
    'primary' as record_type,
    min(CAST(initial_context_setup_response_time AS Int64)) as min_value,
    max(CAST(initial_context_setup_response_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(initial_context_setup_response_time AS Int64)) <= 255 AND min(CAST(initial_context_setup_response_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(initial_context_setup_response_time AS Int64)) <= 65535 AND min(CAST(initial_context_setup_response_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(initial_context_setup_response_time AS Int64)) <= 4294967295 AND min(CAST(initial_context_setup_response_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(initial_context_setup_response_time AS Int64)) <= 127 AND min(CAST(initial_context_setup_response_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(initial_context_setup_response_time AS Int64)) <= 32767 AND min(CAST(initial_context_setup_response_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(initial_context_setup_response_time AS Int64)) <= 2147483647 AND min(CAST(initial_context_setup_response_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(initial_context_setup_response_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE initial_context_setup_response_time IS NOT NULL

UNION ALL

SELECT 
    'avg_additional_erab_setup_time' as field_name,
    'primary' as record_type,
    min(CAST(avg_additional_erab_setup_time AS Int64)) as min_value,
    max(CAST(avg_additional_erab_setup_time AS Int64)) as max_value,
    CASE
        WHEN max(CAST(avg_additional_erab_setup_time AS Int64)) <= 255 AND min(CAST(avg_additional_erab_setup_time AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(avg_additional_erab_setup_time AS Int64)) <= 65535 AND min(CAST(avg_additional_erab_setup_time AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(avg_additional_erab_setup_time AS Int64)) <= 4294967295 AND min(CAST(avg_additional_erab_setup_time AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(avg_additional_erab_setup_time AS Int64)) <= 127 AND min(CAST(avg_additional_erab_setup_time AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(avg_additional_erab_setup_time AS Int64)) <= 32767 AND min(CAST(avg_additional_erab_setup_time AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(avg_additional_erab_setup_time AS Int64)) <= 2147483647 AND min(CAST(avg_additional_erab_setup_time AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(avg_additional_erab_setup_time) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE avg_additional_erab_setup_time IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_duration_5dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_duration_5dl AS Int64)) as min_value,
    max(CAST(ca_activation_duration_5dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_duration_5dl AS Int64)) <= 255 AND min(CAST(ca_activation_duration_5dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_duration_5dl AS Int64)) <= 65535 AND min(CAST(ca_activation_duration_5dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_duration_5dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_duration_5dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_duration_5dl AS Int64)) <= 127 AND min(CAST(ca_activation_duration_5dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_duration_5dl AS Int64)) <= 32767 AND min(CAST(ca_activation_duration_5dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_duration_5dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_duration_5dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_duration_5dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_duration_5dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_tx_vol_2dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_tx_vol_2dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_tx_vol_2dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_tx_vol_2dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_dl_rlc_tx_vol_3dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) as min_value,
    max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) <= 255 AND min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) <= 65535 AND min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) <= 127 AND min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) <= 32767 AND min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_dl_rlc_tx_vol_3dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_dl_rlc_tx_vol_3dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_dl_rlc_tx_vol_3dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_duration_2dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_duration_2dl AS Int64)) as min_value,
    max(CAST(ca_activation_duration_2dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_duration_2dl AS Int64)) <= 255 AND min(CAST(ca_activation_duration_2dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_duration_2dl AS Int64)) <= 65535 AND min(CAST(ca_activation_duration_2dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_duration_2dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_duration_2dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_duration_2dl AS Int64)) <= 127 AND min(CAST(ca_activation_duration_2dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_duration_2dl AS Int64)) <= 32767 AND min(CAST(ca_activation_duration_2dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_duration_2dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_duration_2dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_duration_2dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_duration_2dl IS NOT NULL

UNION ALL

SELECT 
    'ca_activation_duration_3dl' as field_name,
    'primary' as record_type,
    min(CAST(ca_activation_duration_3dl AS Int64)) as min_value,
    max(CAST(ca_activation_duration_3dl AS Int64)) as max_value,
    CASE
        WHEN max(CAST(ca_activation_duration_3dl AS Int64)) <= 255 AND min(CAST(ca_activation_duration_3dl AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(ca_activation_duration_3dl AS Int64)) <= 65535 AND min(CAST(ca_activation_duration_3dl AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(ca_activation_duration_3dl AS Int64)) <= 4294967295 AND min(CAST(ca_activation_duration_3dl AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(ca_activation_duration_3dl AS Int64)) <= 127 AND min(CAST(ca_activation_duration_3dl AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(ca_activation_duration_3dl AS Int64)) <= 32767 AND min(CAST(ca_activation_duration_3dl AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(ca_activation_duration_3dl AS Int64)) <= 2147483647 AND min(CAST(ca_activation_duration_3dl AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(ca_activation_duration_3dl) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE ca_activation_duration_3dl IS NOT NULL

UNION ALL

SELECT 
    'srvcc_1x_rtt_capable' as field_name,
    'primary' as record_type,
    min(CAST(srvcc_1x_rtt_capable AS Int64)) as min_value,
    max(CAST(srvcc_1x_rtt_capable AS Int64)) as max_value,
    CASE
        WHEN max(CAST(srvcc_1x_rtt_capable AS Int64)) <= 255 AND min(CAST(srvcc_1x_rtt_capable AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(srvcc_1x_rtt_capable AS Int64)) <= 65535 AND min(CAST(srvcc_1x_rtt_capable AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(srvcc_1x_rtt_capable AS Int64)) <= 4294967295 AND min(CAST(srvcc_1x_rtt_capable AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(srvcc_1x_rtt_capable AS Int64)) <= 127 AND min(CAST(srvcc_1x_rtt_capable AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(srvcc_1x_rtt_capable AS Int64)) <= 32767 AND min(CAST(srvcc_1x_rtt_capable AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(srvcc_1x_rtt_capable AS Int64)) <= 2147483647 AND min(CAST(srvcc_1x_rtt_capable AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(srvcc_1x_rtt_capable) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE srvcc_1x_rtt_capable IS NOT NULL

UNION ALL

SELECT 
    'num_rrc_connections_established' as field_name,
    'primary' as record_type,
    min(CAST(num_rrc_connections_established AS Int64)) as min_value,
    max(CAST(num_rrc_connections_established AS Int64)) as max_value,
    CASE
        WHEN max(CAST(num_rrc_connections_established AS Int64)) <= 255 AND min(CAST(num_rrc_connections_established AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(num_rrc_connections_established AS Int64)) <= 65535 AND min(CAST(num_rrc_connections_established AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(num_rrc_connections_established AS Int64)) <= 4294967295 AND min(CAST(num_rrc_connections_established AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(num_rrc_connections_established AS Int64)) <= 127 AND min(CAST(num_rrc_connections_established AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(num_rrc_connections_established AS Int64)) <= 32767 AND min(CAST(num_rrc_connections_established AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(num_rrc_connections_established AS Int64)) <= 2147483647 AND min(CAST(num_rrc_connections_established AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(num_rrc_connections_established) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE num_rrc_connections_established IS NOT NULL

UNION ALL

SELECT 
    'num_rrc_connection_failure_records' as field_name,
    'primary' as record_type,
    min(CAST(num_rrc_connection_failure_records AS Int64)) as min_value,
    max(CAST(num_rrc_connection_failure_records AS Int64)) as max_value,
    CASE
        WHEN max(CAST(num_rrc_connection_failure_records AS Int64)) <= 255 AND min(CAST(num_rrc_connection_failure_records AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(num_rrc_connection_failure_records AS Int64)) <= 65535 AND min(CAST(num_rrc_connection_failure_records AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(num_rrc_connection_failure_records AS Int64)) <= 4294967295 AND min(CAST(num_rrc_connection_failure_records AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(num_rrc_connection_failure_records AS Int64)) <= 127 AND min(CAST(num_rrc_connection_failure_records AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(num_rrc_connection_failure_records AS Int64)) <= 32767 AND min(CAST(num_rrc_connection_failure_records AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(num_rrc_connection_failure_records AS Int64)) <= 2147483647 AND min(CAST(num_rrc_connection_failure_records AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count(num_rrc_connection_failure_records) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE num_rrc_connection_failure_records IS NOT NULL

ORDER BY record_type, field_name;
