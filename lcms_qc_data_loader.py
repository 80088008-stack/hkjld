#!/usr/bin/env python3
"""
LC-MS QC Data Loading and Standardization System
================================================
Processes 5 data sources into standardized format for multi-layer QC analysis.

Data Sources:
- Source 1: Panorama Proteomics QC (Layer 4: Temporal Validation)
- Source 2: HowDirty Contamination Dataset (Layer 3: Contamination Detection)
- Source 3: Ion Suppression Dataset (Layer 3: Mechanism Understanding)
- Source 4: LFQ Benchmark Dataset (Layer 2: Platform Baselines)
- Source 5: PXD049444 Multi-Site QC (Layer 1: Placeholder for now)

Author: Claude
Date: 2025-12-02
"""

import pandas as pd
import sqlite3
import os
import glob
from pathlib import Path
from datetime import datetime
import numpy as np
from typing import Dict, Tuple, Optional
import warnings
warnings.filterwarnings('ignore', category=UserWarning)


class DataLoader:
    """Handles loading of all 5 data sources from Google Drive."""

    def __init__(self, base_path: str = "/content/drive/MyDrive/LCMS_QC_Data"):
        self.base_path = Path(base_path)

    def _check_file_exists(self, file_path: Path, source_name: str) -> bool:
        """Check if file exists and print error if not."""
        if not file_path.exists():
            print(f"❌ ERROR: {source_name} file not found at {file_path}")
            return False
        return True

    def load_source1(self) -> Optional[pd.DataFrame]:
        """
        Load Source 1: Panorama Proteomics QC
        Expected: ~6,249 rows
        """
        print("Loading Source 1 (Panorama Proteomics QC)...")

        file_path = self.base_path / "Source1_Panorama" / "Figure3_PRM_PeakArea_RetTime_Chromatogram_Export.xlsx"

        if not self._check_file_exists(file_path, "Source 1"):
            return None

        try:
            df = pd.read_excel(file_path, engine='openpyxl')
            print(f"✓ Source 1 loaded: {len(df):,} rows")
            return df
        except Exception as e:
            print(f"❌ ERROR loading Source 1: {str(e)}")
            return None

    def load_source2(self) -> Optional[pd.DataFrame]:
        """
        Load Source 2: HowDirty Contamination Dataset
        Expected: ~46 rows (metadata only)
        """
        print("Loading Source 2 (HowDirty Contamination)...")

        file_path = self.base_path / "Source2_HowDirty" / "files_howdirty.csv"

        if not self._check_file_exists(file_path, "Source 2"):
            return None

        try:
            df = pd.read_csv(file_path)
            print(f"✓ Source 2 loaded: {len(df):,} rows")
            return df
        except Exception as e:
            print(f"❌ ERROR loading Source 2: {str(e)}")
            return None

    def load_source3(self) -> Optional[pd.DataFrame]:
        """
        Load Source 3: Ion Suppression Dataset
        Combines 5 Excel files, extracts "Suppression levels" sheet from each
        """
        print("Loading Source 3 (Ion Suppression)...")

        source3_dir = self.base_path / "Source3_IonSuppression"

        if not source3_dir.exists():
            print(f"❌ ERROR: Source 3 directory not found at {source3_dir}")
            return None

        try:
            # Find all Excel files in the directory
            excel_files = list(source3_dir.glob("*.xlsx")) + list(source3_dir.glob("*.xls"))

            if len(excel_files) == 0:
                print(f"❌ ERROR: No Excel files found in {source3_dir}")
                return None

            print(f"  Found {len(excel_files)} Excel files")

            dfs = []
            for file_path in excel_files:
                try:
                    # Read the "Suppression levels" sheet
                    df = pd.read_excel(file_path, sheet_name="Suppression levels", engine='openpyxl')
                    # Add source file column to track which file data came from
                    df['source_file'] = file_path.stem
                    dfs.append(df)
                    print(f"    ✓ Loaded {file_path.name}: {len(df)} rows")
                except Exception as e:
                    print(f"    ⚠ Warning: Could not load {file_path.name}: {str(e)}")
                    continue

            if not dfs:
                print("❌ ERROR: No data loaded from Source 3 files")
                return None

            combined_df = pd.concat(dfs, ignore_index=True)
            print(f"✓ Source 3 loaded: {len(combined_df):,} rows from {len(dfs)} files")
            return combined_df

        except Exception as e:
            print(f"❌ ERROR loading Source 3: {str(e)}")
            return None

    def load_source4(self) -> Optional[pd.DataFrame]:
        """
        Load Source 4: LFQ Benchmark Dataset
        Combines 6 instrument Excel files (2 sheets each)
        """
        print("Loading Source 4 (LFQ Benchmark - 6 instruments)...")

        source4_dir = self.base_path / "Source4_LFQ_Benchmark"

        if not source4_dir.exists():
            print(f"❌ ERROR: Source 4 directory not found at {source4_dir}")
            return None

        try:
            # Find all Excel files in the directory
            excel_files = list(source4_dir.glob("*.xlsx")) + list(source4_dir.glob("*.xls"))

            if len(excel_files) == 0:
                print(f"❌ ERROR: No Excel files found in {source4_dir}")
                return None

            print(f"  Found {len(excel_files)} instrument files")

            dfs = []
            for file_path in excel_files:
                try:
                    # Read the "QC PeakArea_RetTime_Chromatogram" sheet
                    df = pd.read_excel(file_path, sheet_name="QC PeakArea_RetTime_Chromatogram", engine='openpyxl')
                    # Extract instrument name from filename
                    instrument_name = file_path.stem
                    df['instrument_source'] = instrument_name
                    dfs.append(df)
                    print(f"    ✓ Loaded {instrument_name}: {len(df)} rows")
                except Exception as e:
                    print(f"    ⚠ Warning: Could not load {file_path.name}: {str(e)}")
                    continue

            if not dfs:
                print("❌ ERROR: No data loaded from Source 4 files")
                return None

            combined_df = pd.concat(dfs, ignore_index=True)
            print(f"✓ Source 4 loaded: {len(combined_df):,} rows from {len(dfs)} instruments")
            return combined_df

        except Exception as e:
            print(f"❌ ERROR loading Source 4: {str(e)}")
            return None

    def create_source5_placeholder(self) -> pd.DataFrame:
        """
        Create Source 5: PXD049444 Multi-Site QC Placeholder
        Structure only - no data (RAW files too large for Phase 1)
        """
        print("Creating Source 5 (PXD049444 Placeholder - structure only)...")

        # Create empty DataFrame with standardized structure
        placeholder_df = pd.DataFrame({
            'run_id': pd.Series(dtype='str'),
            'source_type': pd.Series(dtype='str'),
            'instrument_id': pd.Series(dtype='str'),
            'facility_id': pd.Series(dtype='str'),
            'peptide': pd.Series(dtype='str'),
            'protein': pd.Series(dtype='str'),
            'rt': pd.Series(dtype='float'),
            'area': pd.Series(dtype='float'),
            'fwhm': pd.Series(dtype='float'),
            'mz_precursor': pd.Series(dtype='float'),
            'mz_product': pd.Series(dtype='float'),
            'charge': pd.Series(dtype='int'),
            'condition': pd.Series(dtype='str'),
            'suppression_pct': pd.Series(dtype='float'),
            'acquisition_date': pd.Series(dtype='str')
        })

        print(f"✓ Source 5 placeholder created: 0 rows (metadata only - RAW file processing in Phase 2)")
        return placeholder_df


