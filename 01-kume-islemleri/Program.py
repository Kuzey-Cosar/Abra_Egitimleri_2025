import json
from datetime import datetime
import os

KLASOR = os.path.dirname(os.path.abspath(__file__))


def dosya_oku_ve_cevir():
    with open(os.path.join(KLASOR, "Sayilar.json"),"r",encoding="utf-8")as file:
        sayi = json.load(file)

    kume1 = set(sayi["liste1"])
    kume2 = set(sayi["liste2"])
    return kume1, kume2


def birlesim_yap(kume1, kume2):
    baslangic = datetime.now()
    birlesim = kume1.union(kume2)
    bitis = datetime.now()

    gecensure = (bitis - baslangic).total_seconds()
    return {"sonuc" : list(birlesim) , "sure" : gecensure}

def kesisim_yap(kume1, kume2):
    baslangic = datetime.now()
    kesisim = kume1.intersection(kume2)
    bitis = datetime.now()

    gecensure = (bitis - baslangic).total_seconds()
    return {"sonuc" : list(kesisim) , "sure" : gecensure}

def fark_yap(kume1, kume2):
    baslangic = datetime.now()
    fark = kume1.difference(kume2)
    bitis = datetime.now()

    gecensure = (bitis - baslangic).total_seconds()
    return {"sonuc" : list(fark) , "sure" : gecensure}

def kaydet(sonuc_json,veriler):
    with open(sonuc_json,"w",encoding="utf_8")as file:
        json.dump(veriler, file, indent=4)


def baslat():
    kume1 , kume2 = dosya_oku_ve_cevir()
    tum_sonuclar = {}

    tum_sonuclar["birlesim_sonucu"] = birlesim_yap(kume1, kume2)
    tum_sonuclar["kesisim_sonucu"] = kesisim_yap(kume1, kume2)
    tum_sonuclar["fark_sonucu"] = fark_yap(kume1, kume2)

    kaydet(os.path.join(KLASOR, "sonuclar.json"), tum_sonuclar)

baslat() 