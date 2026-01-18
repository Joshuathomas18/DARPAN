"""
Project Drishti: Data Consolidation Script
Merges all analysis results into a single dashboard_master.csv file
"""

import pandas as pd
import numpy as np
import requests
from io import StringIO
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os
import sys

# Fix Windows encoding issues
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

print("🚀 Project Drishti: Data Consolidation Engine")
print("=" * 60)

# ==========================================
# 1. LOAD DATA FILES
# ==========================================
print("\n📂 Loading data files...")

# Try to load processed files first, then fall back to raw files
omni_df = None
master_df = None

# Check for omni_analysis_results.csv
if os.path.exists("omni_analysis_results.csv"):
    print("   ✅ Found omni_analysis_results.csv")
    omni_df = pd.read_csv("omni_analysis_results.csv")
    if 'pincode' in omni_df.columns:
        omni_df['pincode'] = omni_df['pincode'].astype(str).str.split('.').str[0].str.strip()
else:
    print("   ⚠️ omni_analysis_results.csv not found - will calculate from raw data")

# Check for dashboard_ready_master.csv
if os.path.exists("dashboard_ready_master.csv"):
    print("   ✅ Found dashboard_ready_master.csv")
    master_df = pd.read_csv("dashboard_ready_master.csv")
    if 'pincode' in master_df.columns:
        master_df['pincode'] = master_df['pincode'].astype(str).str.split('.').str[0].str.strip()

# If we don't have processed files, load raw data
if omni_df is None:
    print("\n📥 Loading raw data files...")
    raw_data = {}
    
    files_to_load = {
        'biometric': 'api_data_aadhar_biometric.csv',
        'demographic': 'api_data_aadhar_demographic.csv',
        'enrolment': 'api_data_aadhar_enrolment.csv'
    }
    
    for name, filename in files_to_load.items():
        if os.path.exists(filename):
            print(f"   ✅ Loading {filename}...")
            df = pd.read_csv(filename)
            if 'pincode' in df.columns:
                df['pincode'] = df['pincode'].astype(str).str.split('.').str[0].str.strip()
            raw_data[name] = df
        else:
            print(f"   ⚠️ {filename} not found")

# ==========================================
# 2. CALCULATE METRICS
# ==========================================
print("\n🧠 Calculating intelligence metrics...")

# Start with omni_df if available, otherwise build from raw data
if omni_df is not None:
    df = omni_df.copy()
    print(f"   ✅ Using omni_analysis_results.csv ({len(df)} rows)")
    
    # Merge with dashboard_ready_master if available to get additional columns
    if master_df is not None:
        # Merge on pincode, keeping all columns from both
        df = pd.merge(df, master_df, on='pincode', how='left', suffixes=('', '_master'))
        # If state/district are missing in omni_df, use from master
        if 'state' not in omni_df.columns and 'state' in master_df.columns:
            df['state'] = df['state_master'] if 'state_master' in df.columns else df.get('state', 'Unknown')
        if 'district' not in omni_df.columns and 'district' in master_df.columns:
            df['district'] = df['district_master'] if 'district_master' in df.columns else df.get('district', 'Unknown')
        print("   ✅ Merged with dashboard_ready_master.csv for additional data")
    
    # Ensure we have required columns, calculate if missing
    if 'Phantom_Index' not in df.columns:
        if 'Adult_Life_Proof' in df.columns and 'Total_Adults_Stock' in df.columns:
            df['Phantom_Index'] = df['Adult_Life_Proof'] / (df['Total_Adults_Stock'] + 1)
            print("   ✅ Calculated Phantom_Index")
    
