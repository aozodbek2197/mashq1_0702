# 1-mashq
son = input("Son kiriting: ")

try:
    son = int(son)
    print("Son:", son)
except:
    print("Xato kiritildi")

# 2-mashq
a = 10
b = int(input("Bo‘luvchini kiriting: "))

try:
    print(a / b)
except:
    print("Nolga bo‘lish mumkin emas")

# 3-mashq
royxat = [1, 2, 3]

try:
    print(royxat[5])
except:
    print("Bunday indeks yo‘q")

# 4-mashq
try:
    f = open("test.txt")
except:
    print("Fayl topilmadi")

# 5-mashq
try:
    a = int(input())
    b = int(input())
    print(a / b)
except:
    print("Xatolik yuz berdi")
