import pytest
import pandas as pd
from pathlib import Path

@pytest.fixture
def mock_data_structure(tmp_path):
    """
    Creates temporary directory and file structure for testing purposes.
    Returns dictionary with paths: 'raw', 'output', 'elements'.
    """

    data_dir = tmp_path/"data"
    raw_dir = data_dir/"raw"
    raw_dir.mkdir(parents=True)
    
    elements_path = data_dir/"elements.csv"
    output_path = data_dir/"planets.csv"

    pd.DataFrame({
        "symbol": ["Fe", "Al", "He-3", "H2O"],
        "name_pl": ["Żelazo", "Aluminium", "Hel-3", "Woda"]
    }).to_csv(elements_path, index=False)

    return {
        "raw": raw_dir,
        "output": output_path,
        "elements": elements_path
    }