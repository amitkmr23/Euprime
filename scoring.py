from datetime import datetime

KEYWORDS = [
    "3d", "spheroid", "organoid",
    "microphysiological", "liver-on-chip",
    "hepatotoxicity", "dili"
]

def score(row):
    score = 0
    current_year = datetime.now().year

    # 1. Scientific recency (graded)
    age = current_year - row["Year"]
    if age == 0:
        score += 40
    elif age == 1:
        score += 30
    elif age == 2:
        score += 20
    else:
        score += 10

    # 2. Paper relevance
    title = row["Paper"].lower()
    score += min(
        sum(1 for k in KEYWORDS if k in title) * 5,
        20
    )

    # 3. Role fit
    if "toxicology" in row["Title"].lower():
        score += 25

    # 4. Budget signal
    if row["NIH Grants"] > 0:
        score += 20

    # 5. Geography
    if row["Country"] in ["US", "CH", "DE", "UK"]:
        score += 15
    elif row["Country"] in ["JP", "ES", "DK"]:
        score += 10
    else:
        score += 5

    return min(score, 100)
