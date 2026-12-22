import json
import pytest
from app import create_app


@pytest.fixture
def app(tmp_path):
    # Create temporary test data
    test_sites = [
        {
            "rayze_id": "TEST001",
            "site": "Demo Research Center",
            "country": "India",
            "status": "Active"
        },
        {
            "rayze_id": "TEST002",
            "site": "Clinical Research Institute",
            "country": "USA",
            "status": "Recruiting"
        }
    ]

    sites_file = tmp_path / "sites.json"

    with open(sites_file, "w") as file:
        json.dump(test_sites, file, indent=4)

    # Create test application
    app = create_app()

    app.config.update({
        "TESTING": True,
        "SITES_DATA": str(sites_file)
    })

    yield app


@pytest.fixture
def client(app):
    return app.test_client()