elif 'raw_data' in locals() and len(raw_data) > 0:
    print("   🔧 Building metrics from raw data...")
    
    # Aggregate raw data by pincode
    bio_agg = raw_data['biometric'].groupby('pincode')['bio_age_17_'].sum().rename('Bio_Activity') if 'biometric' in raw_data else pd.Series(dtype=float)
    demo_agg = raw_data['demographic'].groupby('pincode')['demo_age_17_'].sum().rename('Migration_Flow') if 'demographic' in raw_data else pd.Series(dtype=float)
    enrol_agg = raw_data['enrolment'].groupby('pincode')['age_18_greater'].sum().rename('New_Adult_Entries') if 'enrolment' in raw_data else pd.Series(dtype=float)
    
    # Get state/district from first available source
    state_district = None
    for df_name in ['biometric', 'demographic', 'enrolment']:
        if df_name in raw_data and 'state' in raw_data[df_name].columns:
            state_district = raw_data[df_name][['pincode', 'state', 'district']].drop_duplicates('pincode')
            break
    
    # Create master dataframe
    df = pd.concat([bio_agg, demo_agg, enrol_agg], axis=1).fillna(0).reset_index()
    
    if state_district is not None:
        df = pd.merge(df, state_district, on='pincode', how='left')
    
    # Calculate metrics
    df['Labor_Ratio'] = df['Bio_Activity'] / (df['Migration_Flow'] + 1)
    df['Exclusion_Risk'] = df['New_Adult_Entries']
    df['Total_Activity'] = df['Bio_Activity'] + df['Migration_Flow']
    
    # Calculate Phantom_Index (if we have the required columns)
    if 'Adult_Life_Proof' not in df.columns:
        # Use Bio_Activity as proxy for Adult_Life_Proof
        df['Adult_Life_Proof'] = df['Bio_Activity']
    if 'Total_Adults_Stock' not in df.columns:
        # Use Migration_Flow as proxy
        df['Total_Adults_Stock'] = df['Migration_Flow']
    
    df['Phantom_Index'] = df['Adult_Life_Proof'] / (df['Total_Adults_Stock'] + 1)
    
    print(f"   ✅ Built dataframe from raw data ({len(df)} rows)")
else:
    print("   ❌ ERROR: No data files found!")
    exit(1)

# ==========================================
# 3. CALCULATE SLUM RISK SCORE
# ==========================================
if 'Slum_Risk_Score' not in df.columns:
    print("   🔧 Calculating Slum_Risk_Score...")
    
    # Calculate risk factors
    if 'Adult_Mobility_Flow' in df.columns:
        df['Risk_Migration'] = df['Adult_Mobility_Flow'] / (df.get('Total_Adults_Stock', df.get('Migration_Flow', 1)) + 1)
    else:
        df['Risk_Migration'] = df['Migration_Flow'] / (df.get('Total_Adults_Stock', df.get('Migration_Flow', 1)) + 1)
    
    if 'Adult_Mobility_Flow' in df.columns and 'Adult_Life_Proof' in df.columns:
        df['Risk_Infra'] = df['Adult_Mobility_Flow'] - df['Adult_Life_Proof']
    else:
        df['Risk_Infra'] = df['Migration_Flow'] - df.get('Bio_Activity', 0)
    
    if 'Child_Enrolment' in df.columns:
        df['Risk_Family'] = df['Child_Enrolment'] / (df.get('Total_Adults_Stock', df.get('Migration_Flow', 1)) + 1)
    else:
        df['Risk_Family'] = df.get('New_Adult_Entries', 0) / (df.get('Total_Adults_Stock', df.get('Migration_Flow', 1)) + 1)
    
    # Normalize and combine
    df['Slum_Risk_Score'] = (
        df['Risk_Migration'].rank(pct=True) +
        df['Risk_Infra'].rank(pct=True) +
        df['Risk_Family'].rank(pct=True)
    ) / 3
    
    print("   ✅ Calculated Slum_Risk_Score")

# ==========================================
# 4. CALCULATE LABOR INTENSITY
# ==========================================
if 'Labor_Intensity' not in df.columns:
    print("   🔧 Calculating Labor_Intensity...")
    
    if 'Bio_Activity' in df.columns and 'Migration_Flow' in df.columns:
        df['Labor_Intensity'] = df['Bio_Activity'] / (df['Migration_Flow'] + 1)
    elif 'Adult_Life_Proof' in df.columns and 'Adult_Mobility_Flow' in df.columns:
        # Use Adult_Life_Proof (biometric) vs Adult_Mobility_Flow (demographic updates)
        df['Labor_Intensity'] = df['Adult_Life_Proof'] / (df['Adult_Mobility_Flow'] + 1)
    elif 'bio_age_17_' in df.columns and 'demo_age_17_' in df.columns:
        df['Labor_Intensity'] = df['bio_age_17_'] / (df['demo_age_17_'] + 1)
    else:
        df['Labor_Intensity'] = df.get('Labor_Ratio', 0)
    
    print("   ✅ Calculated Labor_Intensity")

