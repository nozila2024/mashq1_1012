#1-misol
n = int(input())

if n % 2 == 0:
    if n > 0:
        print("Juft musbat")
    else:
        print("Juft manfiy yoki 0")
else:
    if n > 0:
        print("Toq musbat")
    else:
        print("Toq manfiy")

#2-misol
a = int(input())
b = int(input())
c = int(input())

if a >= b and a >= c:
    print("Eng katta:", a)
elif b >= a and b >= c:
    print("Eng katta:", b)
else:
    print("Eng katta:", c)

#3-misol
oy = int(input())

if oy == 12 or oy == 1 or oy == 2:
    print("Qish")
elif 3 <= oy <= 5:
    print("Bahor")
elif 6 <= oy <= 8:
    print("Yoz")
elif 9 <= oy <= 11:
    print("Kuz")
else:
    print("Xato oy raqami!")

#4-misol
a = int(input())
b = int(input())
c = int(input())

if a + b > c and a + c > b and b + c > a:   # uchburchak sharti
    if a == b == c:
        print("Teng tomonli")
    elif a == b or b == c or a == c:
        print("Teng yonli")
    else:
        print("Turli tomonli")
else:
    print("Uchburchak bo'la olmaydi")
#5-misol
a = int(input())
b = int(input())

diff = abs(a - b)

if diff > 10:
    print("Katta farq:", diff)
else:
    print("Kichik farq:", diff)
