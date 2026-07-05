# STT | Dữ liệu gửi lên  | Kết quả hiện tại                                   | Kết quả đúng                                           | Lỗi phát hiện                                           
# 1   | order_id = 999   | HTTP 200 OK {"message":"Order not found"}          | HTTP 404 Not Found {"message":"Order not found"}       | Trả về sai mã HTTP, phải là 404                    
# 2   | order_id = 1     | HTTP 200 OK Trả về cả profit_margin và supplier_id | HTTP 200 OK Chỉ trả về id, customer_name, total_amount | Lộ thông tin nhạy cảm profit_margin, supplier_id 
