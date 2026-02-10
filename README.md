# Statistical Data Analysis Toolkit (From Scratch)

Bu proje, Veri Bilimi ve İstatistiksel Analiz süreçlerinde kullanılan temel algoritmaların, hazır kütüphaneler (Scikit-learn vb.) kullanılmadan, **saf Python ve Matematiksel Formüller** ile nasıl çalıştığını göstermek amacıyla geliştirilmiştir.

## 📂 İçerik

### 1. Veri Ön İşleme (data_preprocessing.py)
Bir veri setindeki nümerik kolonlar için şunları hesaplar:
* **Aykırı Değer Tespiti (Outlier Detection):** IQR (Interquartile Range) yöntemiyle alt/üst sınır belirleme.
* **Merkezi Eğilim:** Mod, Medyan, Aritmetik Ortalama.
* **Dağılım:** Varyans, Standart Sapma, Değişim Katsayısı.
* **Görselleştirme:** Boxplot grafikleri.

### 2. Lineer Regresyon (linear_regression.py)
Verilen değişkenler arasındaki ilişkiyi analiz eder:
* **Korelasyon Analizi:** Pearson Korelasyon Katsayısı (r) hesabı.
* **Regresyon Modeli:** En Küçük Kareler Yöntemi (Least Squares Method) ile `y = ax + b` denklemini kurar.
* **Hata Analizi:** SSE (Sum of Squared Errors) ile model başarısını ölçer.

## 🛠 Kullanılan Teknolojiler
* Python 3.x
* Pandas (Veri manipülasyonu için)
* NumPy & Matplotlib
* **Algoritmalar:** Tamamen manuel matematiksel implementasyon.

## 🚀 Kurulum
```bash
python data_preprocessing.py
python linear_regression.py
