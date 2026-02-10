import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv("veri_seti.csv")
yas_toplam=0
yas_sayac=0
yeni_yas_listesi=[]
yas_ortadeger=0
yas_orta=0
id_listesi = df["ID"].tolist()
yas_listesi = df["Yaş"].tolist()
maas_listesi = df["Maaş"].tolist()
calisma_suresi_listesi= df["Çalışma Süresi"].tolist()

for i in range(len(yas_listesi)):  
    minimum = i  
    
    for j in range(i + 1, len(yas_listesi)):  
        if yas_listesi[j] < yas_listesi[minimum]:  
            minimum = j  

    gecici = yas_listesi[minimum]
    yas_listesi[minimum] = yas_listesi[i]
    yas_listesi[i] = gecici

yas_Q1 = np.percentile(yas_listesi, 25)
yas_Q3 = np.percentile(yas_listesi, 75)
yas_IQR = yas_Q3 - yas_Q1
yas_alt_sinir = yas_Q1 - 1.5 * yas_IQR
yas_ust_sinir = yas_Q3 + 1.5 * yas_IQR

yas_aykiri_degerler = [x for x in yas_listesi if x < yas_alt_sinir or x > yas_ust_sinir]

plt.boxplot(yas_listesi)
plt.title("Yaş Listesi Boxplot")
plt.show()
if yas_alt_sinir<yas_listesi[0]:
    yas_alt_sinir=yas_listesi[0]
    print("Alt sınır:", yas_listesi[0])
else:print("Alt sınır:", yas_alt_sinir)    

print("Üst sınır:", yas_ust_sinir)
print("Aykırı değerler:", yas_aykiri_degerler)
for a in yas_listesi:
    if a>yas_ust_sinir or a<yas_alt_sinir:
        yas_sayac+=1   
    else:
        yas_toplam+=a
        yeni_yas_listesi.append(a)  
print("Aykırı değerler hariç ortalama yaş = " , yas_toplam/(len(yeni_yas_listesi)))


if len(yeni_yas_listesi)%2==0:
    yas_orta=len(yeni_yas_listesi)//2
    yas_ortadeger=(yeni_yas_listesi[yas_orta]+yeni_yas_listesi[yas_orta+1])/2
    print("Yas listeinin medyanı = ",yas_ortadeger)
else:
     yas_orta=len(yeni_yas_listesi)//2+1
     yas_ortadeger=yeni_yas_listesi[yas_orta]
     print("Yas listeinin medyanı = ",yas_ortadeger)
yas_max_tekrar = 1
tekrar_sayaci = 1
yas_En_cok_tekrar_edenler = []
    
for i in range(1, len(yeni_yas_listesi)):
    if yeni_yas_listesi[i] == yeni_yas_listesi[i - 1]:
            tekrar_sayaci += 1
    else:
            tekrar_sayaci = 1

    if tekrar_sayaci > yas_max_tekrar:
            yas_max_tekrar = tekrar_sayaci
            yas_En_cok_tekrar_edenler = [yeni_yas_listesi[i]]
    elif tekrar_sayaci == yas_max_tekrar and yas_max_tekrar > 1:
            yas_En_cok_tekrar_edenler.append(yeni_yas_listesi[i])

if yas_max_tekrar == 1:
    print("Bu dizinin modu yok.")
else:
    print("Dizinin modu: " , yas_En_cok_tekrar_edenler , "(Tekrar sayısı: " , yas_max_tekrar , "kez)")
    
yas_min_deger=yeni_yas_listesi[0]
yas_max_deger=yeni_yas_listesi[0]
for b in yeni_yas_listesi:
    if b>yas_max_deger:
        yas_max_deger=b
    elif b<yas_min_deger:
        yas_min_deger=b

yas_degisim_araligi=yas_max_deger-yas_min_deger
print("yaş değerinin değişim aralığı = " , yas_degisim_araligi)

yas_ortalamasi=yas_toplam/len(yeni_yas_listesi)
yas_sapma=0
yas_sapma_toplami=0
for c in yeni_yas_listesi:
    yas_sapma=c-yas_ortalamasi
    if yas_sapma<0:
        yas_sapma=yas_sapma*-1
    yas_sapma_toplami+=yas_sapma
