#m02u02L05
date = input("Doğum tarihinizi girin (şu formatta: YYYYMMDD veya YYYYDDMM, 8 basamaklı): ")

# if-else dalını buraya yazın.
if len(date) != 8 or not date.isdigit():
    print("Geçersiz tarih formatı! Lütfen 8 basamaklı sadece rakam girin.")
else:
    # Tarihte birden fazla rakam varsa
    while len(date) > 1:
        toplam = 0
        # tüm rakamların toplamını hesapla
        for rakam in date:
            toplam = toplam + int(rakam)
        # ve string içinde sakla.
        date = str(toplam)

print(" Yaşam Rakamınız: " + date)