# ==========================================
# 5. CALCULATE EXCLUSION RISK (if not present)
# ==========================================
if 'Exclusion_Risk' not in df.columns:
    print("   🔧 Calculating Exclusion_Risk...")
    # Use Digital_Exclusion_Score if available, otherwise use New_Adult_Entries or calculate
    if 'Digital_Exclusion_Score' in df.columns:
        # Scale to count-like metric (multiply by Total_Adults_Stock if available)
        if 'Total_Adults_Stock' in df.columns:
            df['Exclusion_Risk'] = (df['Digital_Exclusion_Score'] * df['Total_Adults_Stock']).fillna(0)
        else:
            df['Exclusion_Risk'] = (df['Digital_Exclusion_Score'] * 1000).fillna(0)  # Scale factor
    elif 'New_Adult_Entries' in df.columns:
        df['Exclusion_Risk'] = df['New_Adult_Entries']
    elif 'New_Kids' in df.columns:
        # Use New_Kids as proxy (new enrolments indicate exclusion)
        df['Exclusion_Risk'] = df['New_Kids']
    else:
        df['Exclusion_Risk'] = 0
    print("   ✅ Calculated Exclusion_Risk")

# ==========================================
# 6. CALCULATE REPLACEMENT RATE (Generation Watch)
# ==========================================
if 'Replacement_Rate' not in df.columns:
    print("   🔧 Calculating Replacement_Rate (Generation Watch)...")
    
    # Replacement Rate = Incoming Students (0-5) / Current Capacity (5-17)
    # Pincode-based matching for precision
    if 'raw_data' in locals() and 'enrolment' in raw_data and 'biometric' in raw_data:
        # A. Incoming Wave (Ages 0-5) - Group by PINCODE
        future_load = raw_data['enrolment'].groupby('pincode')['age_0_5'].sum().reset_index()
        future_load.rename(columns={'age_0_5': 'Incoming_Students'}, inplace=True)
        
        # B. Current Load (Ages 5-17) - Group by PINCODE
        current_load = raw_data['biometric'].groupby('pincode')['bio_age_5_17'].sum().reset_index()
        current_load.rename(columns={'bio_age_5_17': 'Current_Capacity'}, inplace=True)
        
        # C. Merge on PINCODE (inner join - only where both exist)
        edu_df = pd.merge(future_load, current_load, on='pincode', how='inner')
        edu_df['Replacement_Rate'] = edu_df['Incoming_Students'] / (edu_df['Current_Capacity'] + 1)
        
        # D. Classify zones
        def classify_zone(ratio):
            if ratio > 1.5:
                return "Hyper-Growth"
            elif ratio > 1.1:
                return "Moderate-Growth"
            elif ratio < 0.8:
                return "Shrinking"
            else:
                return "Stable"
        
        edu_df['Education_Status'] = edu_df['Replacement_Rate'].apply(classify_zone)
        
        # E. Merge with main dataframe
        df = pd.merge(df, edu_df[['pincode', 'Replacement_Rate', 'Incoming_Students', 'Current_Capacity', 'Education_Status']], 
                     on='pincode', how='left')
        df['Replacement_Rate'] = df['Replacement_Rate'].fillna(0)
        df['Incoming_Students'] = df['Incoming_Students'].fillna(0)
        df['Current_Capacity'] = df['Current_Capacity'].fillna(0)
        df['Education_Status'] = df['Education_Status'].fillna('Unknown')
        
        print("   ✅ Calculated Replacement_Rate from raw data (pincode-based)")
    elif 'Child_Enrolment' in df.columns and 'Student_Retention' in df.columns:
        # Use Child_Enrolment as Incoming Students proxy, Student_Retention as Current Capacity proxy
        df['Replacement_Rate'] = df['Child_Enrolment'] / (df['Student_Retention'] + 1)
        df['Incoming_Students'] = df['Child_Enrolment']
        df['Current_Capacity'] = df['Student_Retention']
        
        def classify_zone(ratio):
            if ratio > 1.5:
                return "Hyper-Growth"
            elif ratio > 1.1:
                return "Moderate-Growth"
            elif ratio < 0.8:
                return "Shrinking"
            else:
                return "Stable"
        
        df['Education_Status'] = df['Replacement_Rate'].apply(classify_zone)
        print("   ✅ Calculated Replacement_Rate from available metrics (proxy)")
    else:
        # Fallback: Use Exclusion_Risk / (Phantom_Index + 1) as proxy
        df['Replacement_Rate'] = df.get('Exclusion_Risk', 0) / (df.get('Phantom_Index', 1) + 1)
        df['Incoming_Students'] = df.get('Exclusion_Risk', 0)
        df['Current_Capacity'] = df.get('Phantom_Index', 1)
        df['Education_Status'] = 'Unknown'
        print("   ⚠️ Calculated Replacement_Rate using fallback method")

