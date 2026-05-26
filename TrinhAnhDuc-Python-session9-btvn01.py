# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn bị hủy
delivery_orders.remove("GE003-CANCEL")

# Bàn giao đơn cuối
transferred_order = delivery_orders.pop()

# In kết quả
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)