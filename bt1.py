# STT: 1

# Dữ liệu gửi lên:

# GET /orders/999

# Kết quả hiện tại (Mã HTTP + Body):

# HTTP 200 OK
# {
#     "message": "Order not found"
# }

# Kết quả đúng mong muốn:

# HTTP 404 Not Found
# {
#     "detail": "Order not found"
# }

# Lỗi phát hiện:

# API trả về sai mã trạng thái HTTP.
# Khi không tìm thấy đơn hàng phải trả về 404 Not Found, không phải 200 OK.
# STT: 2

# Dữ liệu gửi lên:

# GET /orders/1

# Kết quả hiện tại (Mã HTTP + Body):

# HTTP 200 OK
# {
#     "id": 1,
#     "customer_name": "Nguyen Van A",
#     "total_amount": 1500000.0,
#     "profit_margin": 0.25,
#     "supplier_id": "SUP_DELL_01"
# }

# Kết quả đúng mong muốn:

# HTTP 200 OK
# {
#     "id": 1,
#     "customer_name": "Nguyen Van A",
#     "total_amount": 1500000.0
# }

# Lỗi phát hiện:

# API làm lộ dữ liệu nội bộ profit_margin và supplier_id.
# Hai trường này là thông tin nhạy cảm, không được phép trả về trong API công khai theo yêu cầu bảo mật.
# 2. Code sau khi sửa
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Dữ liệu nội bộ
orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

# Model nội bộ
class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str


# Model trả về cho client
class OrderPublic(BaseModel):
    id: int
    customer_name: str
    total_amount: float


@app.get("/orders/{order_id}", response_model=OrderPublic)
def get_order_detail(order_id: int):

    for order in orders_db:
        if order["id"] == order_id:
            return order

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )
# 3. Kết quả sau khi sửa
# Test 1

# Request

# GET /orders/999

# Response

# HTTP/1.1 404 Not Found
# {
#     "detail": "Order not found"
# }
# Test 2

# Request

# GET /orders/1

# Response

# HTTP/1.1 200 OK
# {
#     "id": 1,
#     "customer_name": "Nguyen Van A",
#     "total_amount": 1500000.0
# }