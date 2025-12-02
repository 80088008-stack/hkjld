# LC-MS QC Data Loader

## Overview

This system loads and standardizes 5 data sources for multi-layer LC-MS quality control analysis:

- **Source 1**: Panorama Proteomics QC (Layer 4: Temporal Validation)
- **Source 2**: HowDirty Contamination Dataset (Layer 3: Contamination Detection)
- **Source 3**: Ion Suppression Dataset (Layer 3: Mechanism Understanding)
- **Source 4**: LFQ Benchmark Dataset (Layer 2: Platform Baselines)
- **Source 5**: PXD049444 Multi-Site QC (Layer 1: Placeholder for Phase 1)

## Quick Start (Google Colab)

### Step 1: Mount Google Drive

```python
from google.colab import drive
drive.mount('/content/drive')
```

### Step 2: Install Dependencies

```python
!pip install pandas openpyxl
```

### Step 3: Run the Data Loader

```python
# Copy the script to Colab
!cp /content/drive/MyDrive/LCMS_QC_Data/lcms_qc_data_loader.py .

# Run it
!python lcms_qc_data_loader.py
```

Or run directly in a cell:

```python
exec(open('lcms_qc_data_loader.py').read())
```

## Expected Directory Structure

```
/content/drive/MyDrive/LCMS_QC_Data/
├── Source1_Panorama/
│   └── Figure3_PRM_PeakArea_RetTime_Chromatogram_Export.xlsx
├── Source2_HowDirty/
│   └── files_howdirty.csv
├── Source3_IonSuppression/
│   ├── HILIC_cleaned.xlsx
│   ├── HILIC_uncleaned.xlsx
│   ├── ICMS.xlsx
│   ├── RPLC_cleaned.xlsx
│   └── RPLC_uncleaned.xlsx
├── Source4_LFQ_Benchmark/
│   ├── Orbitrap_QEHFX.xlsx
│   ├── Synapt_XS.xlsx
│   ├── SynaptG2Si.xlsx
│   ├── timsTOFPro.xlsx
│   ├── TripleTOF6600+.xlsx
│   └── TripleTOF5600.xlsx
└── (outputs will be saved here)
```

## Output Files

After successful execution:

1. **qc_system.db** - SQLite database with all standardized data
2. **processing_log.txt** - Summary statistics and processing details

## Standardized Data Format

All sources are converted to these columns:

| Column | Type | Description |
|--------|------|-------------|
| run_id | TEXT | Unique run identifier |
| source_type | TEXT | Source identifier (source1-5) |
| instrument_id | TEXT | Instrument identifier |
| facility_id | TEXT | Facility/site identifier |
| peptide | TEXT | Peptide sequence |
| protein | TEXT | Protein name |
| rt | REAL | Retention time (minutes) |
| area | REAL | Peak area (intensity) |
| fwhm | REAL | Full width at half maximum |
| mz_precursor | REAL | Precursor m/z |
| mz_product | REAL | Product m/z |
| charge | INTEGER | Charge state |
| condition | TEXT | Clean/Contaminated (Source 2 only) |
| suppression_pct | REAL | Ion suppression % (Source 3 only) |
| acquisition_date | TEXT | Acquisition date if available |

## Features

### 1. Robust Error Handling
- Checks for missing files
- Continues processing if one source fails
- Clear error messages

### 2. Progress Tracking
- Real-time loading status
- Row count validation
- Processing time tracking

### 3. Data Validation
- Type checking (numeric columns)
- Row count verification
- Data quality assessment

### 4. Missing Value Handling
- Pattern detection (censored vs random)
- Smart imputation strategies
- MSstats-inspired methodology

### 5. Database Optimization
- Indexed for query performance
- Standardized schema
- Easy SQL querying

## Usage Examples

### Query the Database (Python)

```python
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('/content/drive/MyDrive/LCMS_QC_Data/qc_system.db')

# Get all Panorama QC data
df = pd.read_sql_query("SELECT * FROM qc_data WHERE source_type = 'source1'", conn)

# Get contaminated samples (Source 2)
contaminated = pd.read_sql_query(
    "SELECT * FROM qc_data WHERE condition = 'Contaminated'",
    conn
)

# Get ion suppression measurements
suppression = pd.read_sql_query(
    "SELECT peptide, suppression_pct FROM qc_data WHERE suppression_pct IS NOT NULL",
    conn
)

conn.close()
```

