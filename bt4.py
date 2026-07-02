# Phần 1: Phân tích & Đề xuất đa giải pháp
# 1. Phân tích Input/Output
# Input

# Endpoint

# GET /orders/{order_id}/payment

# Path Parameter

# order_id (int): Mã đơn hàng cần tra cứu.
# Output khi thành công

# HTTP 200 OK

# {
#     "order_id": 1,
#     "payment_status": "PAID",
#     "method": "BANK_TRANSFER"
# }
# Output khi thất bại
# Không tìm thấy đơn hàng

# HTTP 404 Not Found

# {
#     "detail": "Không tìm thấy đơn hàng"
# }
# Lỗi hệ thống

# HTTP 500 Internal Server Error

# {
#     "detail": "Đã xảy ra lỗi hệ thống. Vui lòng thử lại sau."
# }
# 2. Đề xuất giải pháp
# Giải pháp 1: Lưu dữ liệu dạng List
# orders_list = [
#     {
#         "id": 1,
#         "code": "SP001",
#         "payment_status": "PAID",
#         "method": "BANK_TRANSFER"
#     },
#     {
#         "id": 2,
#         "code": "SP002",
#         "payment_status": "UNPAID",
#         "method": "NONE"
#     }
# ]

# Tìm kiếm:

# order = next((o for o in orders_list if o["id"] == order_id), None)
# Phải duyệt từng phần tử.
# Độ phức tạp O(n).
# Giải pháp 2: Lưu dữ liệu dạng Dict
# orders_dict = {
#     1: {
#         "code": "SP001",
#         "payment_status": "PAID",
#         "method": "BANK_TRANSFER"
#     },
#     2: {
#         "code": "SP002",
#         "payment_status": "UNPAID",
#         "method": "NONE"
#     }
# }

# Tìm kiếm:

# order = orders_dict.get(order_id)
# Tra cứu trực tiếp theo khóa.
# Độ phức tạp trung bình O(1).
# Phần 2: So sánh & Lựa chọn giải pháp
# Tiêu chí	Giải pháp 1: Duyệt List	Giải pháp 2: Dùng Dict
# Tốc độ tìm kiếm	Chậm khi dữ liệu lớn (O(n))	Rất nhanh (O(1))
# Bộ nhớ tiêu hao	Ít hơn	Tốn bộ nhớ hơn một chút
# Độ dễ hiểu	Dễ với người mới	Dễ khi đã hiểu Dictionary
# Khả năng bảo trì	Khó tối ưu khi dữ liệu lớn	Dễ mở rộng và bảo trì
# Bối cảnh phù hợp	Dữ liệu nhỏ	Dữ liệu lớn, tra cứu thường xuyên
# Kết luận

# Giải pháp sử dụng Dictionary là tối ưu hơn vì:

# Tra cứu rất nhanh.
# Không cần duyệt toàn bộ danh sách.
# Phù hợp với hệ thống có hàng chục nghìn hoặc hàng triệu đơn hàng.
# Giảm thời gian phản hồi của API.
# Phần 3: Code FastAPI
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

orders_dict = {
    1: {
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}


@app.get("/orders/{order_id}/payment")
def get_payment(order_id: int):
    try:
        order = orders_dict.get(order_id)

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy đơn hàng"
            )

        return {
            "order_id": order_id,
            "payment_status": order["payment_status"],
            "method": order["method"]
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Đã xảy ra lỗi hệ thống. Vui lòng thử lại sau."
        )