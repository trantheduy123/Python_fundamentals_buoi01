'''
Alice, Bob và Carol đã đồng ý gộp kẹo Halloween của họ lại và chia đều cho nhau.  tong so keo 
Vì tình bạn của họ, bất kỳ viên kẹo nào còn dư lại sẽ bị đập vỡ. so keo du 
Ví dụ, nếu họ gộp lại được 91 viên kẹo, mỗi người sẽ được 30 viên và đập 1 viên (kẹo dư). so keo nguyen
'''
'''
# cach 1
so_keo_Alice=int(input("nhap so keo cua Alice"))
so_keo_bob=int(input("nhap so keo cua Bob"))
so_keo_carol=int(input("nhap so keo cua carol"))
tong_so_keo=so_keo_Alice+so_keo_bob+so_keo_carol
so_keo_du=tong_so_keo%3
so_keo_nguyen=tong_so_keo/3
print('so keo du la: ', so_keo_du)
print('so keo nguyen la: ', so_keo_nguyen)
print('tong so keo la: ', tong_so_keo)



'''

# cach 2
alice,bob,carol=eval(input('nhap so keo cua 3 dua tre'))
tong=alice+bob+carol
print('so keo can huy',tong%3)
print('so keo moi nguoi nhan duoc',tong//3)