print ("____Hệ thống gửi emai thưởng tết _______")

#Vòng lặp chạy đúng 3 lần cho 3 nhân viên 
for employee_number in range (1,4) :
    print (f"Đang xử lí nhân viên số {employee_number}")
    working_day =int(input("Nhập vào số ngày công trong tháng : "))
    if working_day < 0:
        print("số ngày phải dương ")
    elif working_day == 0 :
        print("CẢNH BÁO : Nhân viên nghỉ cả tháng .Không xét duyệt khen thưởng !")
    else :
        bonus_amount = working_day * 200000
        print(f"Đã gửi Email : Chúc mừng bạn nhận được {bonus_amount} VNĐ tiền thưởng \n")
    
print("Đã xử lí xong tất cả nhân viên  !")

