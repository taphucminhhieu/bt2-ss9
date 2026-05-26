# # Danh sách đơn hàng ban đầu
# express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# # Thêm đơn hàng mới vào cuối danh sách
# express_orders.append("GE104")

# # Chèn đơn hàng hỏa tốc vào đầu danh sách
# express_orders.insert(0, "GE100-FAST")

# # Sửa mã đơn hàng bị nhập sai
# express_orders[1] = "GE102-UPDATED"

# # Xóa đơn hàng bị khách hủy
# express_orders.pop(3)

# # Lấy đơn hàng đầu tiên ra để bắt đầu giao
# current_order = express_orders.pop()

# print("Danh sách đơn hàng còn lại:", express_orders)
# print("Đơn hàng đang giao:", current_order)


# phân tích : 
#  ds express_orders  sẽ thay đổi là ở mảng đầu ds thay vì GE101 thì sẽ là GE100-FAST
#   có thể là do sau khi thêm GE100-FAST làm kí tự đầu tiên ở trên thì sau sửa lại thì nó lại sửa nhầm GE101 . 
    #  để sửa GE102-WRONG thì phải là index vị trí số 2
# sau khi thêm mới dữ liệu vào đầu danh sách thì hiện tại GE102-WRONG đang là vị trí số 2
# nếu như mà đã thêm GE-FAST vào đầu bảng thì express_orders.pop(3) sẽ xoá GE103-CANCEL dựa vào vị trí index 
#  nếu dùng remove thì chỉ cần để remove xoá đi fữ liệu người dùng là đủ ko cần xem vị trí index lại rất tiện 
# pop luôn mặc định xoá phần tử cuối cùng 
# do đang không truyện index nào nên mặc định là trừ cuối list 
# muốn lấy đơn hàng đầu tiên để giao thì dùng pop(0) . cái danh sách đó 

# sửa lỗi 
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai 
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy 
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao

current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)