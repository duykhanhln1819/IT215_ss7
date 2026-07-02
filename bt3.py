# Phần 1: Báo cáo phân tích và thiết kế giải pháp
# 1. Phân tích bài toán (I/O)
# Input

# Endpoint

# POST /orders

# Request Body

# {
#     "product_id": 101,
#     "quantity": 2
# }

# Schema

# Trường	Kiểu dữ liệu	Ý nghĩa
# product_id	int	Mã sản phẩm
# quantity	int	Số lượng cần mua
# Output khi thành công

# HTTP 201 Created

# {
#     "message": "Tạo đơn hàng thành công",
#     "data": {
#         "id": 1,
#         "product_id": 101,
#         "quantity": 2,
#         "total_price": 2400000.0
#     }
# }
# Output khi thất bại

# Sản phẩm không tồn tại

# HTTP 404 Not Found

# {
#     "detail": "Không tìm thấy sản phẩm"
# }

# Số lượng không hợp lệ

# HTTP 400 Bad Request

# {
#     "detail": "Số lượng mua phải lớn hơn 0"
# }

# Không đủ hàng trong kho

# HTTP 400 Bad Request

# {
#     "detail": "Sản phẩm không đủ số lượng trong kho"
# }
# 2. Thiết kế các bước xử lý
# Nhận dữ liệu từ client (product_id, quantity).
# Tìm sản phẩm trong products_db.
# Nếu không tìm thấy sản phẩm → raise HTTPException(404).
# Kiểm tra quantity > 0.
# Nếu quantity <= 0 → raise HTTPException(400).
# Kiểm tra quantity <= stock.
# Nếu số lượng vượt tồn kho → raise HTTPException(400).
# Trừ số lượng tồn kho của sản phẩm.
# Tạo đơn hàng mới.
# Thêm đơn hàng vào orders_db.
# Trả về HTTP 201 Created cùng thông tin đơn hàng.
# Phần 2: Mã nguồn hoàn chỉnh
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]

orders_db = []


class OrderCreate(BaseModel):
    product_id: int
    quantity: int


@app.post("/orders", status_code=status.HTTP_201_CREATED)
def create_order(order: OrderCreate):

    # Tìm sản phẩm
    product = next(
        (item for item in products_db if item["id"] == order.product_id),
        None
    )

    # Kiểm tra sản phẩm tồn tại
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sản phẩm"
        )

    # Kiểm tra số lượng hợp lệ
    if order.quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Số lượng mua phải lớn hơn 0"
        )

    # Kiểm tra tồn kho
    if order.quantity > product["stock"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sản phẩm không đủ số lượng trong kho"
        )

    # Trừ kho
    product["stock"] -= order.quantity

    # Tạo đơn hàng
    new_order = {
        "id": len(orders_db) + 1,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "total_price": order.quantity * product["price"]
    }

    # Lưu đơn hàng
    orders_db.append(new_order)

    return {
        "message": "Tạo đơn hàng thành công",
        "data": new_order
    }
