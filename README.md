# ABRA Eğitimleri 2025

ABRA eğitimleri kapsamında yaptığım Python projeleri.

| Klasör | Konu |
|---|---|
| 01-kume-islemleri | JSON'dan iki liste okuyup birleşim, kesişim ve fark alma |
| 02-siralama-algoritmalari | Bubble sort ve selection sort karşılaştırması |
| 03-zmq-kutuphane | ZeroMQ ile istemci-sunucu kütüphane sistemi |
| 04-ucus-verisi-gorsellestirme | Flask sunucu + PyQt5 arayüz ile İHA uçuş rotasını 3D çizme |

## Kurulum

```
pip install -r requirements.txt
```

## Çalıştırma

**01 ve 02:** direkt çalıştırılır, sonuçlar aynı klasördeki dosyaya yazılır.

```
python 01-kume-islemleri/Program.py
python 02-siralama-algoritmalari/Program.py
```

**03:** önce sunucu, sonra ayrı bir terminalde istemci açılır.

```
python 03-zmq-kutuphane/sunucu.py
python 03-zmq-kutuphane/istemci.py
```

**04:** önce sunucu, sonra arayüz açılır. Arayüzde takım numarasını girip sorgula'ya basınca rota çizilir.

```
python 04-ucus-verisi-gorsellestirme/sunucu.py
python 04-ucus-verisi-gorsellestirme/istemci.py
```
