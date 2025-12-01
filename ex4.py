x, y, n = map(int, input().split())

xkop = (x * 100 + y) * n

rub = xkop // 100
kop = xkop % 100

print(f"{rub} руб. {kop} коп.")