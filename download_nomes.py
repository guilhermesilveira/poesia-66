"""Fetch all Brazilian names from brasil.io and save them to a file."""

from pathlib import Path

import pandas as pd
import requests

URL = "https://brasil.io/api/dataset/genero-nomes/nomes/"
OUTFILE = Path("nomes Brasil.txt")


def paginated_results(url: str) -> list[dict]:
    """Yield all results from a paginated endpoint."""
    session = requests.Session()
    data: list[dict] = []
    while url:
        resp = session.get(url)
        resp.raise_for_status()
        page = resp.json()
        data.extend(page.get("results", []))
        url = page.get("next")
    return data


def fetch_names(url: str = URL) -> list[str]:
    """Download the list of names as plain strings."""
    df = pd.DataFrame(paginated_results(url))
    if "nome" in df:
        names = df["nome"].tolist()
    else:
        names = df.get("name", pd.Series()).dropna().tolist()
    return [str(n) for n in names]


def save_names(names: list[str], path: Path = OUTFILE) -> None:
    """Write names to ``path`` separated by newlines."""
    path.write_text("\n".join(names), encoding="utf-8")


def main() -> None:
    names = fetch_names()
    print(f"Fetched {len(names)} names.")
    save_names(names)
    print(f"Saved to {OUTFILE}")


if __name__ == "__main__":
    main()