# ==========================================
# 7. CALCULATE CLUSTER_ID (AI ZONING)
# ==========================================
if 'Cluster_ID' not in df.columns:
    print("   🔧 Running K-Means clustering for AI Policy Zones...")
    
    # Prepare features for clustering
    features = []
    feature_cols = []
    
    if 'Labor_Intensity' in df.columns:
        features.append(df['Labor_Intensity'].fillna(0))
        feature_cols.append('Labor_Intensity')
    if 'Exclusion_Risk' in df.columns:
        features.append(df['Exclusion_Risk'].fillna(0))
        feature_cols.append('Exclusion_Risk')
    if 'Total_Activity' in df.columns:
        features.append(df['Total_Activity'].fillna(0))
        feature_cols.append('Total_Activity')
    elif 'Bio_Activity' in df.columns and 'Migration_Flow' in df.columns:
        df['Total_Activity'] = df['Bio_Activity'] + df['Migration_Flow']
        features.append(df['Total_Activity'].fillna(0))
        feature_cols.append('Total_Activity')
    
    if len(features) > 0:
        X = pd.concat(features, axis=1)
        
        # Normalize
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # K-Means with 4 clusters
        kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
        df['Cluster_ID'] = kmeans.fit_predict(X_scaled)
        print(f"   ✅ Calculated Cluster_ID (4 policy zones)")
    else:
        df['Cluster_ID'] = 0
        print("   ⚠️ Could not calculate Cluster_ID - using default value")

# ==========================================
# 8. FETCH GEODATA
# ==========================================
print("\n🌍 Fetching geospatial data...")
try:
    url = "https://raw.githubusercontent.com/sanand0/pincode/master/data/IN.csv"
    print(f"   📡 Fetching from {url}...")
    response = requests.get(url, timeout=30)
    
    if response.status_code == 200:
        geo_df = pd.read_csv(StringIO(response.text), dtype={'key': str})
        geo_df = geo_df.rename(columns={'key': 'pincode', 'latitude': 'lat', 'longitude': 'lon'})
        geo_df['pincode'] = geo_df['pincode'].astype(str).str.replace('IN/', '', regex=False).str.strip()
        print(f"   ✅ Loaded {len(geo_df)} pincode coordinates")
    else:
        print(f"   ❌ Failed to fetch geodata (Status: {response.status_code})")
        geo_df = pd.DataFrame()
except Exception as e:
    print(f"   ⚠️ Error fetching geodata: {e}")
    print("   💡 Continuing without geodata - you can add lat/lon manually later")
    geo_df = pd.DataFrame()

# ==========================================
# 9. MERGE GEODATA
# ==========================================
if not geo_df.empty:
    print("\n🔗 Merging geodata...")
    df_before = len(df)
    df = pd.merge(df, geo_df[['pincode', 'lat', 'lon']], on='pincode', how='left')
    df_after = len(df)
    
    matched = df['lat'].notna().sum()
    print(f"   ✅ Merged geodata: {matched}/{len(df)} pincodes matched")
    
    if matched < len(df) * 0.5:
        print(f"   ⚠️ Warning: Only {matched/len(df)*100:.1f}% of pincodes have coordinates")
else:
    print("\n⚠️ No geodata available - creating placeholder columns")
    df['lat'] = np.nan
    df['lon'] = np.nan