### Query the Database (SQL)

```sql
-- Total rows per source
SELECT source_type, COUNT(*) as count
FROM qc_data
GROUP BY source_type;

-- Average retention time by instrument
SELECT instrument_id, AVG(rt) as avg_rt
FROM qc_data
WHERE rt IS NOT NULL
GROUP BY instrument_id;

-- Contamination summary
SELECT condition, COUNT(*) as count
FROM qc_data
WHERE source_type = 'source2'
GROUP BY condition;
```

## Troubleshooting

### Error: "Source X file not found"
- Check that files are in the correct directories
- Verify file names match exactly
- Ensure Google Drive is mounted

### Error: "No module named 'openpyxl'"
```python
!pip install openpyxl
```

### Error: "No data loaded successfully"
- Check Google Drive connection
- Verify file permissions
- Check file formats (Excel vs CSV)

### Database is Empty
- Check for error messages during loading
- Verify source files contain data
- Check column name mappings

## Expected Output

```
╔════════════════════════════════════════════════════════════╗
║   LC-MS QC Data Loading & Standardization System           ║
║   Phase 1: Multi-Source Data Integration                   ║
╚════════════════════════════════════════════════════════════╝

============================================================
STEP 1: LOADING DATA SOURCES
============================================================

Loading Source 1 (Panorama Proteomics QC)...
✓ Source 1 loaded: 6,249 rows

Loading Source 2 (HowDirty Contamination)...
✓ Source 2 loaded: 46 rows

[... more output ...]

============================================================
DATA LOADING SUMMARY
============================================================

Source Breakdown:
  Panorama Proteomics QC........................      6,249 rows ✓
  HowDirty Contamination........................         46 rows ✓
  Ion Suppression...............................        XXX rows ✓
  LFQ Benchmark.................................        XXX rows ✓
  PXD049444 Placeholder.........................          0 rows (empty)

------------------------------------------------------------
TOTAL:                                               X,XXX rows
------------------------------------------------------------

Data Quality:
  Missing values: XX.X%
  Database size: XX.XX MB
  Processing time: X.X seconds

============================================================
```

## Next Steps

After successful Phase 1 completion:

1. **Verify Database**
   - Check that `qc_system.db` exists in Google Drive
   - Verify row counts match expected values

2. **Phase 2: RAW File Processing**
   - Process HowDirty RAW files (29.63 GB)
   - Extract MS1/MS2 features
   - Calculate contamination metrics

3. **Phase 3: QC Metric Calculation**
   - Implement 10-layer QC framework
   - Calculate drift metrics
   - Generate quality scores

4. **Phase 4: Visualization**
   - Create QC dashboards
   - Generate contamination reports
   - Build monitoring tools

## Architecture

```
lcms_qc_data_loader.py
│
├── DataLoader
│   ├── load_source1() → DataFrame
│   ├── load_source2() → DataFrame
│   ├── load_source3() → DataFrame
│   ├── load_source4() → DataFrame
│   └── create_source5_placeholder() → DataFrame
│
├── DataStandardizer
│   ├── standardize_source1(df) → standardized DataFrame
│   ├── standardize_source2(df) → standardized DataFrame
│   ├── standardize_source3(df) → standardized DataFrame
│   └── standardize_source4(df) → standardized DataFrame
│
├── MissingValueHandler
│   ├── detect_missing_patterns(df, col) → "censored"/"random"
│   ├── impute_censored(df, col) → DataFrame
│   └── impute_random(df, col) → DataFrame
│
└── DatabaseManager
    ├── create_database(path) → SQLite DB
    ├── save_to_database(df, table, path) → None
    └── get_summary_stats(path) → Dict
```

## Contact

For issues or questions, refer to the main project documentation or CLAUDE.md.

---

**Last Updated**: 2025-12-02
**Version**: 1.0.0 (Phase 1)
