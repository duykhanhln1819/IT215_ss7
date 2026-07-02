# # STT: 1

# Dữ liệu/Endpoint gửi lên:

# PUT /orders/999/status với status = "SHIPPING"

# Kết quả hiện tại (Mã HTTP + Body):

# HTTP 200 OK
# {
#     "statusCode": 200,
#     "message": "Cập nhật thành công",
#     "data": null
# }

# Kết quả đúng mong muốn:

# HTTP 404 Not Found
# {
#     "detail": "Order not found"
# }

# Lỗi phát hiện:

# Không sử dụng HTTPException khi không tìm thấy đơn hàng.
# Chỉ dùng print("Order not found!") nên chương trình vẫn tiếp tục thực thi.
# API trả về 200 OK thay vì 404 Not Found.
# STT: 2

# Dữ liệu/Endpoint gửi lên:

# PUT /orders/1/status với status = "TRONG_SANG"

# Kết quả hiện tại (Mã HTTP + Body):

# HTTP 200 OK
# {
#     "error": "Trạng thái không hợp lệ"
# }

# Kết quả đúng mong muốn:

# HTTP 400 Bad Request
# {
#     "detail": "Trạng thái không hợp lệ"
# }

# Lỗi phát hiện:

# Trả lỗi bằng return thay vì raise HTTPException.
# Trả sai mã HTTP (200 OK thay vì 400 Bad Request).
# Sử dụng Magic Number khi khai báo trực tiếp danh sách trạng thái ["PENDING", "SHIPPING", "DELIVERED"] trong câu lệnh if thay vì định nghĩa thành hằng số hoặc Enum.
# 2. Code sau khi sửa
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

# Loại bỏ Magic Number
VALID_STATUS = [
    "PENDING",
    "SHIPPING",
    "DELIVERED"
]


class StatusUpdate(BaseModel):
    status: str


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order


@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):

    # Tìm đơn hàng
    order = next((o for o in orders_db if o["id"] == order_id), None)

    # Sai thì raise ngay
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    # Kiểm tra trạng thái hợp lệ
    if data.status not in VALID_STATUS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Trạng thái không hợp lệ"
        )

    # Đúng thì cập nhật
    order["status"] = data.status

    return {
        "statusCode": status.HTTP_200_OK,
        "message": "Cập nhật thành công",
        "data": order
    }
# 3. Kết quả sau khi sửa
# Test Case 1

# Request

# PUT /orders/999/status

# Body

# {
#     "status": "SHIPPING"
# }

# Response

# HTTP/1.1 404 Not Found
# {
#     "detail": "Order not found"
# }
# Test Case 2

# Request

# PUT /orders/1/status

# Body

# {
#     "status": "TRONG_SANG"
# }

# Response

# HTTP/1.1 400 Bad Request
# {
#     "detail": "Trạng thái không hợp lệ"
# }