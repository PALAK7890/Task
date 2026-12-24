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
