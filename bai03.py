'''
Viết chương trình tính tiền mua hàng.
- Tên hàng:
- Số lượng:
- Đơn giá:
- Thành tiền = số lượng * đơn giá
'''
# method 1
ten_hang =input(("nhap ten hang : "))
so_luong=float(input("nhap so luong"))
don_gia=float(input("nhap don gia"))
print(f'{so_luong}* {don_gia}')
print('Thanh tien : {} * {:,} = {:,}'.format(so_luong,don_gia,so_luong*don_gia))
