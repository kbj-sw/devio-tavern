def validate_item_response(response):
    """アイテムレスポンスのカスタム検証"""
    data = response.json()
    assert "id" in data, "レスポンスにidフィールドがありません"
    assert isinstance(data["id"], int), "idが整数ではありません"
    assert data["price"] > 0, f"priceが0以下です: {data['price']}"
