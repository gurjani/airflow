"""
Generate SQL to analyze ALL integer fields from CSV files
"""
import csv

def generate_primary_field_sql(csv_path):
    """Generate SQL for all integer primary fields"""
    sql_parts = []
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            field_name = row['field_name']
            field_type = row['field_type'].lower()
            
            # Only process integer fields
            if field_type not in ('int', 'int64', 'int32', 'int16', 'int8'):
                continue
            
            # Skip EPHEMERAL fields
            if field_name in ('mme_time_zone', 'month_day', 'year', 'procedure_start_time'):
                continue
            
            sql = f"""
SELECT 
    '{field_name}' as field_name,
    'primary' as record_type,
    min(CAST({field_name} AS Int64)) as min_value,
    max(CAST({field_name} AS Int64)) as max_value,
    CASE
        WHEN max(CAST({field_name} AS Int64)) <= 255 AND min(CAST({field_name} AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST({field_name} AS Int64)) <= 65535 AND min(CAST({field_name} AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST({field_name} AS Int64)) <= 4294967295 AND min(CAST({field_name} AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST({field_name} AS Int64)) <= 127 AND min(CAST({field_name} AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST({field_name} AS Int64)) <= 32767 AND min(CAST({field_name} AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST({field_name} AS Int64)) <= 2147483647 AND min(CAST({field_name} AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    count({field_name}) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE {field_name} IS NOT NULL"""
            
            sql_parts.append(sql)
    
    return sql_parts

def generate_secondary_field_sql(csv_path):
    """Generate SQL for all integer secondary fields"""
    sql_parts = []
    
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            field_name = row['field_name']
            field_type = row['field_type'].lower()
            
            # Only process integer fields
            if field_type not in ('int', 'int64', 'int32', 'int16', 'int8'):
                continue
            
            sql = f"""
SELECT 
    '{field_name}' as field_name,
    'secondary' as record_type,
    min(CAST(secondary_records.`0`.{field_name} AS Int64)) as min_value,
    max(CAST(secondary_records.`0`.{field_name} AS Int64)) as max_value,
    CASE
        WHEN max(CAST(secondary_records.`0`.{field_name} AS Int64)) <= 255 
         AND min(CAST(secondary_records.`0`.{field_name} AS Int64)) >= 0 THEN 'UInt8'
        WHEN max(CAST(secondary_records.`0`.{field_name} AS Int64)) <= 65535 
         AND min(CAST(secondary_records.`0`.{field_name} AS Int64)) >= 0 THEN 'UInt16'
        WHEN max(CAST(secondary_records.`0`.{field_name} AS Int64)) <= 4294967295 
         AND min(CAST(secondary_records.`0`.{field_name} AS Int64)) >= 0 THEN 'UInt32'
        WHEN max(CAST(secondary_records.`0`.{field_name} AS Int64)) <= 127 
         AND min(CAST(secondary_records.`0`.{field_name} AS Int64)) >= -128 THEN 'Int8'
        WHEN max(CAST(secondary_records.`0`.{field_name} AS Int64)) <= 32767 
         AND min(CAST(secondary_records.`0`.{field_name} AS Int64)) >= -32768 THEN 'Int16'
        WHEN max(CAST(secondary_records.`0`.{field_name} AS Int64)) <= 2147483647 
         AND min(CAST(secondary_records.`0`.{field_name} AS Int64)) >= -2147483648 THEN 'Int32'
        ELSE 'Int64'
    END as recommended_type,
    countIf(secondary_records.`0`.{field_name} IS NOT NULL) as non_null_count
FROM datalake_prod.pcmd_mme
WHERE NOT empty(secondary_records)"""
            
            sql_parts.append(sql)
    
    return sql_parts

def main():
    """Generate complete SQL file split into batches"""
    config_dir = 'c:/Users/Gkitoshvili/Projects/config/pcmd_fields'
    
    print("Generating SQL for all integer fields...")
    
    # Generate SQL for primary fields
    primary_csv = f'{config_dir}/primary_fields.csv'
    primary_sql = generate_primary_field_sql(primary_csv)
    print(f"Found {len(primary_sql)} integer primary fields")
    
    # Generate SQL for secondary fields
    secondary_csv = f'{config_dir}/secondary_fields.csv'
    secondary_sql = generate_secondary_field_sql(secondary_csv)
    print(f"Found {len(secondary_sql)} integer secondary fields")
    
    # Split into batches of 30 fields each to avoid query size limit
    all_sql = primary_sql + secondary_sql
    batch_size = 30
    batches = [all_sql[i:i + batch_size] for i in range(0, len(all_sql), batch_size)]
    
    print(f"\nSplitting into {len(batches)} batches of ~{batch_size} fields each")
    
    # Generate separate files for each batch
    for batch_num, batch in enumerate(batches, 1):
        combined = "\n\nUNION ALL\n".join(batch)
        
        full_sql = f"""-- PCMD Field Type Optimization Analysis - BATCH {batch_num} of {len(batches)}
-- Auto-generated script to analyze integer fields
-- Run this in DBeaver to get min/max ranges and recommended types

{combined}

ORDER BY record_type, field_name;
"""
        
        # Write to file
        output_file = f'c:/Users/Gkitoshvili/Projects/pcmd_optimization_batch_{batch_num}.sql'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(full_sql)
        
        print(f"  ✅ Batch {batch_num}: {output_file} ({len(batch)} fields)")
    
    print(f"\n✅ Generated {len(batches)} SQL batch files")
    print(f"   Total fields to analyze: {len(all_sql)}")
    print(f"   - Primary fields: {len(primary_sql)}")
    print(f"   - Secondary fields: {len(secondary_sql)}")
    print("\n📋 Next steps:")
    print("   1. Run each batch file in DBeaver")
    print("   2. Export/copy the results from each batch")
    print("   3. Combine the results to update your CSV files")

if __name__ == '__main__':
    main()
