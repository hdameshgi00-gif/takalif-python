# مقایسه دو عدد و نمایش عدد بزرگ‌تر
num1 = float(input("عدد اول را وارد کنید: "))
num2 = float(input("عدد دوم را وارد کنید: "))

if num1 > num2:
    print("عدد بزرگ‌تر:", num1)
elif num2 > num1:
    print("عدد بزرگ‌تر:", num2)
else:
    print("دو عدد برابر هستند.")