# ==========================================
# 10. ENSURE REQUIRED COLUMNS EXIST
# ==========================================
print("\n✅ Validating required columns...")
required_cols = ['pincode', 'state', 'district', 'lat', 'lon', 
                 'Phantom_Index', 'Slum_Risk_Score', 'Labor_Intensity', 
                 'Exclusion_Risk', 'Cluster_ID', 'Replacement_Rate', 
                 'Incoming_Students', 'Current_Capacity', 'Education_Status']

missing_cols = [col for col in required_cols if col not in df.columns]
if missing_cols:
    print(f"   ⚠️ Missing columns: {missing_cols}")
    for col in missing_cols:
        if col in ['lat', 'lon']:
            df[col] = np.nan
        else:
            df[col] = 0
    print("   ✅ Added missing columns with default values")
else:
    print("   ✅ All required columns present")

# ==========================================
# 11. CLEAN AND FINALIZE
# ==========================================
print("\n🧹 Cleaning data...")

# Remove rows without pincode
df = df[df['pincode'].notna() & (df['pincode'] != '')].copy()

# Fill NaN values
df['state'] = df['state'].fillna('Unknown')
df['district'] = df['district'].fillna('Unknown')
df['Phantom_Index'] = df['Phantom_Index'].fillna(0)
df['Slum_Risk_Score'] = df['Slum_Risk_Score'].fillna(0)
df['Labor_Intensity'] = df['Labor_Intensity'].fillna(0)
df['Exclusion_Risk'] = df['Exclusion_Risk'].fillna(0)
if 'Replacement_Rate' in df.columns:
    df['Replacement_Rate'] = df['Replacement_Rate'].fillna(0)
if 'Incoming_Students' in df.columns:
    df['Incoming_Students'] = df['Incoming_Students'].fillna(0)
if 'Current_Capacity' in df.columns:
    df['Current_Capacity'] = df['Current_Capacity'].fillna(0)
if 'Education_Status' in df.columns:
    df['Education_Status'] = df['Education_Status'].fillna('Unknown')
df['Cluster_ID'] = df['Cluster_ID'].fillna(0).astype(int)

# Select only required columns for final export
final_cols = [col for col in required_cols if col in df.columns]
df_final = df[final_cols].copy()

print(f"   ✅ Final dataset: {len(df_final)} rows, {len(df_final.columns)} columns")

# ==========================================
# 12. EXPORT
# ==========================================
output_file = "dashboard_master.csv"
print(f"\n💾 Exporting to {output_file}...")
df_final.to_csv(output_file, index=False)
print(f"   ✅ SUCCESS! Exported {len(df_final)} rows to {output_file}")

# Print summary
print("\n" + "=" * 60)
print("📊 DASHBOARD MASTER SUMMARY")
print("=" * 60)
print(f"Total Pincodes: {len(df_final)}")
print(f"States: {df_final['state'].nunique()}")
print(f"Districts: {df_final['district'].nunique()}")
print(f"Pincodes with coordinates: {df_final['lat'].notna().sum()}")
print(f"\nMetric Ranges:")
print(f"  Phantom_Index: {df_final['Phantom_Index'].min():.2f} - {df_final['Phantom_Index'].max():.2f}")
print(f"  Slum_Risk_Score: {df_final['Slum_Risk_Score'].min():.3f} - {df_final['Slum_Risk_Score'].max():.3f}")
print(f"  Labor_Intensity: {df_final['Labor_Intensity'].min():.2f} - {df_final['Labor_Intensity'].max():.2f}")
print(f"  Exclusion_Risk: {df_final['Exclusion_Risk'].min():.0f} - {df_final['Exclusion_Risk'].max():.0f}")
if 'Replacement_Rate' in df_final.columns:
    print(f"  Replacement_Rate: {df_final['Replacement_Rate'].min():.3f} - {df_final['Replacement_Rate'].max():.3f}")
    if 'Education_Status' in df_final.columns:
        status_counts = df_final['Education_Status'].value_counts()
        print(f"  Education Status Distribution:")
        for status, count in status_counts.items():
            print(f"    {status}: {count}")
print(f"  Cluster_ID: {df_final['Cluster_ID'].min()} - {df_final['Cluster_ID'].max()} (4 zones)")
print("=" * 60)
print("✅ Data consolidation complete! Ready for dashboard deployment.")

