def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy", "message": "API is running fine"}



def test_get_sites(client , sample_sites):
    response = client.get("/api/v1/sites/")

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert response.json["total"] == 2
    assert len(response.json["data"]) == 2

def test_get_single_site(client , sample_sites ):
    response = client.get("/api/v1/sites/TEST001")

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert response.json["data"]["rayze_id"] == "TEST001"
    assert response.json["data"]["country"] == "India"


def test_create_duplicate_site(client , sample_sites):
    payload = {
        "rayze_id": "TEST001",
        "site": "Duplicate Research Center",
        "country": "India",
        "status": "Active"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 409
    assert response.json["status"] == "error"
    assert response.json["message"] == "Site already exists"

def test_get_nonexistent_site(client):
    response = client.get("/api/v1/sites/INVALID999")

    assert response.status_code == 404
    assert response.json["status"] == "error"
    assert response.json["message"] == "Site not found"



def test_create_site(client , sample_sites):
    payload = {
        "rayze_id": "TEST003",
        "site": "New Research Center",
        "country": "India",
        "status": "Active"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 201
    assert response.json["status"] == "success"
    assert response.json["data"]["rayze_id"] == "TEST003"



def test_create_site_invalid_payload(client):
    payload = {
        "rayze_id": "TEST004",
        "site": "",
        "country": "India",
        "status": "Active"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 400
    assert response.json["status"] == "error"
    assert "site" in response.json["errors"]


def test_update_site(client , sample_sites):
    payload = {
        "site": "Updated Research Center",
        "country": "India",
        "status": "Recruiting"
    }

    response = client.put("/api/v1/sites/TEST001", json=payload)

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert response.json["data"]["site"] == "Updated Research Center"
    assert response.json["data"]["status"] == "Recruiting"
    assert response.json["data"]["rayze_id"] == "TEST001"



def test_update_site_invalid_payload(client):
    payload = {
        "site": "",
        "country": "India",
        "status": "Recruiting"
    }

    response = client.put("/api/v1/sites/TEST001", json=payload)

    assert response.status_code == 400
    assert response.json["status"] == "error"
    assert "site" in response.json["errors"]



def test_update_nonexistent_site(client):
    payload = {
        "site": "Unknown Research Center",
        "country": "India",
        "status": "Active"
    }

    response = client.put("/api/v1/sites/INVALID999", json=payload)

    assert response.status_code == 404
    assert response.json["message"] == "Site not found"




    
def test_delete_site(client , sample_sites):
    response = client.delete("/api/v1/sites/TEST001")

    assert response.status_code == 200
    assert response.json["status"] == "success"
    assert response.json["message"] == "Site deleted successfully"
    assert response.json["data"]["rayze_id"] == "TEST001"



def test_delete_nonexistent_site(client):
    response = client.delete("/api/v1/sites/INVALID999")

    assert response.status_code == 404
    assert response.json["status"] == "error"
    assert response.json["message"] == "Site not found"




def test_global_404_handler(client, sample_sites):
    response = client.get("/this-route-does-not-exist")

    assert response.status_code == 404
    assert response.json["status"] == "error"
    assert response.json["message"] == "The requested URL was not found on the server. If you entered the URL manually please check your spelling and try again."
    assert response.json["code"] == 404


def test_global_405_handler(client):
    response = client.patch("/api/v1/sites/TEST001")

    assert response.status_code == 405
    assert response.json["status"] == "error"
    assert response.json["code"] == 405



def test_create_site_malformed_json(client):
    response = client.post(
        "/api/v1/sites/",
        data="this is not valid json",
        content_type="application/json"
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"


def test_create_site_non_object_json(client):
    response = client.post(
        "/api/v1/sites/",
        json=["TEST003", "Demo Center"]
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"


def test_create_site_empty_payload(client):
    response = client.post(
        "/api/v1/sites/",
        json={}
    )

    assert response.status_code == 400
    assert response.json["status"] == "error"



def test_create_site_missing_required_fields(client):
    payload = {
        "rayze_id": "TEST003",
        "site": "Demo Research Center"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 400
    assert response.json["status"] == "error"
    assert "country" in response.json["errors"]
    assert "status" in response.json["errors"]


def test_create_site_empty_string_values(client):
    payload = {
        "rayze_id": "TEST003",
        "site": "   ",
        "country": "India",
        "status": "Active"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 400
    assert response.json["status"] == "error"
    assert "site" in response.json["errors"]


def test_create_site_invalid_status(client):
    payload = {
        "rayze_id": "TEST003",
        "site": "Demo Research Center",
        "country": "India",
        "status": "Unknown Status"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 400
    assert response.json["status"] == "error"
    assert "status" in response.json["errors"]


def test_create_site_status_case_normalization(client):
    payload = {
        "rayze_id": "TEST003",
        "site": "Demo Research Center",
        "country": "India",
        "status": "active"
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 201
    assert response.json["data"]["status"] == "Active"




def test_create_site_trims_whitespace(client):
    payload = {
        "rayze_id": "TEST003",
        "site": "  Demo Research Center  ",
        "country": "  India  ",
        "status": "  Active  "
    }

    response = client.post("/api/v1/sites/", json=payload)

    assert response.status_code == 201
    assert response.json["data"]["site"] == "Demo Research Center"
    assert response.json["data"]["country"] == "India"
    assert response.json["data"]["status"] == "Active"
