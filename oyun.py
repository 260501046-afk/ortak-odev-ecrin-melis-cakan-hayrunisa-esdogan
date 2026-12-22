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
