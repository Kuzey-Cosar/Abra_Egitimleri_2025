import time
import os

KLASOR = os.path.dirname(os.path.abspath(__file__))

def dosya_oku():
    with open(os.path.join(KLASOR, "sayilar.txt"),"r",encoding="utf-8")as file:
        liste = file.read()

    sayi_listesi = [int(x.strip()) for x in liste.split(",")]
    return sayi_listesi


def bubble_sort(gelen_liste):
    mylist = gelen_liste.copy()
    adim_sayisi = 0
    n = len(mylist)

    baslangic = time.time()
    
    for i in range(n-1):
        for j in range(n-1-i):
            adim_sayisi +=1
            if mylist[j] > mylist[j+1]:
                mylist[j], mylist[j+1] = mylist[j+1], mylist[j]

    bitis = time.time()

    gecensure = bitis - baslangic
    return mylist , adim_sayisi , gecensure


def selection_sort(gelen_liste):
    mylist= gelen_liste.copy()
    adim_sayisi = 0
    n = len(mylist)
    
    baslangic = time.time()
    
    for i in range(n-1):
        min_index = i
        for j in range(i+1, n):
            adim_sayisi +=1
            if mylist[j] < mylist[min_index]:
                min_index = j

        if min_index != i:
            mylist[i], mylist[min_index] = mylist[min_index], mylist[i]
    
    bitis = time.time()

    gecensure = bitis - baslangic
    return mylist, adim_sayisi, gecensure


    
def baslat():
    asil_liste = dosya_oku()
    sonuc_b_liste, adim_b , sure_b = bubble_sort(asil_liste)
    sonuc_s_liste, adim_s , sure_s = selection_sort(asil_liste)

    kaydet = f"""
İşleme alınan asıl liste = {asil_liste}\n

Bubblesort işlemi sonucu oluşan liste = {sonuc_b_liste}
Adım sayısı = {adim_b}
Geçen süre = {sure_b:.6f} saniye\n

Selectionsort işlemi sonucu oluşan listeler = {sonuc_s_liste}
Adım sayısı = {adim_s}
Geçen süre = {sure_s:.6f} saniye

"""

    with open(os.path.join(KLASOR, "Sonuclar.txt"),"w",encoding="utf-8")as file:
        file.write(kaydet)


baslat()