print("Yaş listesinin ortalama mutlak sapması = " ,(yas_sapma_toplami/len(yeni_yas_listesi)))

yas_sapma_karesi=0
yas_sapma_karesi_toplam=0
yas_varyans=0
for d in yeni_yas_listesi:
    yas_sapma=d-yas_ortalamasi
    yas_sapma_karesi=yas_sapma*yas_sapma
    yas_sapma_karesi_toplam+=yas_sapma_karesi
yas_varyans=yas_sapma_karesi_toplam/len(yeni_yas_listesi)
print("Yaş değerinin varyansı = " , yas_varyans)
yas_standart_sapma=yas_varyans**0.5
print("Yaş değerinin standart sapması = " , yas_standart_sapma)
yas_degisim_katsayisi=yas_standart_sapma/yas_ortalamasi
print("Yaş değerinin değişim katsayısı = " , yas_degisim_katsayisi)
print("Yaş değerinin çeyrekler açıklığı = " , yas_IQR)

print("\n\n\n\n")
maas_toplam=0
maas_sayac=0
yeni_maas_listesi=[]
maas_ortadeger=0
maas_orta=0

for i in range(len(maas_listesi)):  
    minimum = i  
    
    for j in range(i + 1, len(maas_listesi)):  
        if maas_listesi[j] < maas_listesi[minimum]:  
            minimum = j  

    gecici = maas_listesi[minimum]
    maas_listesi[minimum] = maas_listesi[i]
    maas_listesi[i] = gecici

maas_Q1 = np.percentile(maas_listesi, 25)
maas_Q3 = np.percentile(maas_listesi, 75)
maas_IQR = maas_Q3 - maas_Q1
maas_alt_sinir = maas_Q1 - 1.5 * maas_IQR
maas_ust_sinir = maas_Q3 + 1.5 * maas_IQR

maas_aykiri_degerler = [x for x in maas_listesi if x < maas_alt_sinir or x > maas_ust_sinir]

plt.boxplot(maas_listesi)
plt.title("Maaş Listesi Boxplot")
plt.show()
if maas_alt_sinir<maas_listesi[0]:
    print("Alt sınır:", maas_listesi[0])
else:print("Alt sınır:", maas_alt_sinir)    

print("Üst sınır:", maas_ust_sinir)
print("Aykırı değerler:", maas_aykiri_degerler)
for a in maas_listesi:
    if a>maas_ust_sinir or a<maas_alt_sinir:
        maas_sayac+=1   
    else:
        maas_toplam+=a
        yeni_maas_listesi.append(a)  
print("Aykırı değerler hariç ortalama maaş = " , maas_toplam/(len(yeni_maas_listesi)))


if len(yeni_maas_listesi)%2==0:
    maas_orta=len(yeni_maas_listesi)//2
    maas_ortadeger=(yeni_maas_listesi[maas_orta]+yeni_maas_listesi[maas_orta+1])/2
    print("Maaş listeinin medyanı = ",maas_ortadeger)
else:
     maas_orta=len(yeni_maas_listesi)//2+1
     maas_ortadeger=yeni_maas_listesi[maas_orta]
     print("Yas listeinin medyanı = ",maas_ortadeger)
maas_max_tekrar = 1
tekrar_sayaci = 1
maas_En_cok_tekrar_edenler = []
    
for i in range(1, len(yeni_maas_listesi)):
    if yeni_maas_listesi[i] == yeni_maas_listesi[i - 1]:
            tekrar_sayaci += 1
    else:
            tekrar_sayaci = 1

    if tekrar_sayaci > maas_max_tekrar:
            maas_max_tekrar = tekrar_sayaci
            maas_En_cok_tekrar_edenler = [yeni_maas_listesi[i]]
    elif tekrar_sayaci == maas_max_tekrar and maas_max_tekrar > 1:
            maas_En_cok_tekrar_edenler.append(yeni_maas_listesi[i])

if maas_max_tekrar == 1:
    print("Bu dizinin modu yok.")
else:
    print("Dizinin modu: " , maas_En_cok_tekrar_edenler , "(Tekrar sayısı: " , maas_max_tekrar , "kez)")
    
