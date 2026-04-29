"""
Parse actual data findings JSON and create human-readable report
"""
import json

def parse_findings_json(json_file):
    """Parse the findings JSON file"""
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data


def create_readable_findings(findings_file):
    """Create human-readable version of findings"""
    findings = parse_findings_json(findings_file)
    
    output_file = 'c:/Users/Gkitoshvili/Projects/pcmd_actual_data_findings.txt'
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("=" * 100 + "\n")
        f.write("PCMD ACTUAL DATA ANALYSIS - Field Type Findings\n")
        f.write("=" * 100 + "\n\n")
        
        # Group by record type
        primary = [f for f in findings if f['record_type'] == 'primary']
        secondary = [f for f in findings if f['record_type'] == 'secondary']
        
        # Primary fields
        f.write("PRIMARY FIELDS\n")
        f.write("-" * 100 + "\n")
        f.write(f"{'Field Name':<50} {'Min':<12} {'Max':<12} {'Type':<12} {'Count'}\n")
        f.write("-" * 100 + "\n")
        
        for item in primary:
            field_name = item['field_name']
            min_val = str(item.get('min_value', ''))[:10]
            max_val = str(item.get('max_value', ''))[:10]
            rec_type = item.get('recommended_type', '.')
            count = item.get('non_null_count', 0)
            
            if count == 0:
                f.write(f"{field_name:<50} {'EMPTY':<12} {'EMPTY':<12} {'N/A':<12} {count}\n")
            else:
                f.write(f"{field_name:<50} {min_val:<12} {max_val:<12} {rec_type:<12} {count}\n")
        
        f.write(f"\nTotal Primary Fields: {len(primary)}\n")
        f.write(f"Non-empty: {sum(1 for f in primary if f.get('non_null_count', 0) > 0)}\n")
        
        # Secondary fields
        f.write("\n" + "=" * 100 + "\n")
        f.write("SECONDARY FIELDS\n")
        f.write("-" * 100 + "\n")
        f.write(f"{'Field Name':<50} {'Min':<12} {'Max':<12} {'Type':<12} {'Count'}\n")
        f.write("-" * 100 + "\n")
        
        for item in secondary:
            field_name = item['field_name']
            min_val = str(item.get('min_value', ''))[:10]
            max_val = str(item.get('max_value', ''))[:10]
            rec_type = item.get('recommended_type', '.')
            count = item.get('non_null_count', 0)
            
            if count == 0:
                f.write(f"{field_name:<50} {'EMPTY':<12} {'EMPTY':<12} {'N/A':<12} {count}\n")
            else:
                f.write(f"{field_name:<50} {min_val:<12} {max_val:<12} {rec_type:<12} {count}\n")
        
        f.write(f"\nTotal Secondary Fields: {len(secondary)}\n")
        f.write(f"Non-empty: {sum(1 for f in secondary if f.get('non_null_count', 0) > 0)}\n")
    
    print(f"✅ Created readable findings: {output_file}")

def main():
    """Main function"""
    findings_file = 'c:/Users/Gkitoshvili/Projects/updated_newbook_fixed.json'
    
    print("Creating human-readable findings...")
    create_readable_findings(findings_file)
    
    print("\n✅ Done! Check pcmd_actual_data_findings.txt")

if __name__ == '__main__':
    main()
