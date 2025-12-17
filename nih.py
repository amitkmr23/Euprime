import requests


def grant_count(name: str) -> int:
    """Return the number of NIH projects matching PI `name`.

    Handles network errors, timeouts, and unexpected API shapes by returning 0.
    """
    payload = {
        "criteria": {"pi_names": [name]},
        "limit": 5
    }

    try:
        resp = requests.post(
            "https://api.reporter.nih.gov/v2/projects/search",
            json=payload,
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()

        # Expected: dict with key "projects" -> list
        if isinstance(data, dict):
            projects = data.get("projects")
            if isinstance(projects, list):
                return len(projects)
            return 0

        # Some endpoints may return a plain list
        if isinstance(data, list):
            return len(data)

        return 0
    except (requests.RequestException, ValueError):
        return 0
