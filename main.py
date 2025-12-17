import argparse
from pubmed import fetch_authors
from openalex import get_affiliation
from nih import grant_count
from scoring import score
from sheets import upload

def run_pipeline(
    keywords,
    role,
    max_results=25,
    share_email=None,
    csv_only: bool = False,
    out_path: str = "results.csv",
):
    df = fetch_authors(keywords, max_results)

    affs, countries, grants = [], [], []
    for name in df["Name"]:
        a, c = get_affiliation(name)
        affs.append(a)
        countries.append(c)
        grants.append(grant_count(name))

    df["Affiliation"] = affs
    df["Country"] = countries
    df["NIH Grants"] = grants
    df["Title"] = role

    df["Probability"] = df.apply(score, axis=1)
    df = df.sort_values("Probability", ascending=False)
    df.insert(0, "Rank", range(1, len(df)+1))

    # If CSV-only mode is requested, save and return without attempting Sheets
    if csv_only:
        df.to_csv(out_path, index=False)
        print(f"Saved results to {out_path} (csv-only mode)")
        return df, None

    try:
        sheet_url = upload(
            df,
            "3D In-Vitro Lead Intelligence",
            share_email=share_email
        )
    except FileNotFoundError as e:
        print("Google Sheet not created:", e)
        df.to_csv(out_path, index=False)
        print("Saved results to", out_path)
        sheet_url = None
    except Exception as e:
        msg = str(e)
        print("Google Sheet not created:", msg)
        df.to_csv(out_path, index=False)
        print("Saved results to", out_path)
        sheet_url = None

    return df, sheet_url

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lead intelligence agent")
    parser.add_argument(
        "--csv-only",
        action="store_true",
        help="Save results to CSV and skip Google Sheets upload"
    )
    parser.add_argument(
        "--out",
        default="results.csv",
        help="CSV output path when saving results locally"
    )
    args = parser.parse_args()

    df, url = run_pipeline(
        "Drug-Induced Liver Injury AND 3D cell culture",
        "Director of Toxicology",
        share_email="your@email.com",
        csv_only=args.csv_only,
        out_path=args.out,
    )

    if url:
        print(url)
    else:
        print(f"Results saved to {args.out}")
