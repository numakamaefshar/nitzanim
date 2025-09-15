import pandas as pd
import glob
import os

def main():
    # Define the main folder path
    folder_path = r"C:\Users\Rebecca\Downloads\DNS-Tunnel-Datasets-main"
    
    # Find all CSV files recursively
    csv_pattern = os.path.join(folder_path, "**", "*.csv")
    csv_files = glob.glob(csv_pattern, recursive=True)
    
    print(f"Found {len(csv_files)} CSV files to process...")
    
    # Create an empty list to store DataFrames
    dataframes = []
    
    # Loop through each CSV file and read it
    for csv_file in csv_files:
        try:
            print(f"Reading: {csv_file}")
            df = pd.read_csv(csv_file)
            dataframes.append(df)
            print(f"  Successfully read {len(df)} rows")
        except Exception as e:
            print(f"  Error reading {csv_file}: {str(e)}")
    
    if not dataframes:
        print("No CSV files were successfully read. Exiting...")
        return
    
    # Combine all DataFrames into one
    print(f"\nCombining {len(dataframes)} DataFrames...")
    combined_df = pd.concat(dataframes, ignore_index=True)
    print(f"Combined DataFrame has {len(combined_df)} rows and {len(combined_df.columns)} columns")
    
    # Analyze the data - Top 10 IP destinations
    print("\n" + "="*60)
    print("TOP 10 MOST FREQUENT IP DESTINATIONS")
    print("="*60)
    
    if 'ip.dst' in combined_df.columns:
        ip_counts = combined_df['ip.dst'].value_counts().head(10)
        print(ip_counts)
    else:
        print("Column 'ip.dst' not found in the data")
        ip_counts = None
    
    # Analyze the data - Top 10 domain names
    print("\n" + "="*60)
    print("TOP 10 MOST FREQUENT DOMAIN NAMES")
    print("="*60)
    
    if 'dns.qry.name' in combined_df.columns:
        domain_counts = combined_df['dns.qry.name'].value_counts().head(10)
        print(domain_counts)
    else:
        print("Column 'dns.qry.name' not found in the data")
        domain_counts = None
    
    # Save the combined data
    output_file = "all_dns_combined.csv"
    print(f"\nSaving combined data to {output_file}...")
    
    try:
        combined_df.to_csv(output_file, index=False, encoding='utf-8-sig')
        print(f"Successfully saved {len(combined_df)} rows to {output_file}")
    except Exception as e:
        print(f"Error saving file: {str(e)}")
    
    # Print column information for debugging
    print(f"\nColumns in the combined dataset:")
    for i, col in enumerate(combined_df.columns, 1):
        print(f"  {i}. {col}")

if __name__ == "__main__":
    main()
