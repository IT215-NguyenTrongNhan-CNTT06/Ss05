from fastapi import FastAPI, HTTPException, status

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]


@app.delete("/products/{product_id}")
def stop_selling_product(product_id: int):
    for product in products:
        if product["id"] == product_id:

            if not product["is_active"]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Product already inactive"
                )

            product["is_active"] = False

            return {
                "message": "Stop selling product successfully",
                "data": product
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )

"""
1. Luồng dữ liệu
Client gửi request DELETE /products/{product_id}.
API nhận product_id từ Path Parameter.
Tìm sản phẩm trong danh sách products.
Nếu không tìm thấy sản phẩm → trả về lỗi Product not found.
Nếu sản phẩm đã có is_active = False → trả về lỗi Product already inactive.
Nếu sản phẩm đang kinh doanh (is_active = True) → cập nhật is_active = False.
Trả về thông báo Stop selling product successfully cùng thông tin sản phẩm đã cập nhật.
"""