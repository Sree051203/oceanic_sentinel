"""
Data Setup Verification Script
Run this to check if data files are correctly placed
"""

import os
from pathlib import Path

def check_data_setup():
    """Verify data files are in correct location"""
    
    print("=" * 60)
    print("OCEANIC SENTINEL - DATA SETUP VERIFICATION")
    print("=" * 60)
    print()
    
    # Expected files
    expected_files = [
        'sealevel_podaac.csv',
        'GLB_Ts_dSST.csv',
        'co2_mm_mlo.csv',
        'slr-impacts_nov2010.xls',
        'WhatsApp_Image_2025-06-07_at_1_29_02_PM-removebg-preview.png'
    ]
    
    # Check if data directory exists
    data_dir = Path('./data')
    
    if not data_dir.exists():
        print("❌ ERROR: 'data' folder not found!")
        print()
        print("SOLUTION:")
        print("1. Create a 'data' folder in the oceanic_sentinel directory")
        print("2. Copy your 5 data files into it")
        print()
        print("Run this in PowerShell:")
        print("   mkdir data")
        print()
        return False
    
    print(f"✓ Found 'data' folder at: {data_dir.absolute()}")
    print()
    
    # Check each file
    missing_files = []
    found_files = []
    
    for filename in expected_files:
        filepath = data_dir / filename
        if filepath.exists():
            size = filepath.stat().st_size
            found_files.append((filename, size))
            print(f"✓ {filename} ({size:,} bytes)")
        else:
            missing_files.append(filename)
            print(f"❌ {filename} - NOT FOUND")
    
    print()
    print("-" * 60)
    print(f"Found: {len(found_files)}/{len(expected_files)} files")
    print("-" * 60)
    print()
    
    if missing_files:
        print("⚠️  MISSING FILES:")
        for filename in missing_files:
            print(f"   • {filename}")
        print()
        print("WHERE TO GET THE FILES:")
        print("These files were in the uploaded data when the project was created.")
        print()
        print("If you don't have them, you can download sample climate data from:")
        print("• Sea level: https://podaac.jpl.nasa.gov/")
        print("• Temperature: https://data.giss.nasa.gov/gistemp/")
        print("• CO2: https://gml.noaa.gov/ccgg/trends/")
        print()
        return False
    
    print("✅ ALL DATA FILES FOUND!")
    print()
    print("You're ready to run: python main.py")
    print()
    return True

if __name__ == "__main__":
    success = check_data_setup()
    
    if not success:
        print()
        print("CURRENT DIRECTORY STRUCTURE:")
        print()
        for root, dirs, files in os.walk('.'):
            level = root.replace('.', '', 1).count(os.sep)
            indent = ' ' * 2 * level
            print(f'{indent}{os.path.basename(root)}/')
            subindent = ' ' * 2 * (level + 1)
            for file in files[:10]:  # Show first 10 files
                print(f'{subindent}{file}')
            if len(files) > 10:
                print(f'{subindent}... and {len(files) - 10} more files')
            if level > 1:  # Only show 2 levels deep
                break
