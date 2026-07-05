# STT | Dữ liệu gửi lên  | Kết quả hiện tại                                   | Kết quả đúng                                           | Lỗi phát hiện                                           
# 1   | order_id = 999   | HTTP 200 OK {"message":"Order not found"}          | HTTP 404 Not Found {"message":"Order not found"}       | Trả về sai mã HTTP, phải là 404                    
# 2   | order_id = 1     | HTTP 200 OK Trả về cả profit_margin và supplier_id | HTTP 200 OK Chỉ trả về id, customer_name, total_amount | Lộ thông tin nhạy cảm profit_margin, supplier_id 

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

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

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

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
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Order not found"
    )