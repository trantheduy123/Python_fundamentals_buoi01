# chuong trinh tong hieu tich thuong cua 2 so
num_01=float(input(" input value number 1: "))
num_02=float(input(" input value number 2: "))


# method 1
print("tong +:", num_01+num_02)
print("hieu -:", num_01-num_02)
print("tich *:",num_01*num_02)
print("thuong /:",num_01/num_02)

#method 2

print("thuong /:,%.1f"%(num_01/num_02))

#method 3
print(f'{num_01}+{num_02}={num_01+num_02}')
print(f'{num_01}-{num_02}={num_01-num_02}')
print(f'{num_01}*{num_02}={num_01*num_02}')
print(f'{num_01}/{num_02}= %.1f'%(num_01/num_02))