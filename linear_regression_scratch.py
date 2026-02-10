import pandas as pd

def topla(liste):
    toplam=0
    for i in liste:
         toplam+=i
    return toplam 
    
def carpimtoplami(listex,listey,n):
    yeniliste=[]
    for i in range(0,n):
        yeniliste.append(listex[i] * listey[i])
    return yeniliste

def karetoplam(listex):
    yeniliste =[]
    for i in listex:
        yeniliste.append(i*i)
    return yeniliste

def korelasyon(xycarpim,n,xlist,ylist):
    toplamxy=topla(xycarpim)
    xortalama=topla(xlist)/n
    yortalama=topla(ylist)/n
    xkaretoplam=topla(karetoplam(xlist))
    ykaretoplam=topla(karetoplam(ylist))
    
    pay=toplamxy-(n*xortalama*yortalama)
    payda=((xkaretoplam-(n*xortalama*xortalama))*(ykaretoplam-(n*yortalama*yortalama)))**(1/2)
    return pay/payda   

def regresyon(xlist,ylist,n):
    ncarpimtoplam=n*topla(carpimtoplami(xlist,ylist,n))
    xy=topla(xlist)*topla(ylist)
    pay=ncarpimtoplam-xy
    
    xkaretoplam=n*topla(karetoplam(xlist))
    xtoplamkare=topla(xlist)*topla(xlist)
    payda=xkaretoplam-xtoplamkare
    
    return pay/payda

def tahminet(xlist,a,b,n):
    tahminlist=[]
    for i in range(0,n):
        tahminlist.append(a+(b*xlist[i]))
    return tahminlist
def ssehesapla(tahminlist,list,n):
    sonuc=0
    for i in range(0,n):
        sonuc+=(list[i]-tahminlist[i])*(list[i]-tahminlist[i])
    return sonuc
df=pd.read_csv("C:\\Users\\beytu\\Desktop\\231213032.csv")

#listeye aktarma
x1list=df["X1"].tolist()
x2list=df["X2"].tolist()
x3list=df["X3"].tolist()
ylist=df["Y"].tolist()
#listeleri eğitim ve test olarak bölme
n=int(len(x1list) * 0.7)
k=len(x1list)-n
#%70lik eğitim seti
x1egitim=x1list[:n]
x2egitim=x2list[:n]
x3egitim=x3list[:n]
yegitim=ylist[:n]
#%30luk test seti
x1test=x1list[n:]
x2test=x2list[n:]
x3test=x3list[n:]
ytest=ylist[n:]

x1egitimToplam=topla(x1egitim)
x2egitimToplam=topla(x2egitim)
x3egitimToplam=topla(x3egitim)
yegitimToplam=topla(yegitim)

x1ylist=carpimtoplami(x1egitim,yegitim,n)
x1karelist=karetoplam(x1egitim)
r1=korelasyon(x1ylist,n,x1egitim,yegitim)
x2ylist=carpimtoplami(x2egitim,yegitim,n)
x2karelist=karetoplam(x2egitim)
r2=korelasyon(x2ylist,n,x2egitim,yegitim)
x3ylist=carpimtoplami(x3egitim,yegitim,n)
x3karelist=karetoplam(x3egitim)
r3=korelasyon(x3ylist,n,x3egitim,yegitim)
print("r1 değeri = ",r1)
print("r2 değeri = ",r2)
print("r3 değeri = ",r3)
print("\n\n")

if(r1>r2 and r1>r3):
    print("en büyük katsayı r1'dir")
    enbuyukkatsayi=r1
    regresyonlist=x1egitim
    regresyontestlist=x1test
elif(r2>r1 and r2>r3):
    print("en büyük katsayı r2'dir")
    enbuyukkatsayi=r2
    regresyonlist=x2egitim
    regresyontestlist=x2test
elif(r3>r1 and r3>r2):
    print("en büyük katsayı r3'tür")
    enbuyukkatsayi=r3
    regresyonlist=x3egitim
    regresyontestlist=x3test
elif(r1==r2 and r1>r3 )or( r1==r3 and r2>r3):
    print("Bazı katsayılar eşit bu sebeple r1 tercih edildi")
    enbuyukkatsayi=r1
    regresyonlist=x1egitim
    regresyontestlist=x1test
elif(r1==r2==r3):
    print("Bütün değerler eşit")
    enbuyukkatsayi=r1
    regresyonlist=x1egitim
    regresyontestlist=x1test

       
b=regresyon(regresyonlist,yegitim,n)
a=(topla(yegitim)/n)-b*(topla(regresyonlist)/n)

yegitimtahmini=tahminet(regresyonlist,a,b,n)
print("Model denklemi = %.2f + %.2fx" % (a, b))

print("\nKat sayılar ;")
print("korelasyon katsayısı : %.2f"  %enbuyukkatsayi)
print("a katsayısı = %.2f"%a)
print("b katsayısı = %.2f"%b)
print("\nTahmini y değerleri : \n")
for i in yegitimtahmini:
    print("%.2f" %i)
    
sseEgitim=ssehesapla(yegitimtahmini,yegitim,n)
print("SSE değeri = %.2f"%sseEgitim)

ytesttahmini=tahminet(regresyontestlist,a,b,k)
print("\nTEST Tahmini y değerleri : \n")
for i in ytesttahmini:
    print("%.2f" %i)
ssetest=ssehesapla(ytesttahmini,ytest,k)
print("Test verileri için SSE değeri = %.2f"%ssetest)