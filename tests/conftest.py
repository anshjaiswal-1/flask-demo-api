
import pytest
from app import create_app
from models import db 
from models.site import Site


@pytest.fixture
def app(tmp_path):
    # Create test application
    app = create_app()
    test_database = tmp_path / "test_flask_demo.db"
    app.config.update({
        "TESTING": True,
        "SQLALCHMEY_DATABASE_URI": f"sqlite:///{test_database}",
    })
    with app.app_context():
        db.create_all()
        yield app 
        
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def sample_sites(app):
    sites = [
        Site(
            rayze_id="TEST001",
            site="Site A",
            country="India",
            status="Active"            
        ),
        Site(
            rayze_id="TEST002",
            site="Site B",
            country="USA",
            status="Inactive"  
        )
    ]

    with app.app_context():
        db.session.add_all(sites)
        db.session.commit()

    return sites


@pytest.fixture
def sample_sites(app):
    sites = [
        Site(
            rayze_id="TEST001",
            site="Demo Research Center",
            country="India",
            status="Active"
        ),
        Site(
            rayze_id="TEST002",
            site="Clinical Research Institute",
            country="USA",
            status="Recruiting"
        )
    ]

    with app.app_context():
        db.session.add_all(sites)
        db.session.commit()

    return sites