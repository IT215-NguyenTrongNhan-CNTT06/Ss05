from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]


class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):

    # Kiểm tra trùng mã sản phẩm
    for item in products:
        if item["code"] == product.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product code already exists."
            )

    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }

    products.append(new_product)

    return {
        "message": "Create product successfully",
        "data": new_product
    }



"""
Phần 1. Chỉ ra lỗi bằng test case
STT	    Dữ liệu gửi lên	        Kết quả hiện tại	    Kết quả đúng mong muốn	              Lỗi phát hiện
1	     code = "SP001"	        Vẫn tạo thành công      Báo lỗi mã sản phẩm đã tồn tại        Không kiểm tra trùng code
                                sản phẩm mới	

2	     code = "SP002"	        Vẫn tạo thành công      Báo lỗi mã sản phẩm đã tồn tại        Cho phép tạo nhiều sản phẩm cùng mã
                                sản phẩm mới		
"""
