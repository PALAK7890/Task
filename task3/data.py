import hashlib
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import pandas as pd

URL = "https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip"
ARCHIVE_SHA256 = "f601f14294bcf190f9d720676b7f0aea46a26cde9ab8ebc7b4f8174d9d26b252"
CSV = Path(__file__).with_name("ai4i2020.csv")

# The five failure flags reveal the outcome, so we select the inputs explicitly.
COLUMNS = {
    "Type": "grade",
    "Air temperature [K]": "air",
    "Process temperature [K]": "process",
    "Rotational speed [rpm]": "rpm",
    "Torque [Nm]": "torque",
    "Tool wear [min]": "wear",
}


def download():
    with urlopen(URL, timeout=45) as response:
        archive = response.read()
    if hashlib.sha256(archive).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("Unexpected UCI archive checksum")
    with ZipFile(BytesIO(archive)) as bundle:
        CSV.write_bytes(bundle.read(CSV.name))


def prepare_data(data):
    readings = data[list(COLUMNS)].rename(columns=COLUMNS)
    failures = data["Machine failure"]
    if readings.isna().any().any():
        raise ValueError("Missing sensor reading or product grade")
    if set(failures) != {0, 1}:
        raise ValueError(
            "Machine failure must contain both 0 and 1 and no other values"
        )
    return readings, failures


def load():
    if not CSV.exists():
        download()
    return prepare_data(pd.read_csv(CSV))
