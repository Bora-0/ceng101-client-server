Muhammet Bora Altınışık
250444006

Çalıştırma Adımları
1. İlk terminalde python server.py kodu ile sunucu başlatılır.
2. İkinci terminalde python client.py kodu ile istemci başlatılır
3. İstemciden istenen 2 sayı girilir ve sunucudan gelen toplam görülür.

Sorular
1.
- bind: Sunucuyu belirli bir IP adresi ve port numarasına bağlar.
- listen: Suncuyuyu dinleme moduna geçirir.
- accept: İstemciden gelen bağlantı isteğini kabul eder.

2.
Sunucu kapalıyken bağlanmaya çalıştığımız zaman " ConnectionRefusedError " hatasını verdi.

3.
Sonradan gelen istemci sunucuya bağlandı fakat sunucudan cevap alamadı çünkü sunucu ilk istemci ile ilgileniyor.