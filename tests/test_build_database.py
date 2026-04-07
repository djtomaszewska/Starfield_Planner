import pandas as pd
import pytest
from src.utils.build_database import build_database
from pathlib import Path

def test_process_files_creates_combined_csv(mock_data_structure):
    """
    Test checks, if the script correctly joins files and gives the correct system names.
    """
    # 1. Arrange

    raw_dir = mock_data_structure["raw"]
    
    pd.DataFrame({
        "name": ["Earth", "Mars"],
        "type": ["Planet", "Planet"],
        "parent_body": ["None", "None"],
        "resources": ["H2O;Fe", "Fe"],
        "gravity": [1.0, 0.38]
    }).to_csv(raw_dir / "sol.csv", index=False)
    
    # Act
    from src.utils.build_database import process_files
    process_files(
        raw_dir=raw_dir,
        output_path=mock_data_structure["output"],
        elements_path=mock_data_structure["elements"]
    )

    # 3. Assert
    df = pd.read_csv(mock_data_structure["output"])
    assert len(df) == 2
    assert "system" in df.columns
    assert df.iloc[0]["system"] == "Sol"
    assert df.iloc[0]["name"] == "Earth"