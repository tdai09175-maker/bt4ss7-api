from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Order Payment API"
)

# Chuyển từ List sang Dict để tra cứu O(1)
orders_db = {
    1: {
        "id": 1,
        "code": "SP001",
        "payment_status": "PAID",
        "method": "BANK_TRANSFER"
    },
    2: {
        "id": 2,
        "code": "SP002",
        "payment_status": "UNPAID",
        "method": "NONE"
    }
}

# DTO trả về
class PaymentResponseDTO(BaseModel):
    payment_status: str
    method: str


@app.get("/orders/{order_id}/payment",response_model=PaymentResponseDTO)
def get_payment(order_id: int):
    try:
        order = orders_db[order_id]

        # Không tìm thấy đơn hàng
        if order is None:
            raise HTTPException(
                status_code=404,
                detail="Order not found"
            )

        return order
       

    # Ngoại lệ chủ động
    except HTTPException:
        raise

    # Che lỗi hệ thống
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )