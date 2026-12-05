from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_and_get_item():
    # アイテムを作成
    response = client.post(
        "/items",
        json={"name": "マルチステージテスト", "price": 2000},
    )
    assert response.status_code == 201
    item_id = response.json()["id"]

    # 作成したアイテムを取得
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "マルチステージテスト"
    assert response.json()["price"] == 2000