class DataStandardizer:
    """Converts all sources to standardized format."""

    STANDARD_COLUMNS = [
        'run_id', 'source_type', 'instrument_id', 'facility_id',
        'peptide', 'protein', 'rt', 'area', 'fwhm',
        'mz_precursor', 'mz_product', 'charge',
        'condition', 'suppression_pct', 'acquisition_date'
    ]

    def standardize_source1(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize Source 1: Panorama Proteomics QC
        Columns: Replicate Name, Protein, Peptide Modified Sequence, Area,
                 Average Measured Retention Time, Max Fwhm, Precursor, Product Mz, Product Charge
        """
        print("Standardizing Source 1...")

        standardized = pd.DataFrame()

        # Map columns to standard format
        standardized['run_id'] = df.get('Replicate Name', df.get('ReplicateName', ''))
        standardized['source_type'] = 'source1'
        standardized['instrument_id'] = 'panorama_prm'
        standardized['facility_id'] = 'unknown'
        standardized['peptide'] = df.get('Peptide Modified Sequence', df.get('PeptideModifiedSequence', ''))
        standardized['protein'] = df.get('Protein', '')
        standardized['rt'] = pd.to_numeric(df.get('Average Measured Retention Time', df.get('AverageMeasuredRetentionTime', np.nan)), errors='coerce')
        standardized['area'] = pd.to_numeric(df.get('Area', np.nan), errors='coerce')
        standardized['fwhm'] = pd.to_numeric(df.get('Max Fwhm', df.get('MaxFwhm', np.nan)), errors='coerce')
        standardized['mz_precursor'] = pd.to_numeric(df.get('Precursor', df.get('PrecursorMz', np.nan)), errors='coerce')
        standardized['mz_product'] = pd.to_numeric(df.get('Product Mz', df.get('ProductMz', np.nan)), errors='coerce')
        standardized['charge'] = pd.to_numeric(df.get('Product Charge', df.get('ProductCharge', np.nan)), errors='coerce').astype('Int64')
        standardized['condition'] = None
        standardized['suppression_pct'] = None
        standardized['acquisition_date'] = None

        print(f"✓ Source 1 standardized: {len(standardized):,} rows")
        return standardized

    def standardize_source2(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize Source 2: HowDirty Contamination Dataset
        Key columns: File Name, Condition (Clean/Contaminated - GROUND TRUTH)
        """
        print("Standardizing Source 2...")

        standardized = pd.DataFrame()

        # Map columns to standard format
        standardized['run_id'] = df.get('File Name', df.get('FileName', ''))
        standardized['source_type'] = 'source2'
        standardized['instrument_id'] = 'howdirty'
        standardized['facility_id'] = 'unknown'
        standardized['peptide'] = None
        standardized['protein'] = None
        standardized['rt'] = None
        standardized['area'] = None
        standardized['fwhm'] = None
        standardized['mz_precursor'] = None
        standardized['mz_product'] = None
        standardized['charge'] = None
        standardized['condition'] = df.get('Condition', '')  # CRITICAL: Ground truth labels
        standardized['suppression_pct'] = None
        standardized['acquisition_date'] = None

        print(f"✓ Source 2 standardized: {len(standardized):,} rows")
        print(f"  Condition distribution: {standardized['condition'].value_counts().to_dict()}")
        return standardized

    def standardize_source3(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize Source 3: Ion Suppression Dataset
        Key data: Compound names + suppression percentages
        """
        print("Standardizing Source 3...")

        standardized = pd.DataFrame()

        # Detect compound name column (might be 'Compound', 'Compound Name', etc.)
        compound_col = None
        for col in df.columns:
            if 'compound' in col.lower():
                compound_col = col
                break

        # Detect suppression percentage columns
        suppression_cols = [col for col in df.columns if any(x in col.lower() for x in ['suppress', '%', 'percent'])]

        if compound_col and suppression_cols:
            # Create one row per compound-suppression measurement
            rows = []
            for idx, row in df.iterrows():
                for supp_col in suppression_cols:
                    if pd.notna(row[supp_col]):
                        rows.append({
                            'run_id': f"{row.get('source_file', 'unknown')}_{idx}",
                            'source_type': 'source3',
                            'instrument_id': row.get('source_file', 'unknown'),
                            'facility_id': 'unknown',
                            'peptide': row[compound_col] if pd.notna(row[compound_col]) else None,
                            'protein': None,
                            'rt': None,
                            'area': None,
                            'fwhm': None,
                            'mz_precursor': None,
                            'mz_product': None,
                            'charge': None,
                            'condition': None,
                            'suppression_pct': pd.to_numeric(row[supp_col], errors='coerce'),
                            'acquisition_date': None
                        })

            standardized = pd.DataFrame(rows)
        else:
            # Fallback: basic structure
            standardized['run_id'] = range(len(df))
            standardized['source_type'] = 'source3'
            standardized['instrument_id'] = df.get('source_file', 'unknown')
            standardized['facility_id'] = 'unknown'
            standardized['peptide'] = None
            standardized['protein'] = None
            standardized['rt'] = None
            standardized['area'] = None
            standardized['fwhm'] = None
            standardized['mz_precursor'] = None
            standardized['mz_product'] = None
            standardized['charge'] = None
            standardized['condition'] = None
            standardized['suppression_pct'] = None
            standardized['acquisition_date'] = None

        print(f"✓ Source 3 standardized: {len(standardized):,} rows")
        return standardized

    def standardize_source4(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Standardize Source 4: LFQ Benchmark Dataset (6 instruments)
        Similar structure to Source 1
        """
        print("Standardizing Source 4...")

        standardized = pd.DataFrame()

        # Map columns to standard format
        standardized['run_id'] = df.get('Replicate Name', df.get('ReplicateName', df.get('FileName', '')))
        standardized['source_type'] = 'source4'
        standardized['instrument_id'] = df.get('instrument_source', 'unknown')
        standardized['facility_id'] = 'benchmark'
        standardized['peptide'] = df.get('Peptide Modified Sequence', df.get('PeptideModifiedSequence', df.get('Peptide', '')))
        standardized['protein'] = df.get('Protein', df.get('ProteinName', ''))
        standardized['rt'] = pd.to_numeric(df.get('Average Measured Retention Time', df.get('AverageMeasuredRetentionTime', df.get('RetentionTime', np.nan))), errors='coerce')
        standardized['area'] = pd.to_numeric(df.get('Area', df.get('PeakArea', np.nan)), errors='coerce')
        standardized['fwhm'] = pd.to_numeric(df.get('Max Fwhm', df.get('MaxFwhm', df.get('FWHM', np.nan))), errors='coerce')
        standardized['mz_precursor'] = pd.to_numeric(df.get('Precursor', df.get('PrecursorMz', np.nan)), errors='coerce')
        standardized['mz_product'] = pd.to_numeric(df.get('Product Mz', df.get('ProductMz', np.nan)), errors='coerce')
        standardized['charge'] = pd.to_numeric(df.get('Charge', df.get('PrecursorCharge', np.nan)), errors='coerce').astype('Int64')
        standardized['condition'] = None
        standardized['suppression_pct'] = None
        standardized['acquisition_date'] = None

        print(f"✓ Source 4 standardized: {len(standardized):,} rows")
        print(f"  Instruments: {standardized['instrument_id'].nunique()}")
        return standardized

    def add_source_metadata(self, df: pd.DataFrame, source_num: int) -> pd.DataFrame:
        """Add or update source_type column."""
        df['source_type'] = f'source{source_num}'
        return df


class MissingValueHandler:
    """Handles missing value detection and imputation (MSstats-inspired)."""

    def detect_missing_patterns(self, df: pd.DataFrame, column: str) -> str:
        """
        Detect if missing values are censored (MNAR) or random (MAR/MCAR)

        Censored: Missing because below detection limit (left-censored)
        Random: Missing at random
        """
        if column not in df.columns:
            return "unknown"

        missing_mask = df[column].isna()
        missing_pct = missing_mask.sum() / len(df) * 100

        if missing_pct < 1:
            return "negligible"
        elif missing_pct > 50:
            return "censored"  # Likely below detection limit
        else:
            return "random"

    def impute_censored(self, df: pd.DataFrame, column: str) -> pd.DataFrame:
        """
        Impute censored missing values (MNAR - below detection limit)
        Use minimum observed value / 2 (conservative approach)
        """
        if column not in df.columns:
            return df

        min_observed = df[column].min()
        if pd.notna(min_observed):
            imputation_value = min_observed / 2
            df[column] = df[column].fillna(imputation_value)
            print(f"    Imputed censored values in {column}: {imputation_value:.2e}")

        return df

    def impute_random(self, df: pd.DataFrame, column: str) -> pd.DataFrame:
        """
        Impute random missing values (MAR/MCAR)
        Use median (robust to outliers)
        """
        if column not in df.columns:
            return df

        median_value = df[column].median()
        if pd.notna(median_value):
            df[column] = df[column].fillna(median_value)
            print(f"    Imputed random values in {column}: {median_value:.2e}")

        return df


class DatabaseManager:
    """Manages SQLite database operations."""

    def create_database(self, db_path: str) -> None:
        """Create SQLite database with optimized schema."""
        print(f"\nCreating database at {db_path}...")

        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Create main table with indexes for performance
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS qc_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                source_type TEXT NOT NULL,
                instrument_id TEXT,
                facility_id TEXT,
                peptide TEXT,
                protein TEXT,
                rt REAL,
                area REAL,
                fwhm REAL,
                mz_precursor REAL,
                mz_product REAL,
                charge INTEGER,
                condition TEXT,
                suppression_pct REAL,
                acquisition_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create indexes for common query patterns
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_source_type ON qc_data(source_type)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_instrument_id ON qc_data(instrument_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_peptide ON qc_data(peptide)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_condition ON qc_data(condition)")

        conn.commit()
        conn.close()

        print("✓ Database created with optimized schema")

    def save_to_database(self, df: pd.DataFrame, table_name: str, db_path: str) -> None:
        """Save DataFrame to SQLite database."""
        print(f"Saving {len(df):,} rows to database...")

        conn = sqlite3.connect(db_path)
        df.to_sql(table_name, conn, if_exists='append', index=False)
        conn.close()

        print(f"✓ Data saved to table '{table_name}'")

    def get_summary_stats(self, db_path: str) -> Dict:
        """Get summary statistics from database."""
        conn = sqlite3.connect(db_path)

        stats = {}

        # Row counts per source
        query = "SELECT source_type, COUNT(*) as count FROM qc_data GROUP BY source_type"
        source_counts = pd.read_sql_query(query, conn)
        stats['source_counts'] = source_counts.set_index('source_type')['count'].to_dict()

        # Total rows
        stats['total_rows'] = pd.read_sql_query("SELECT COUNT(*) as count FROM qc_data", conn)['count'][0]

        # Missing value percentage
        total_cells = stats['total_rows'] * 15  # 15 columns
        missing_query = """
            SELECT
                SUM(CASE WHEN run_id IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN peptide IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN protein IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN rt IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN area IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN fwhm IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN mz_precursor IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN mz_product IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN charge IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN condition IS NULL THEN 1 ELSE 0 END) +
                SUM(CASE WHEN suppression_pct IS NULL THEN 1 ELSE 0 END)
                as missing_count
            FROM qc_data
        """
        missing_count = pd.read_sql_query(missing_query, conn)['missing_count'][0]
        stats['missing_pct'] = (missing_count / total_cells * 100) if total_cells > 0 else 0

        # Database size
        db_size_bytes = Path(db_path).stat().st_size
        stats['db_size_mb'] = db_size_bytes / (1024 * 1024)

        conn.close()

        return stats


def validate_data(df: pd.DataFrame, source_name: str) -> bool:
    """Validate loaded data for correctness."""
    print(f"Validating {source_name}...")

    # Check if dataframe is empty
    if len(df) == 0:
        print(f"  ⚠ WARNING: {source_name} is empty")
        return False

    # Check critical numeric columns
    numeric_checks = []
    if 'rt' in df.columns and df['rt'].notna().any():
        if df['rt'].dtype == 'object':
            print(f"  ❌ FAIL: RT column contains text (should be numeric)")
            numeric_checks.append(False)
        else:
            numeric_checks.append(True)

    if 'area' in df.columns and df['area'].notna().any():
        if df['area'].dtype == 'object':
            print(f"  ❌ FAIL: Area column contains text (should be numeric)")
            numeric_checks.append(False)
        else:
            numeric_checks.append(True)

    # Overall validation
    if all(numeric_checks):
        print(f"  ✓ {source_name} validation: PASS")
        return True
    else:
        print(f"  ⚠ {source_name} validation: PARTIAL (some issues detected)")
        return False


def print_summary(stats: Dict, processing_time: float) -> str:
    """Print formatted summary statistics and return as string."""

    summary = f"""
{'='*60}
DATA LOADING SUMMARY
{'='*60}

Source Breakdown:
"""

    source_names = {
        'source1': 'Panorama Proteomics QC',
        'source2': 'HowDirty Contamination',
        'source3': 'Ion Suppression',
        'source4': 'LFQ Benchmark',
        'source5': 'PXD049444 Placeholder'
    }

    for source_id in ['source1', 'source2', 'source3', 'source4', 'source5']:
        count = stats['source_counts'].get(source_id, 0)
        status = '✓' if count > 0 else '(empty)'
        name = source_names.get(source_id, source_id)
        summary += f"  {name:.<40} {count:>10,} rows {status}\n"

    summary += f"\n{'-'*60}\n"
    summary += f"TOTAL: {stats['total_rows']:>46,} rows\n"
    summary += f"{'-'*60}\n\n"
    summary += f"Data Quality:\n"
    summary += f"  Missing values: {stats['missing_pct']:.1f}%\n"
    summary += f"  Database size: {stats['db_size_mb']:.2f} MB\n"
    summary += f"  Processing time: {processing_time:.1f} seconds\n"
    summary += f"\n{'='*60}\n"

    return summary


def main():
    """Main execution function."""

    start_time = datetime.now()

    print("""
╔════════════════════════════════════════════════════════════╗
║   LC-MS QC Data Loading & Standardization System           ║
║   Phase 1: Multi-Source Data Integration                   ║
╚════════════════════════════════════════════════════════════╝
    """)

    # Configuration
    base_path = "/content/drive/MyDrive/LCMS_QC_Data"
    db_path = os.path.join(base_path, "qc_system.db")
    log_path = os.path.join(base_path, "processing_log.txt")

    # Initialize components
    loader = DataLoader(base_path)
    standardizer = DataStandardizer()
    missing_handler = MissingValueHandler()
    db_manager = DatabaseManager()

    # Step 1: Load all sources
    print("\n" + "="*60)
    print("STEP 1: LOADING DATA SOURCES")
    print("="*60 + "\n")

    source1_raw = loader.load_source1()
    source2_raw = loader.load_source2()
    source3_raw = loader.load_source3()
    source4_raw = loader.load_source4()
    source5_placeholder = loader.create_source5_placeholder()

    # Step 2: Standardize all sources
    print("\n" + "="*60)
    print("STEP 2: STANDARDIZING DATA FORMAT")
    print("="*60 + "\n")

    standardized_dfs = []

    if source1_raw is not None:
        source1_std = standardizer.standardize_source1(source1_raw)
        if validate_data(source1_std, "Source 1"):
            standardized_dfs.append(source1_std)

    if source2_raw is not None:
        source2_std = standardizer.standardize_source2(source2_raw)
        if validate_data(source2_std, "Source 2"):
            standardized_dfs.append(source2_std)

    if source3_raw is not None:
        source3_std = standardizer.standardize_source3(source3_raw)
        if validate_data(source3_std, "Source 3"):
            standardized_dfs.append(source3_std)

    if source4_raw is not None:
        source4_std = standardizer.standardize_source4(source4_raw)
        if validate_data(source4_std, "Source 4"):
            standardized_dfs.append(source4_std)

    # Source 5 is already in standard format (placeholder)
    standardized_dfs.append(source5_placeholder)

    # Step 3: Combine all sources
    print("\n" + "="*60)
    print("STEP 3: COMBINING DATA SOURCES")
    print("="*60 + "\n")

    if not standardized_dfs:
        print("❌ ERROR: No data loaded successfully")
        return

    combined_df = pd.concat(standardized_dfs, ignore_index=True)
    print(f"✓ Combined dataset: {len(combined_df):,} rows x {len(combined_df.columns)} columns")

    # Step 4: Handle missing values
    print("\n" + "="*60)
    print("STEP 4: HANDLING MISSING VALUES")
    print("="*60 + "\n")

    numeric_columns = ['rt', 'area', 'fwhm', 'mz_precursor', 'mz_product', 'suppression_pct']

    for col in numeric_columns:
        if col in combined_df.columns:
            missing_pattern = missing_handler.detect_missing_patterns(combined_df, col)
            print(f"  {col}: {missing_pattern} pattern")

            if missing_pattern == "censored":
                combined_df = missing_handler.impute_censored(combined_df, col)
            elif missing_pattern == "random":
                combined_df = missing_handler.impute_random(combined_df, col)

    # Step 5: Save to database
    print("\n" + "="*60)
    print("STEP 5: SAVING TO DATABASE")
    print("="*60 + "\n")

    db_manager.create_database(db_path)
    db_manager.save_to_database(combined_df, 'qc_data', db_path)

    print(f"✓ Database saved to: {db_path}")

    # Step 6: Generate summary statistics
    print("\n" + "="*60)
    print("STEP 6: GENERATING SUMMARY STATISTICS")
    print("="*60 + "\n")

    stats = db_manager.get_summary_stats(db_path)

    processing_time = (datetime.now() - start_time).total_seconds()
    summary_text = print_summary(stats, processing_time)

    print(summary_text)

    # Save processing log
    with open(log_path, 'w') as f:
        f.write(f"LC-MS QC Data Processing Log\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(summary_text)
        f.write(f"\nDatabase location: {db_path}\n")
        f.write(f"All outputs saved to: {base_path}\n")

    print(f"✓ Processing log saved to: {log_path}")

    print(f"\n{'='*60}")
    print("✓ PHASE 1 COMPLETE - Data loading successful!")
    print(f"{'='*60}\n")

    print("Next steps:")
    print("  1. Verify qc_system.db exists in your Google Drive")
    print("  2. Proceed to Phase 2: RAW file processing")
    print("  3. Begin QC metric calculation and validation")


if __name__ == "__main__":
    main()
