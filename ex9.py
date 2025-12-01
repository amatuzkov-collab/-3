ATT = float(input())
COMP = float(input())
YDS = float(input())
TD = float(input())
INT = float(input())

a = ((COMP / ATT) - 0.3) * 5
b = ((YDS / ATT) - 3) * 0.25
c = (TD / ATT) * 20
d = 2.375 - (INT / ATT) * 25

rating = (a + b + c + d) * 100 / 6

print(round(rating, 1))
