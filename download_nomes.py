"""Download Brazilian first names dataset and save to a text file."""

from io import BytesIO
from pathlib import Path
import gzip

import pandas as pd
import requests

URL = "https://data.brasil.io/dataset/genero-nomes/nomes.csv.gz"
OUTFILE = Path("nomes Brasil.txt")


def download(url: str = URL) -> bytes:
    """Return raw bytes from ``url`` raising on HTTP errors."""
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.content


def decompress(data: bytes) -> bytes:
    """Decompress gzip-compressed ``data``."""
    return gzip.decompress(data)


def extract_names(csv_bytes: bytes) -> list[str]:
    """Read ``first_name`` column from CSV bytes and deduplicate."""
    df = pd.read_csv(BytesIO(csv_bytes))
    names = df["first_name"].dropna().unique().tolist()
    return [str(n) for n in names]


def save(names: list[str], path: Path = OUTFILE) -> None:
    """Write names one per line to ``path``."""
    path.write_text("\n".join(names), encoding="utf-8")


def main() -> None:
    csv_data = decompress(download())
    names = extract_names(csv_data)
    save(names)
    print(f"Saved {len(names)} names to {OUTFILE}")


if __name__ == "__main__":
    main()
