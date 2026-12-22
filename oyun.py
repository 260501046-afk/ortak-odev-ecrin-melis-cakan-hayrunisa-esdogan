puan1 = 0
puan2 = 0

yazi = input("Oyuncu 2, gizli bir sayı yaz: ")
while not yazi.isdigit():
    yazi = input("Lütfen bir sayı gir: ")
sayi = int(yazi)

for i in range(30):
    print()

yazi = input("Oyuncu 1, tahmin et: ")
while not yazi.isdigit():
    yazi = input("Lütfen bir sayı gir: ")
tahmin = int(yazi)
deneme = 1

while tahmin != sayi:
    if tahmin < sayi:
        print("Daha büyük")
    else:
        print("Daha küçük")
    yazi = input("Tekrar dene: ")
    while not yazi.isdigit():
        yazi = input("Lütfen bir sayı gir: ")
    tahmin = int(yazi)
    deneme = deneme + 1

print("Doğru! Deneme sayısı:", deneme)
if deneme <= 5:
    puan1 = puan1 + 1
for i in range(1, 4):
    print("Oyuncu 2:", i, "x 5 kaç?")
    yazi = input()
    while not yazi.isdigit():
        yazi = input("Lütfen bir sayı gir: ")
    cevap = int(yazi)
    if cevap == i * 5:
        print("Doğru")
        puan2 = puan2 + 1
    else:
        print("Yanlış")

for i in range(1, 4):
    print("Oyuncu 1:", i, "x 7 kaç?")
    yazi = input()
    while not yazi.isdigit():
        yazi = input("Lütfen bir sayı gir: ")
    cevap = int(yazi)
    if cevap == i * 7:
        print("Doğru")
        puan1 = puan1 + 1
    else:
        print("Yanlış")