maas_min_deger=yeni_maas_listesi[0]
maas_max_deger=yeni_maas_listesi[0]
for b in yeni_maas_listesi:
    if b>maas_max_deger:
        maas_max_deger=b
    elif b<maas_min_deger:
        maas_min_deger=b

maas_degisim_araligi=maas_max_deger-maas_min_deger
print("Maaş değerinin değişim aralığı = " , maas_degisim_araligi)

maas_ortalamasi=maas_toplam/len(yeni_maas_listesi)
maas_sapma=0
maas_sapma_toplami=0
for c in yeni_maas_listesi:
    maas_sapma=c-maas_ortalamasi
    if maas_sapma<0:
        maas_sapma=maas_sapma*-1
    maas_sapma_toplami+=maas_sapma
print("Maaş listesinin ortalama mutlak sapması = " ,(maas_sapma_toplami/len(yeni_maas_listesi)))

maas_sapma_karesi=0
maas_sapma_karesi_toplam=0
maas_varyans=0
for d in yeni_maas_listesi:
    maas_sapma=d-maas_ortalamasi
    maas_sapma_karesi=maas_sapma*maas_sapma
    maas_sapma_karesi_toplam+=maas_sapma_karesi
maas_varyans=maas_sapma_karesi_toplam/len(yeni_maas_listesi)
print("Maaş değerinin varyansı = " , maas_varyans)
maas_standart_sapma=maas_varyans**0.5
print("Maaş değerinin standart sapması = " , maas_standart_sapma)
maas_degisim_katsayisi=maas_standart_sapma/maas_ortalamasi
print("Maaş değerinin değişim katsayısı = " , maas_degisim_katsayisi)
print("Maaş değerinin çeyrekler açıklığı = " , maas_IQR)


print("\n\n\n\n")

calisma_süresi_toplam = 0
calisma_süresi_sayac = 0
yeni_calisma_süresi_listesi = []
calisma_süresi_ortadeger = 0
calisma_süresi_orta = 0

for i in range(len(calisma_suresi_listesi)):  
    minimum = i  

    for j in range(i + 1, len(calisma_suresi_listesi)):  
        if calisma_suresi_listesi[j] < calisma_suresi_listesi[minimum]:  
            minimum = j  

    gecici = calisma_suresi_listesi[minimum]
    calisma_suresi_listesi[minimum] = calisma_suresi_listesi[i]
    calisma_suresi_listesi[i] = gecici

calisma_süresi_Q1 = np.percentile(calisma_suresi_listesi, 25)
calisma_süresi_Q3 = np.percentile(calisma_suresi_listesi, 75)
calisma_süresi_IQR = calisma_süresi_Q3 - calisma_süresi_Q1
calisma_süresi_alt_sinir = calisma_süresi_Q1 - 1.5 * calisma_süresi_IQR
calisma_süresi_ust_sinir = calisma_süresi_Q3 + 1.5 * calisma_süresi_IQR

calisma_süresi_aykiri_degerler = [x for x in calisma_suresi_listesi if x < calisma_süresi_alt_sinir or x > calisma_süresi_ust_sinir]

plt.boxplot(calisma_suresi_listesi)
plt.title("Çalışma Süresi Listesi Boxplot")
plt.show()
if calisma_süresi_alt_sinir < calisma_suresi_listesi[0]:
    print("Alt sınır:", calisma_suresi_listesi[0])
else:
    print("Alt sınır:", calisma_süresi_alt_sinir)

print("Üst sınır:", calisma_süresi_ust_sinir)
print("Aykırı değerler:", calisma_süresi_aykiri_degerler)
for a in calisma_suresi_listesi:
    if a > calisma_süresi_ust_sinir or a < calisma_süresi_alt_sinir:
        calisma_süresi_sayac += 1   
    else:
        calisma_süresi_toplam += a
        yeni_calisma_süresi_listesi.append(a)

print("Aykırı değerler hariç ortalama çalışma süresi = " , calisma_süresi_toplam / (len(yeni_calisma_süresi_listesi)))

if len(yeni_calisma_süresi_listesi) % 2 == 0:
    calisma_süresi_orta = len(yeni_calisma_süresi_listesi) // 2
    calisma_süresi_ortadeger = (yeni_calisma_süresi_listesi[calisma_süresi_orta] + yeni_calisma_süresi_listesi[calisma_süresi_orta + 1]) / 2
    print("Çalışma süresi listesinin medyanı = ", calisma_süresi_ortadeger)
