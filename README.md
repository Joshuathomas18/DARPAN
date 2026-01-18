# Project Drishti: National Population Observability Portal

A government-grade command center dashboard for population intelligence and deployment planning.

## Overview

Project Drishti transforms Aadhaar data analysis into an interactive dashboard for:
- **Ghost Map**: Detecting invisible workforce zones
- **Slum Predictor**: Identifying future urban crisis zones
- **Worn Hand Index**: Mapping manual labor concentration
- **Last Mile**: Finding historically excluded populations
- **AI Policy Zones**: Strategic clustering for policy intervention

## Features

- 🗺️ Interactive geospatial maps with 5 intelligence layers
- 📊 Real-time KPI metrics and risk scoring
- 🔍 State/District filtering with drill-down capability
- 📄 Automated PDF deployment orders (government format)
- 🎨 Government portal aesthetic (clean, professional)

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Data Files

You need one of the following:

**Option A: Processed Files (Recommended)**
- `omni_analysis_results.csv` - Contains aggregated analysis results
- `dashboard_ready_master.csv` - May contain additional processed data

**Option B: Raw Data Files**
- `api_data_aadhar_biometric.csv`
- `api_data_aadhar_demographic.csv`
- `api_data_aadhar_enrolment.csv`

Place these files in the same directory as the scripts.

### 3. Generate Dashboard Master File

Run the data consolidation script:

```bash
python create_dashboard_master.py
```

This will:
- Load your data files (raw or processed)
- Calculate all required metrics (Phantom_Index, Slum_Risk_Score, etc.)
- Fetch geodata from GitHub (pincode → lat/lon mapping)
- Export `dashboard_master.csv`

### 4. Launch Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser at `http://localhost:8501`

## Usage

### Navigation

1. **Select Intelligence Layer**: Choose from 5 map types in the sidebar
2. **Filter by Geography**: Select state and/or district
3. **View Map**: Interactive Plotly map with zoom/pan capabilities
4. **Review Top 10**: See the riskiest pincodes in current view
5. **Generate PDF**: Create deployment orders for specific pincodes

### PDF Deployment Orders

When you click "Generate PDF Report" for a pincode, you'll get:
- Unique Order Number (UIDAI-2026-XXXX)
- Addressed to District Magistrate
- Subject line with pincode
- Dynamic reason section based on map type
- Specific metrics and risk factors
- Action items and timeline

## File Structure

```
DARPAN/
├── create_dashboard_master.py  # Data consolidation script
├── app.py                       # Streamlit dashboard
├── dashboard_master.csv         # Consolidated data (generated)
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Data Requirements

The `dashboard_master.csv` file must contain these columns:

- `pincode` - Primary key (string)
- `state` - State name
- `district` - District name
- `lat` - Latitude (for mapping)
- `lon` - Longitude (for mapping)
- `Phantom_Index` - Ghost zone metric
- `Slum_Risk_Score` - Slum prediction score (0-1)
- `Labor_Intensity` - Labor concentration ratio
- `Exclusion_Risk` - Late enrollment count
- `Cluster_ID` - AI policy zone (0-3)

## Troubleshooting

### "dashboard_master.csv not found"
- Run `create_dashboard_master.py` first
- Ensure data files are in the same directory

### "No geospatial data available"
- The script fetches geodata from GitHub automatically
- If offline, you can manually add lat/lon columns to your CSV

### Map not displaying
- Check that pincodes have valid lat/lon coordinates
- Ensure at least some rows have non-zero coordinates

## Technical Details

- **Framework**: Streamlit
- **Mapping**: Plotly Mapbox (carto-positron style)
- **PDF Generation**: FPDF2
- **Data Processing**: Pandas
- **Clustering**: scikit-learn K-Means

## License

Government of India - UIDAI

## Support

For issues or questions, refer to the notebook analysis or contact the development team.

