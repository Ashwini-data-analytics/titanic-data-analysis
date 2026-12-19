from http import client
from urllib import response

from app import app,df
def test_health():
    client=app.test_client()
    response = client.get('/api/health')
    assert response.status_code == 200
    assert response.json["status"]=="ok"

def test_head():
    client=app.test_client()
    response = client.get('/api/head')
    assert response.status_code == 200
    assert len(response.json) <=5

def test_info():
    client=app.test_client()
    response = client.get('/api/info')
    assert response.status_code == 200
    assert response.json["columns"]==len(df.columns)

def test_summary():
    client=app.test_client()
    response = client.get('/api/summary')
    assert response.status_code == 200
    assert response.json["rows"]==len(df)
    assert "overall_survival_rate" in response.json

def tes_insights():
    client=app.test_client()
    response = client.get('/api/insights')
    assert response.status_code == 200
    assert response.is_json

def test_passengers():
    client=app.test_client()
    response = client.get('/api/passengers')
    assert response.status_code == 200
    assert "records" in response.json
    assert "count" in response.json

def test_invalid_sex():
    client=app.test_client()
    response=client.get("/api/passengers?sex=unknown")
    assert response.status_code==400
    assert "error" in response.json

def test_not_found():
    client=app.test_client()
    response=client.get("/wrong-url")
    assert response.status_code==404
    assert response.json["error"]=="endpoint not found"

def test_describe():
    client = app.test_client()
    response = client.get("/api/describe")

    assert response.status_code == 200
    assert response.is_json


def test_filter_sex():
    client = app.test_client()
    response = client.get("/api/passengers?sex=female")

    assert response.status_code == 200

    for passenger in response.json["records"]:
        assert passenger["sex"] == "female"


def test_filter_pclass():
    client = app.test_client()
    response = client.get("/api/passengers?pclass=1")

    assert response.status_code == 200

    for passenger in response.json["records"]:
        assert passenger["pclass"] == 1


def test_filter_survived():
    client = app.test_client()
    response = client.get("/api/passengers?survived=1")

    assert response.status_code == 200

    for passenger in response.json["records"]:
        assert passenger["survived"] == 1

def test_csv_download():
    client=app.test_client()
    response =client.get("/api/passengers/csv")
    assert response.status_code == 200
    assert response.mimetype =="text/csv"
    assert "attachment" in response.headers["Content-Disposition"]

def test_csv_filter():
    client=app.test_client()
    response=client.get("/api/passengers/csv?sex=female")
    assert response.status_code == 200
    assert response.mimetype =="text/csv"
    assert "sex" in response.get_data(as_text=True)

def test_invalid_page():
    client=app.test_client()
    response=client.get("/api/passengers?page=0")
    assert response.status_code==400
    assert "error" in response.json

def test_invalid_limit():
    client=app.test_client()
    response=client.get("/api/passengers?limit=0")
    assert response.status_code==400
    assert "error" in response.json

def test_limit_is_capped_at_1000():
    client=app.test_client()
    response=client.get("/api/passengers?limit=200")
    assert response.status_code == 200
    assert response.json["limit"]==100
    assert len(response.json["records"])<=100