from fastapi.testclient import TestClient
from app import app

client = TestClient(app)
row = dict(TEMP=2, PRES=1020, DEWP=-5, WSPM=1, lag_pm=120)

def test_health():
    assert client.get("/health").json() == {"status":"ok"}

def test_predict():
    response = client.post("/predict", json=row)
    assert response.status_code == 200
    assert 0 <= response.json()["probability"] <= 1

def test_missing_lag():
    assert client.post("/predict", json=dict(row, lag_pm=None)).json()["lag_missing"]

def test_negative_wind():
    assert client.post("/predict", json=dict(row, WSPM=-1)).status_code == 422

def test_missing_weather():
    assert client.post("/predict", json={"lag_pm":20}).status_code == 422
