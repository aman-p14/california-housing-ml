from pathlib import Path
import tarfile
import urllib.request

import pandas as pd


DATA_URL = "https://github.com/ageron/data/raw/main/housing.tgz"

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

TARBALL_PATH = RAW_DATA_DIR / "housing.tgz"

CSV_PATH = RAW_DATA_DIR / "housing" / "housing.csv"


def download_housing_data():

    RAW_DATA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    if not TARBALL_PATH.exists():

        print("Downloading housing dataset...")

        urllib.request.urlretrieve(
            DATA_URL,
            TARBALL_PATH
        )


def extract_housing_data():

    if not CSV_PATH.exists():

        print("Extracting housing dataset...")

        with tarfile.open(TARBALL_PATH) as housing_tarball:

            housing_tarball.extractall(
                path=RAW_DATA_DIR,
                filter="data"
            )


def load_housing_data():

    download_housing_data()

    extract_housing_data()

    housing = pd.read_csv(CSV_PATH)

    return housing