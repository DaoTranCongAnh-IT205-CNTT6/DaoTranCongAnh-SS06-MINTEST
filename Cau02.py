total_error = 0
while True:
    plush_error = int(input("Nhập vào số hàng lỗi: "))

    if plush_error == -1:
        print("Chương trình hiểu là đã thống kê xong")
        break
    else: 
        total_error += plush_error
        continue

print("tổng số hàng lỗi là: ",total_error)

