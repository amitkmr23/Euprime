from Bio import Entrez
import pandas as pd

Entrez.email = "your@email.com"

def fetch_authors(query, limit=25):
    handle = Entrez.esearch(
        db="pubmed",
        term=query,
        retmax=limit,
        sort="pub date"
    )
    ids = Entrez.read(handle)["IdList"]

    rows = []
    for pid in ids:
        summary = Entrez.esummary(db="pubmed", id=pid)
        data = Entrez.read(summary)[0]
        authors = data.get("AuthorList", [])
        if authors:
            rows.append({
                "Name": authors[0],
                "Paper": data["Title"],
                "Year": int(data["PubDate"][:4])
            })
    return pd.DataFrame(rows)