else:
     calisma_süresi_orta=len(yeni_calisma_süresi_listesi)//2+1
     calisma_süresi_ortadeger=yeni_calisma_süresi_listesi[calisma_süresi_orta]
     print("Yas listeinin medyanı = ",calisma_süresi_ortadeger)
süre_max_tekrar = 1
tekrar_sayaci = 1
süre_En_cok_tekrar_edenler = []

for i in range(1, len(yeni_calisma_süresi_listesi)):
    if yeni_calisma_süresi_listesi[i] == yeni_calisma_süresi_listesi[i - 1]:
        tekrar_sayaci += 1
    else:
        tekrar_sayaci = 1

    if tekrar_sayaci > süre_max_tekrar:
        süre_max_tekrar = tekrar_sayaci
        süre_En_cok_tekrar_edenler = [yeni_calisma_süresi_listesi[i]]
    elif tekrar_sayaci == süre_max_tekrar and süre_max_tekrar > 1:
        süre_En_cok_tekrar_edenler.append(yeni_calisma_süresi_listesi[i])

if süre_max_tekrar == 1:
    print("Bu dizinin modu yok.")
else:
    print("Dizinin modu: ", süre_En_cok_tekrar_edenler, "(Tekrar sayısı: ", süre_max_tekrar, "kez)")

calisma_süresi_min_deger = yeni_calisma_süresi_listesi[0]
calisma_süresi_max_deger = yeni_calisma_süresi_listesi[0]
for b in yeni_calisma_süresi_listesi:
    if b > calisma_süresi_max_deger:
        calisma_süresi_max_deger = b
    elif b < calisma_süresi_min_deger:
        calisma_süresi_min_deger = b

calisma_süresi_degisim_araligi = calisma_süresi_max_deger - calisma_süresi_min_deger
print("Çalışma süresi değerinin değişim aralığı = ", calisma_süresi_degisim_araligi)

calisma_süresi_ortalamasi = calisma_süresi_toplam / len(yeni_calisma_süresi_listesi)
calisma_süresi_sapma = 0
calisma_süresi_sapma_toplami = 0
for c in yeni_calisma_süresi_listesi:
    calisma_süresi_sapma = c - calisma_süresi_ortalamasi
    if calisma_süresi_sapma < 0:
        calisma_süresi_sapma = calisma_süresi_sapma * -1
    calisma_süresi_sapma_toplami += calisma_süresi_sapma
print("Çalışma süresi listesinin ortalama mutlak sapması = ", (calisma_süresi_sapma_toplami / len(yeni_calisma_süresi_listesi)))

calisma_süresi_sapma_karesi = 0
calisma_süresi_sapma_karesi_toplam = 0
calisma_süresi_varyans = 0
for d in yeni_calisma_süresi_listesi:
    calisma_süresi_sapma = d - calisma_süresi_ortalamasi
    calisma_süresi_sapma_karesi = calisma_süresi_sapma * calisma_süresi_sapma
    calisma_süresi_sapma_karesi_toplam += calisma_süresi_sapma_karesi
calisma_süresi_varyans = calisma_süresi_sapma_karesi_toplam / len(yeni_calisma_süresi_listesi)
print("Çalışma süresi değerinin varyansı = ", calisma_süresi_varyans)
calisma_süresi_standart_sapma = calisma_süresi_varyans ** 0.5
print("Çalışma süresi değerinin standart sapması = ", calisma_süresi_standart_sapma)
calisma_süresi_degisim_katsayisi = calisma_süresi_standart_sapma / calisma_süresi_ortalamasi
print("Çalışma süresi değerinin değişim katsayısı = ", calisma_süresi_degisim_katsayisi)
print("Çalışma süresi değerinin çeyrekler açıklığı = ", calisma_süresi_IQR)

