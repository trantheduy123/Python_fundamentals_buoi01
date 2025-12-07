'''
Viết chương trình tính lãi suất ngân hàng:
- Lãi suất một năm, số tiền gửi và số tháng gửi được nhập vào từ bàn phím. Viết chương trình tính tiền lãi và tính tổng số tiền nhận được sau khi hết thời hạn gửi tiền:
- Tiền lãi = (Số tiền gửi * Số tháng) * (Lãi suất năm/12)
- Tổng số tiền = Số tiền gửi + Tiền lãi

'''
 
so_tien=int(input("nhap so tien gui :"))
so_thang=int(input("nhap so thang gui:"))
ls_nam=float(input("nhap so lai xuat 1 nam:"))
ls_thang=(ls_nam/100/12)
tien_lai=int(so_tien*so_thang*ls_thang)
print('Tien lai: {:,}'.format(tien_lai))
print('Tong so tien: {:,}+{:,}= {:,}'.format(so_tien,tien_lai,so_tien+tien_lai))
