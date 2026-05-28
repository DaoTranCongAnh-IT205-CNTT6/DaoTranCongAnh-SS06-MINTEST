while True:
    item_name = input("Nhập vào tên sản phẩm: ")
    item_quantity = int(input("Nhập vào số lượng sản phẩm: "))

    print(f"số lượng tồn kho là: {item_quantity}")
    item_export = int(input("nhập số lượng muốn xuất: "))

    if(item_export < 0):
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif(item_export > item_quantity):
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else: 
        item_left = item_quantity - item_export
        print("=> Xuất kho thành công!")
        print("Số lượng còn lại là: ",item_left)
        break
    