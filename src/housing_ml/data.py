from pathlib import Path
import pandas as pd
import tarfile
import urllib.request

PROJECT_ROOT=Path(__file__).resolve().parents[2]
DATA_DIR=PROJECT_ROOT/"data"/"raw"

def load_housing_data():
    
    tarball_path=DATA_DIR/"housing.tgz"
    
    if not tarball_path.is_file():
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        url= "https://github.com/ageron/data/raw/main/housing.tgz"
        urllib.request.urlretrieve(url, tarball_path)
        
    with tarfile.open(tarball_path) as housing_tarball:
        housing_tarball.extractall(path=DATA_DIR,filter="data")
    return pd.read_csv(DATA_DIR/"housing"/"housing.csv")       