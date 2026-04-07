from pandas.api import indexers
import pandas as pd
from pathlib import Path


def process_files(raw_dir: Path, output_path: Path, elements_path: Path):

    if not elements_path.exists():
        print(f"ERROR: {elements_path} not found. Please create elements file first.")
        return
    
    elements_df = pd.read_csv(elements_path)
    valid_symbols = set(elements_df['symbol'].unique())

    all_systems = []

    for file_path in raw_dir.glob("*.csv"):
        system_name = file_path.stem.replace('_', ' ').title()
        
        df = pd.read_csv(file_path)

        df.insert(1, 'system', system_name) # Inserts system name in a second position

        for idx, row in df.iterrows():
            if pd.isna(row['resources']):
                continue
                
            resources = row['resources'].split(';')
            for res in resources:
                if res not in valid_symbols:
                    print(f"WARNING: Unknown resource '{res}' on {row['name']} ({system_name})")
        
        all_systems.append(df)
    if not all_systems:
        print("No files in: data/raw/ found!")
        return
    
    final_df = pd.concat(all_systems, ignore_index=True)
    final_df.to_csv(output_path, index=False)

    print(f"SUCCESS! Database created: {output_path}. Number of records: ({len(final_df)})")

def run_build():
    """
    Funkcja pomocnicza do ręcznego odpalania z domyślnymi ścieżkami.
    """
    process_files(
        raw_dir=Path("data/raw"),
        output_path=Path("data/planets.csv"),
        elements_path=Path("data/elements.csv")
    )


if __name__ == "__main__":
    run_build()