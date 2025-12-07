#chuong trinh tinh chu vi va dien tich hinhchu nhat
dai=float(input(" input value chieu dai: "))
rong=float(input(" input value chieu rong: "))

# method 1 chu vi dien dich
print("chu vi = (dai+rong)x2:",(dai+rong)*2)
print("dien tich = (daixrong):",(dai*rong))


# method 2 chu vi dien dich
print("chu vi :,%.3f"%((dai+rong)*2))
print("dien tich :,%.2f"%(dai*rong))

# method 3 chu vi dien dich
print(f'({dai}+{rong}) x 2={(dai+rong)*2}')
print(f'{dai}x{rong}={dai*rong}')