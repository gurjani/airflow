-- PCMD Field Type Optimization Analysis - BATCH 8 of 8
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types


SELECT 
    'default_bearer_sgw_user_teid_pdn_type' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_sgw_user_teid_pdn_type IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_ims_apn_handover_indication' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_ims_apn_handover_indication AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_ims_apn_handover_indication IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

UNION ALL

SELECT 
    'default_bearer_5g_capable_pdu' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.default_bearer_5g_capable_pdu AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.default_bearer_5g_capable_pdu IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)

ORDER BY record_type, field_name;
