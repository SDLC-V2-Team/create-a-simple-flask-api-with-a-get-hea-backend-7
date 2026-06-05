import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_hello_returns_hello_world(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.data.decode() == 'Hello World'

def test_health_returns_200(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b''

def test_unknown_route_returns_404(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404

def test_post_to_get_endpoint_returns_405(client):
    response = client.post('/')
    assert response.status_code == 405