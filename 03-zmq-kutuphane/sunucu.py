import zmq
import json
import os

KLASOR = os.path.dirname(os.path.abspath(__file__))
DOSYA = os.path.join(KLASOR, "kitaplar.json")

def kitaplari_yukle():
    if not os.path.exists(DOSYA):
        return []

    with open(DOSYA, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def kitaplari_kaydet(liste):
    with open(DOSYA, "w", encoding="utf-8") as file:
        json.dump(liste, file, ensure_ascii=False, indent=4)


def sunucuyu_baslat():
    yonetici = zmq.Context()
    socket = yonetici.socket(zmq.REP)
    socket.bind("tcp://*:5555") 

    print("Sunucu çalışıyor, istek bekleniyor...")

    while True:
        mesaj = socket.recv_json()
        print(f"Gelen İstek: {mesaj}")

        yapilacak_islem = mesaj["islem"]
        cevap ={}

        if yapilacak_islem == "ekle":
            kitaplar = kitaplari_yukle()
            yeni_kitap = {
                "ad": mesaj["ad"],
                "yazar": mesaj["yazar"],
                "durum": "Rafta"
            }
            kitaplar.append(yeni_kitap)
            kitaplari_kaydet(kitaplar)

            cevap = {"durum": "Başarılı", "mesaj": "Kitap eklendi."}

        elif yapilacak_islem == "ara":
            kitaplar = kitaplari_yukle()
            aranan = mesaj["ad"].lower()
            bulunan = None
            
            for kitap in kitaplar:
                if kitap["ad"].lower() == aranan:
                    bulunan = kitap
                    break

            if bulunan:
                cevap = {"durum": "Bulundu", "veri": bulunan}
            else:
                cevap = {"durum": "Hata", "mesaj": "Kitap bulunamadı."}

        elif yapilacak_islem == "odunc":
            kitaplar = kitaplari_yukle()
            aranan = mesaj["ad"].lower()
            islem_yapildi = False

            for kitap in kitaplar:
                if kitap["ad"].lower() == aranan:
                    if kitap["durum"] == "Rafta":
                        kitap["durum"] = "Ödünç Verildi"
                        islem_yapildi = True
                        cevap = {"durum": "Başarılı", "mesaj": "Keyifli okumalar!"}
                    else:
                        cevap = {"durum": "Hata", "mesaj": "Kitap zaten başkasında!"}
                    break
            
            if islem_yapildi:
                kitaplari_kaydet(kitaplar)
            elif "durum" not in cevap:
                 cevap = {"durum": "Hata", "mesaj": "Böyle bir kitap yok."}

        elif yapilacak_islem == "iade":
            kitaplar = kitaplari_yukle()
            aranan = mesaj["ad"].lower()
            islem_yapildi = False

            for kitap in kitaplar:
                if kitap["ad"].lower() == aranan:
                    if kitap["durum"] == "Ödünç Verildi":
                        kitap["durum"] = "Rafta"
                        islem_yapildi = True
                        cevap = {"durum": "Başarılı", "mesaj": "Kitap iade alındı."}
                    else:
                        cevap = {"durum": "Hata", "mesaj": "Bu kitap zaten kütüphanede (Rafta)!"}
                    break
            
            if islem_yapildi:
                kitaplari_kaydet(kitaplar)
            elif "durum" not in cevap:
                 cevap = {"durum": "Hata", "mesaj": "Kütüphanemizde böyle bir kitap yok."}

        else:
            cevap ={"mesaj":"bilinmeyen işlem"}

        socket.send_json(cevap)

if __name__ == "__main__":
    sunucuyu_baslat()