with open("C:\\Users\\beytu\\Desktop\\Sonuc.txt" , "w") as file:
    file.write("Yaş verileri : \n \n")
    file.write("Yaş değeri için  alt sınır = %.2f\n" % yas_alt_sinir)
    file.write("Yaş değeri için  üst sınır = %.2f\n" % yas_ust_sinir)
    file.write(f"Yaş değeri için aykırı değerler = {yas_aykiri_degerler}\n")
    file.write("Yaş değeri için Aykırı değerler hariç ortalama yaş = %.2f\n" % yas_ortalamasi)
    file.write("Yaş listesinin medyanı = %.2f\n" % yas_ortadeger)
    file.write(f"Yaş listesinin modu = {yas_En_cok_tekrar_edenler} (Tekrar sayısı : {yas_max_tekrar} )\n")
    file.write("Yaş değeri için Değişim Aralığı = %.2f\n" % yas_degisim_araligi)
    file.write("Yaş değerinin ortalama mutlak sapması= %.2f\n" % (yas_sapma_toplami/len(yeni_yas_listesi)))
    file.write("Yaş değerinin varyansı =  %.2f\n" % yas_varyans)
    file.write("Yaş değerinin standart sapması = %.2f\n" % yas_standart_sapma)
    file.write("Yaş değerinin Değişim katsayısı = %.2f\n" % yas_degisim_katsayisi)
    file.write("Yaş değerinin çeyrekler açıklığı = %.2f\n" % yas_IQR)
    
    file.write("\n\nMaaş verileri : \n \n")
    file.write("Maaş değeri için  alt sınır = %.2f\n" % maas_alt_sinir)
    file.write("Maaş değeri için  üst sınır = %.2f\n" % maas_ust_sinir)
    file.write(f"Maaş değeri için aykırı değerler = {maas_aykiri_degerler}\n")
    file.write("Maaş değeri için Aykırı değerler hariç ortalama maaş = %.2f\n" % maas_ortalamasi)
    file.write("Maaş listesinin medyanı = %.2f\n" % maas_ortadeger)
    file.write(f"Maaş listesinin modu = {maas_En_cok_tekrar_edenler} (Tekrar sayısı : {maas_max_tekrar} )\n")
    file.write("Maaş değeri için Değişim Aralığı = %.2f\n" % maas_degisim_araligi)
    file.write("Maaş değerinin ortalama mutlak sapması= %.2f\n" % (maas_sapma_toplami/len(yeni_maas_listesi)))
    file.write("Maaş değerinin varyansı =  %.2f\n" % maas_varyans)
    file.write("Maaş değerinin standart sapması = %.2f\n" % maas_standart_sapma)
    file.write("Maaş değerinin Değişim katsayısı = %.2f\n" % maas_degisim_katsayisi)
    file.write("Maaş değerinin çeyrekler açıklığı = %.2f\n" % maas_IQR)
    
    file.write("\n\nÇalışma süresi verileri : \n \n")
    file.write("Çalışma süresi değeri için  alt sınır = %.2f\n" % calisma_süresi_alt_sinir)
    file.write("Çalışma süresi değeri için  üst sınır = %.2f\n" % calisma_süresi_ust_sinir)
    file.write(f"Çalışma süresi değeri için aykırı değerler = {calisma_süresi_aykiri_degerler}\n")
    file.write("Çalışma süresi değeri için Aykırı değerler hariç ortalama çalışma süresi = %.2f\n" % calisma_süresi_ortalamasi)
    file.write("Çalışma süresi listesinin medyanı = %.2f\n" % calisma_süresi_ortadeger)
    file.write(f"Çalışma süresi listesinin modu = {süre_En_cok_tekrar_edenler} (Tekrar sayısı : {süre_max_tekrar} )\n")
    file.write("Çalışma süresi değeri için Değişim Aralığı = %.2f\n" % calisma_süresi_degisim_araligi)
    file.write("Çalışma süresi değerinin ortalama mutlak sapması= %.2f\n" % (calisma_süresi_sapma_toplami/len(yeni_calisma_süresi_listesi)))
    file.write("Çalışma süresi değerinin varyansı =  %.2f\n" % calisma_süresi_varyans)
    file.write("Çalışma süresi değerinin standart sapması = %.2f\n" % calisma_süresi_standart_sapma)
    file.write("Çalışma süresi değerinin Değişim katsayısı = %.2f\n" % calisma_süresi_degisim_katsayisi)
    file.write("Çalışma süresi değerinin çeyrekler açıklığı = %.2f\n" % calisma_süresi_IQR)
    