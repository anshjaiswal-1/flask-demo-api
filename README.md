# Flask Demo API

A lightweight REST API built with **Python** and **Flask**, demonstrating CRUD operations, request validation, error handling, JSON-based data persistence, application logging, and automated testing.

> **Project scope:** This is an independent backend learning exercise using fictional mock data. It is not a production clinical-trial management application or a production implementation of any company system.

## Features

- RESTful endpoints for managing fictional research-site records
- Create, read, update, and delete (CRUD) operations
- Flask Blueprint-based route organization
- Local JSON file storage
- Country-based filtering
- Request payload validation
- Configurable allowed site statuses through `config.json`
- Duplicate site ID detection
- Consistent JSON error responses
- Global HTTP and unexpected exception handling
- Application logging
- Automated tests with `pytest` and Flask's test client
- Test coverage reporting with `pytest-cov`

## Technology Stack

- Python
- Flask
- JSON
- pytest
- pytest-cov
- Postman (for manual API testing)

## Project Structure

```text
flask-demo-api/
├── app.py
├── config.json
├── requirements.txt
├── .gitignore
├── README.md
├── data/
│   └── sites.json
├── routes/
│   ├── __init__.py
│   └── sites.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    └── test_sites.py
```

## Getting Started

### Prerequisites

- Python 3.9 or later
- pip
- Git

### 1. Clone the repository

```bash
git clone <repository-url>
cd flask-demo-api
```

Replace `<repository-url>` with the URL of your GitHub repository.

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

## Run the API

Start the Flask development server:

```bash
python3 app.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

### Health check

Send a `GET` request to:

```http
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "message": "API is running fine"
}
```

## API Reference

The site-management endpoints use the following base path:

```text
/api/v1/sites
```

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/sites/` | Retrieve all sites |
| `GET` | `/api/v1/sites/?country=India` | Retrieve sites filtered by country |
| `GET` | `/api/v1/sites/<rayze_id>` | Retrieve one site by ID |
| `POST` | `/api/v1/sites/` | Create a site |
| `PUT` | `/api/v1/sites/<rayze_id>` | Update an existing site |
| `DELETE` | `/api/v1/sites/<rayze_id>` | Delete a site |

### Site record format

A site record has the following shape:

```json
{
  "rayze_id": "TEST001",
  "site": "Demo Research Center",
  "country": "India",
  "status": "Active"
}
```

### Create a site

Send a `POST` request to `/api/v1/sites/` with a JSON body:

```json
{
  "rayze_id": "TEST003",
  "site": "Clinical Research Center",
  "country": "India",
  "status": "Active"
}
```

A successful request returns `201 Created`.

### Update a site

Send a `PUT` request to `/api/v1/sites/TEST003`:

```json
{
  "site": "Updated Research Center",
  "country": "India",
  "status": "Recruiting"
}
```

A successful request returns `200 OK`. The `rayze_id` is taken from the URL and remains unchanged.

### Delete a site

Send a `DELETE` request to `/api/v1/sites/TEST003`.

A successful request returns `200 OK` and includes the deleted record in the response.

## Configuration and Validation

Allowed site statuses are maintained in `config.json`. The API reads this configuration when validating a submitted status, so the allowed values can be changed without changing the validation function.

The validator checks that required fields are non-empty strings and trims leading and trailing whitespace. Status matching is case-insensitive; accepted values are normalized to the spelling configured in `config.json`.

For `POST`, the required fields are:

- `rayze_id`
- `site`
- `country`
- `status`

For `PUT`, the required fields are:

- `site`
- `country`
- `status`

## Error Responses

Errors use a consistent JSON structure. For example:

```json
{
  "status": "error",
  "message": "Site not found",
  "code": 404
}
```

Validation errors can also include an `errors` object with field-specific details.

| HTTP status | Meaning |
|---|---|
| `200` | Request completed successfully |
| `201` | Resource created |
| `400` | Invalid request or validation failure |
| `404` | Resource or route not found |
| `405` | HTTP method not allowed |
| `409` | Duplicate site ID |
| `500` | Unexpected server error |

## Automated Testing

Tests are written with `pytest` and use Flask's test client.

Run the test suite:

```bash
python3 -m pytest -v
```

Run tests with a coverage report:

```bash
python3 -m pytest --cov=app --cov=routes --cov-report=term-missing
```

### Latest test results

- **Tests passed:** 22
- **Overall statement coverage:** 93%

The test suite covers CRUD operations, request validation, duplicate records, malformed JSON, missing resources, and HTTP error handling.

## Data Storage and Limitations

The application stores records in `data/sites.json`. It does not currently use a database.

This is a learning project, not a production-ready service. It does not implement authentication, authorization, database transactions, or production-grade concurrent-write protection. The Flask development server is intended for local development only.
