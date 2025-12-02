#!/usr/bin/env python3
"""
Quick verification script to check if the LC-MS QC data loader setup is correct.
Run this in Google Colab to verify your environment before running the main script.
"""

import sys
import os
from pathlib import Path


def check_dependencies():
    """Check if required Python packages are installed."""
    print("Checking Python dependencies...")

    required = ['pandas', 'openpyxl', 'sqlite3', 'numpy']
    missing = []

    for package in required:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ❌ {package} (missing)")
            missing.append(package)

    if missing:
        print(f"\n⚠ Missing packages: {', '.join(missing)}")
        print(f"Run: pip install {' '.join(missing)}")
        return False
    else:
        print("✓ All dependencies installed")
        return True


def check_google_drive():
    """Check if Google Drive is mounted (Colab only)."""
    print("\nChecking Google Drive mount...")

    drive_path = Path("/content/drive/MyDrive")

    if drive_path.exists():
        print(f"  ✓ Google Drive mounted at {drive_path}")
        return True
    else:
        print(f"  ❌ Google Drive not mounted")
        print("  Run in Colab:")
        print("    from google.colab import drive")
        print("    drive.mount('/content/drive')")
        return False


def check_data_directories():
    """Check if expected data directories exist."""
    print("\nChecking data directories...")

    base_path = Path("/content/drive/MyDrive/LCMS_QC_Data")

    if not base_path.exists():
        print(f"  ❌ Base directory not found: {base_path}")
        print("  Create it manually or adjust the path in lcms_qc_data_loader.py")
        return False

    print(f"  ✓ Base directory exists: {base_path}")

    expected_dirs = {
        'Source1_Panorama': 'Figure3_PRM_PeakArea_RetTime_Chromatogram_Export.xlsx',
        'Source2_HowDirty': 'files_howdirty.csv',
        'Source3_IonSuppression': '*.xlsx (5 files)',
        'Source4_LFQ_Benchmark': '*.xlsx (6 files)',
    }

    all_found = True
    for dir_name, expected_files in expected_dirs.items():
        dir_path = base_path / dir_name
        if dir_path.exists():
            print(f"  ✓ {dir_name}/ (expected: {expected_files})")
        else:
            print(f"  ❌ {dir_name}/ not found (expected: {expected_files})")
            all_found = False

    return all_found


def check_file_permissions():
    """Check if we can write to the output directory."""
    print("\nChecking write permissions...")

    base_path = Path("/content/drive/MyDrive/LCMS_QC_Data")

    if not base_path.exists():
        print(f"  ⚠ Base directory doesn't exist, skipping permission check")
        return False

    test_file = base_path / ".write_test.tmp"

    try:
        test_file.write_text("test")
        test_file.unlink()
        print(f"  ✓ Write permissions OK")
        return True
    except Exception as e:
        print(f"  ❌ Cannot write to {base_path}")
        print(f"     Error: {str(e)}")
        return False


def main():
    """Run all verification checks."""
    print("="*60)
    print("LC-MS QC Data Loader - Setup Verification")
    print("="*60)

    results = {
        'dependencies': check_dependencies(),
        'google_drive': check_google_drive(),
        'data_directories': check_data_directories(),
        'write_permissions': check_file_permissions()
    }

    print("\n" + "="*60)
    print("VERIFICATION SUMMARY")
    print("="*60)

    for check, passed in results.items():
        status = "✓ PASS" if passed else "❌ FAIL"
        print(f"  {check:.<40} {status}")

    print("="*60)

    if all(results.values()):
        print("\n✓ All checks passed! Ready to run lcms_qc_data_loader.py")
        return 0
    else:
        print("\n⚠ Some checks failed. Fix the issues above before proceeding.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
