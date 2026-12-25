import hashlib
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import pandas as pd

URL = "https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip"
SHA = "f601f14294bcf190f9d720676b7f0aea46a26cde9ab8ebc7b4f8174d9d26b252"
CSV = Path(__file__).with_name("ai4i2020.csv")


def download():
    with urlopen(URL, timeout=45) as response:
        archive = response.read()
    if hashlib.sha256(archive).hexdigest() != SHA:
        raise ValueError("Unexpected UCI archive checksum")
    with ZipFile(BytesIO(archive)) as bundle:
        CSV.write_bytes(bundle.read(CSV.name))


# Only these readings are available at prediction time. Failure flags leak the label.
COLUMNS = {
    "Type": "grade",
    "Air temperature [K]": "air",
    "Process temperature [K]": "process",
    "Rotational speed [rpm]": "rpm",
    "Torque [Nm]": "torque",
    "Tool wear [min]": "wear",
}


def load():
    if not CSV.exists():
        download()
    data = pd.read_csv(CSV)
    target = data["Machine failure"]
    sensors = data[list(COLUMNS)].rename(columns=COLUMNS)
    if sensors.isna().any().any() or set(target) != {0, 1}:
        raise ValueError("Expected complete measurements and binary failure labels")
    return sensors, target
