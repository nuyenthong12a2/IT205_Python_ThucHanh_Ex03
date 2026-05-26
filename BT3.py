print("--- HỆ THỐNG GIÁM SÁT HÓA ĐƠN CA LÀM VIỆC - RIKKEI STORE ---")

# Chức năng 1: Nhập tổng số lượng hóa đơn đã xuất trong ca
num_invoices = int(input("Nhập tổng số lượng hóa đơn trong ca: "))

# Kiểm tra nếu số lượng hóa đơn hợp lệ (phải lớn hơn 0)
if num_invoices <= 0:
    print("Số lượng hóa đơn không hợp lệ. Chương trình kết thúc.")
else:
    print(f"\nBắt đầu nhập giá trị cho {num_invoices} hóa đơn:")
    
    # Khởi tạo các biến để lưu giá trị Max và Min ban đầu
    max_invoice = 0
    min_invoice = 0

    # Chức năng 2: Lặp và nhập giá trị cho từng hóa đơn
    for i in range(1, num_invoices + 1):
        current_invoice = int(input(f"Nhập giá trị hóa đơn thứ {i} (VND): "))
        
        # Nếu là hóa đơn đầu tiên được nhập vào, gán luôn nó làm Max và Min tạm thời
        if i == 1:
            max_invoice = current_invoice
            min_invoice = current_invoice
        else:
            # Chức năng 3: So sánh để tìm giá trị lớn nhất (Max)
            if current_invoice > max_invoice:
                max_invoice = current_invoice
                
            # Chức năng 3: So sánh để tìm giá trị nhỏ nhất (Min)
            if current_invoice < min_invoice:
                min_invoice = current_invoice

    # --- IN KẾT QUẢ THỐNG KÊ CUỐI CA ---
    print("\n" + "="*40)
    print("--- KẾT QUẢ THỐNG KÊ DOANH SỐ ---")
    print(f"- Tổng số hóa đơn đã xử lý: {num_invoices}")
    print(f"- Giá trị hóa đơn CAO NHẤT (Max): {max_invoice} VND")
    print(f"- Giá trị hóa đơn THẤP NHẤT (Min): {min_invoice} VND")
    print("="*40)