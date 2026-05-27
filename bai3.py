"""
(1) Phân tích và thiết kế giải pháp
 Phân tích Input / Output
Input
Người dùng nhập:
1. Lựa chọn menu
Kiểu dữ liệu: string
Giá trị hợp lệ:
"1" → Hiển thị danh sách
"2" → Thêm đơn hàng
"3" → Xóa đơn hàng
"4" → Thoát
2. Mã đơn hàng mới
Kiểu dữ liệu: string
Cần xử lý:
strip() → xóa khoảng trắng
upper() → chuyển thành chữ hoa
Ví dụ:
"   ge004   " -> "GE004"
3. Mã đơn hàng cần xóa
Kiểu dữ liệu: string
Cần chuẩn hóa:
strip()
upper()
Output
Chức năng 1
Hiển thị danh sách đơn hàng:
Danh sách đơn hàng hiện tại:
1. GE001
2. GE002
3. GE003
Hoặc:
Danh sách đơn hàng hiện đang trống.
Chức năng 2
Thông báo thêm thành công:
Thêm đơn hàng thành công!
Chức năng 3
Nếu xóa thành công:
Xóa đơn hàng thành công!
Nếu không tồn tại:
Không tìm thấy mã đơn hàng cần xóa!
Chức năng 4
Thoát chương trình.
Trường hợp nhập sai menu
Lựa chọn không hợp lệ, vui lòng nhập lại!

"""
#  Thiết kế thuật toán (Pseudocode)"
'''
Khởi tạo danh sách order_list

Lặp vô hạn:
    Hiển thị menu

    Nhập lựa chọn

    Nếu lựa chọn = 1:
        Nếu danh sách rỗng:
            In thông báo danh sách trống
        Ngược lại:
            In toàn bộ đơn hàng

    Nếu lựa chọn = 2:
        Nhập mã đơn hàng mới
        Chuẩn hóa dữ liệu
        Thêm vào danh sách
        In thông báo thành công

    Nếu lựa chọn = 3:
        Nhập mã cần xóa
        Chuẩn hóa dữ liệu

        Nếu mã tồn tại:
            Xóa khỏi danh sách
            In thông báo thành công
        Ngược lại:
            In không tìm thấy

    Nếu lựa chọn = 4:
        In thông báo thoát
        Dừng chương trình

    Ngược lại:
        In thông báo lỗi

'''
order_list = ["GE001", "GE002", "GE003"]
while True: 
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn:")

    if not (choice.isdigit()): 
        print("Vui lòng nhập lựa chọn hợp lệ!!!")
        continue 
    choice = int(choice)

    match choice : 
        case 1: 
            if len(order_list)== 0 : 
                print("Danh sách đơn hàng rỗng")
            else : 
                print("Danh sách đơn hiện tại:")
                for index , order in enumerate(order_list,start=1): 
                    print(f"{index}:{order}")
        case 2: 
            new_order = input("Nhập mã đơn hàng mới: ")
            new_order = new_order.strip().upper()

            if new_order == "":
                print("Mã đơn hàng không được để trống!")
            else:
                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")
        case 3: 
            remove_order = input("Nhập mã đơn hàng cần xóa: ")

            if remove_order in order_list: 
                order_list.remove(remove_order)
                print("Xóa thành công")
            else: 
                print("Không có đơn mã sản này!!")
        case 4: 
            print("bạn đã thoát chương trình !!!")        
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")