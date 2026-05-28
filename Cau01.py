quantity = int(input("Nhập vào số lượng tồn kho: "))
if(quantity >= 50 ):
    print("Tình trạng: Hàng đầy kho")
elif (10 <= quantity >= 50):
    print("Tình trạng: Mức an toàn")
else:
    print("Sắp hết hàng, cần báo cáo nhập thêm")