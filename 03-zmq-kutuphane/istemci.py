import zmq

def menu():
    yonetici = zmq.Context()
    socket = yonetici.socket(zmq.REQ)
    socket.connect("tcp://localhost:5555")

    while True:
        print("\n1. Kitap Ekle")
        print("2. Kitap Ara")
        print("3. Kitap Odunç Al")
        print("4. Kitap Iade Et")
        print("q. Cikis")
        
        secim = input("Seciminiz: ")

        istek_paketi = {}

        if secim == "q":
            print("Cikis yapiliyor...")
            break

        elif secim == "1":
            ad = input("Kitap adi: ")
            yazar = input("Kitabin yazari= ")
            istek_paketi = {"islem": "ekle", "ad": ad, "yazar": yazar}

        elif secim == "2":
            ad = input("Aranacak Kitap Adi: ")
            istek_paketi = {"islem": "ara", "ad": ad}

        elif secim == "3":
            ad = input("Odunc Alinacak Kitap Adi: ")
            istek_paketi = {"islem": "odunc", "ad": ad}

        elif secim == "4":
            ad = input("Iade Edilecek Kitap Adi: ")
            istek_paketi = {"islem":"iade","ad":ad}

        else:
            print("Yanlis secim!")
            continue

        try:
            print("Sunucuya bağlaniliyor...")
            socket.send_json(istek_paketi)

            cevap = socket.recv_json()

            if cevap.get("durum") == "Başarılı":
                print(f"Sonuc: {cevap['mesaj']}")

            elif cevap.get("durum") == "Bulundu":
                print(f"Kitap: {cevap['veri']}")

            else:
                print(f"Hata: {cevap.get('mesaj', 'Bilinmeyen hata')}")

        except Exception as e:
            print("Sunucu ile iletişim hatasi:", e)
            break

if __name__ == "__main__":
    menu()