import time
import math

print("Uygulama konteyneri başlatıldı...")

while True:
    print("Yoğun çalışma başladı: CPU ve bellek kullanımı artıyor.")

    bellek = [i for i in range(1000000)]

    sonuc = 0
    for i in range(1, 300000):
        sonuc += math.sqrt(i)

    time.sleep(2)

    print("Bekleme başladı: CPU ve bellek kullanımı azalıyor.")

    del bellek
    time.sleep(5)
