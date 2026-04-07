import pandas as pd
import pytest
from src.utils.build_database import process_files

def test_process_files_logs_unknown_resource(mock_data_structure, capsys):
    """
    Test checks if the script alerts the user when an unknown resource symbol
    is found in the raw system files.
    """
    raw_dir = mock_data_structure["raw"]
    
    # 1. Arrange
    pd.DataFrame({
        "name": ["Mars"],
        "type": ["Planet"],
        "parent_body": ["None"],
        "resources": ["Feee;H2O"], # TYPO for test purposes
        "gravity": [0.38]
    }).to_csv(raw_dir / "mars_system.csv", index=False)

    # 2. ACT
    process_files(
        raw_dir=raw_dir,
        output_path=mock_data_structure["output"],
        elements_path=mock_data_structure["elements"]
    )

    # 3. Assert
    captured = capsys.readouterr()
    assert "WARNING: Unknown resource 'Feee' on Mars" in captured.out