import json
import argparse 
import random 
from pathlib import Path



COUNTRIES = [
    "India",
    "United States",
    "United Kingdom",
    "Germany",
    "France",
    "Canada",
    "Australia",
    "Japan",
    "Singapore",
    "South Korea",
    "Brazil",
    "Spain",
    "Italy",
    "Netherlands",
    "Sweden",
    "Switzerland",
    "Denmark",
    "Belgium",
    "Poland",
    "Ireland"
]

SITE_PREFIXES = [
    "Central",
    "Advanced",
    "National",
    "Regional",
    "Premier",
    "Metropolitan",
    "Global",
    "Integrated",
    "International",
    "Clinical"
]

SITE_SUFFIXES = [
    "Research Center",
    "Medical Institute",
    "Clinical Institute",
    "Research Hospital",
    "Healthcare Center",
    "Medical Research Facility",
    "Clinical Research Unit",
    "Health Sciences Center"
]


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config.json"
OUTPUT_FILE = BASE_DIR / "data" / "generated_sites.json"


def load_config():
    with open(CONFIG_FILE, "r") as file:
        return json.load(file)


def load_allowed_statuses():
    config = load_config()
    return config.get("allowed_statuses", [])



def generate_sites(count, seed=42):
    rng = random.Random(seed)
    allowed_statuses = load_allowed_statuses()

    if not allowed_statuses:
        raise ValueError("No allowed statuses found in config.json")

    sites = []

    for i in range(1, count + 1):
        site_name = (
            f"{rng.choice(SITE_PREFIXES)} "
            f"{rng.choice(SITE_SUFFIXES)}"
        )

        site = {
            "rayze_id": f"DEMO{i:06d}",
            "site": site_name,
            "country": rng.choice(COUNTRIES),
            "status": rng.choice(allowed_statuses)
        }

        sites.append(site)

    return sites



def main():
    parser = argparse.ArgumentParser(
        description="Generate synthetic research site records"
    )
    parser.add_argument(
        "--count",
        type=int,
        default=1000,
        help="Number of site records to generate"
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible data"
    )

    args = parser.parse_args()

    if args.count <= 0:
        parser.error("--count must be greater than zero")

    sites = generate_sites(args.count, args.seed)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w") as file:
        json.dump(sites, file, indent=4)

    print(f"Successfully generated {len(sites)} site records.")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
