import requests

def get_affiliation(name):
    r = requests.get(
        "https://api.openalex.org/works",
        params={"search": name, "per_page": 1}
    ).json()

    if r["results"]:
        auth = r["results"][0].get("authorships", [])
        if auth and auth[0]["institutions"]:
            inst = auth[0]["institutions"][0]
            return inst["display_name"], inst.get("country_code", "")
    return "", ""
