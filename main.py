# 1-m
harorat = int(input("Haroratni kirit: "))

if harorat >= 30:
    print("juda issiq, uyda qoling")
elif 20 <= harorat < 30:
    print("Havo yaxshi, sayr qiling")
elif 10 < harorat < 20:
    print("Havo salqin, ko'ylak kiying")
elif harorat < 0:
    print("havo sovuq, ehtiyot bo'ling")
# 2-m
ov = input("Ovqat turini tanlang: ")
if ov == "pizza":
    print("50-ming")
elif ov == "burger":
    print(f"30-ming")
elif ov == "salat":
    print(f"20-ming")
else:
    print("Bizda bunday narsa yo'q")
# 3-m
ma = int(input("Yosh kirit: "))
if ma >= 18:
    print("Sizga 50% chegirma bor")
elif 18< ma <= 60:
    print("Sizga chegirma yo'q, narxi: 100ming")
# 4-m
a = input("Chiroq rangini kirit: ")
if a == "qizil":
    print("To'xtang!")
elif a == "sariq":
    print("Tayorlang")
elif a == "yashil":
    print("Yuring!")
# 5-m
d = int(input("internet tezligini Mbps da kirit: "))
if d <= 100:
    print("Ajoyib")
elif 50 <= d < 100:
    print("yaxshi lekin yaxshilash mumkin")
elif 10 < d < 50:
    print("tezlik pas , pravayder bilan bog'laning")
# 6-m
s = int(input("Imtihon ball (0, 100)oralig'ida kirit: "))
if s >= 90:
    print("A'lo")
elif 75 <= s <= 89:
    print("Yaxshi")
elif 50 <= s <= 74:
    print("Qoniqarli")
elif s < 50:
    print("Yiqildingiz")
# 7-m
f = int(input("Xarid summasini kirit: "))

if f <= 1000000:
    print(f"20%-Chegirma")
elif 500000 <= f < 100000:
    print(f"105-Chegirma")
elif 10000<= f < 50000:
    print(f"5%-Chegirma")
elif f < 1000:
    print("Chegirma yo'q")
# 8-m
c = int(input("Soatni kirit: "))
if 6 <= c <= 12:
    print("Ertalab, Choy iching")
elif 12 < c <= 18:
    print("Tushlik vaqti")
elif 18 < c <= 23:
    print(f"Kechki payt, dam oling uxlang")
elif c < 6:
    print("Uxla...")
# 9-m
n = int(input("Bataraeya zaryatini kirit: "))
if n >= 80:
    print("Yaxshi")
elif 50 <= n < 80:
    print("Batareya o'rtacha, ehtiyot bo'l")
elif 20 < n < 50:
    print("Batareya kam, zaryata qo'y")
elif 10 < n < 20:
    print("Batareya juda kam,tezroq zaryata qo'y")
# 10-m
t = int(input("Yo'l uzunlikini kirit: "))
if t <= 2:
    print("piyoda yur")
elif 2 < t <= 10:
    print("Valisapeda yur")
elif 10 < t <= 50:
    print("Avtobusda yur")
elif t > 50:
    print("Mashida or Pyezda yur")
# 11-m
x = input("Kayfiyatingni kirit: ")

if x == "Xursand":
    print("Komedia ko'r")
elif x == "Xafa":
    print("Drama yoki romantika ko'r")
elif x == "Zerikkan":
    print("Fantastika yoki jangari film ko'r,  Anime ko'r")
# 12-m
h = int(input("Sarflangan elektr energiyasini kirit: "))

if h <= 100:
    print("To'lov: 20,000 so'm")
elif 100 < h <= 300:
    print("To'lov: 50,000 so'm")
elif 300 < h <= 500:
    print("To'lov: 100,000 so'm")
elif h >= 500:
    print("To'lov: 200,000 so'm")
