<div align="center">

# 💧 TEKSAN Ölçüm Sistemleri

### Su Sayaç Takip Sistemi

Python ve MySQL kullanılarak geliştirilmiş, su sayaçlarının yönetimini kolaylaştıran masaüstü uygulaması.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?logo=mysql)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)
![License](https://img.shields.io/badge/License-Educational-lightgrey)

</div>

---

# 📌 Proje Hakkında

Bu proje, su sayaçlarının kayıt altına alınması, sayaç bilgilerinin güncellenmesi, sayaç okuma değerlerinin saklanması, PDF raporlarının oluşturulması ve grafiklerle analiz edilmesini sağlayan **Python tabanlı masaüstü uygulamasıdır.**

Veriler **MySQL** veritabanında saklanmaktadır ve kullanıcı dostu **Tkinter** arayüzü üzerinden yönetilmektedir.

---

# 🚀 Özellikler

✔️ Yeni sayaç ekleme

✔️ Sayaç bilgilerini güncelleme

✔️ Sayaç silme

✔️ Sayaçları listeleme

✔️ Sayaç okuma değerlerini kaydetme

✔️ Okuma geçmişini görüntüleme

✔️ PDF raporu oluşturma

✔️ Grafik ile tüketim analizi

✔️ MySQL veritabanı desteği

---

# 🛠 Kullanılan Teknolojiler

| Teknoloji | Açıklama |
|-----------|----------|
| Python | Uygulama geliştirme |
| Tkinter | Masaüstü arayüzü |
| MySQL | Veritabanı |
| mysql-connector-python | MySQL bağlantısı |
| Matplotlib | Grafik oluşturma |
| FPDF2 | PDF rapor oluşturma |

---

# 📁 Proje Yapısı

```text
TEKSAN-Olcum-Sistemleri
│
├── Main.py
├── gui.py
├── baglanti_kur.py
├── sayac_ekle.py
├── sayac_guncelle.py
├── sayac_sil.py
├── sayac_listele.py
├── sayac_okuma.py
├── sayac_rapor.py
├── su_sayac_sistemi.sql
└── .gitignore
```

---

## 2️⃣ Sanal ortam oluşturun

### Windows

```bash
python -m venv .venv
```

Aktifleştirin

```bash
.venv\Scripts\activate
```

---

## 3️⃣ Gerekli kütüphaneleri yükleyin

```bash
pip install mysql-connector-python matplotlib fpdf2
```

## 4️⃣ MySQL Veritabanını Oluşturun

MySQL'de aşağıdaki veritabanını oluşturun.

```sql
CREATE DATABASE su_sayac_sistemi;
```

Ardından

```text
su_sayac_sistemi.sql
```

dosyasını içe aktarın.

---

## 5️⃣ Veritabanı bağlantısını düzenleyin

`baglanti_kur.py`

```python
host="localhost"
user="root"
password="YOUR_PASSWORD"
database="su_sayac_sistemi"
```

> **Not:** Güvenlik nedeniyle GitHub üzerinde gerçek MySQL şifrenizi paylaşmayın.

---

# ▶️ Uygulamayı Çalıştırma

```bash
python Main.py
```

---

# 📊 Uygulama Özellikleri

| İşlem | Destek |
|--------|:------:|
| Sayaç Ekleme | ✅ |
| Sayaç Güncelleme | ✅ |
| Sayaç Silme | ✅ |
| Sayaç Listeleme | ✅ |
| Okuma Kaydetme | ✅ |
| Grafik Gösterimi | ✅ |
| PDF Rapor | ✅ |
| MySQL Bağlantısı | ✅ |

---

# 📦 Kullanılan Paketler

```text
mysql-connector-python
matplotlib
fpdf2
```

---

# 📌 Notlar

- MySQL Server kurulu olmalıdır.
- `su_sayac_sistemi.sql` dosyası veritabanına aktarılmalıdır.
- PDF oluşturabilmek için sistemde uygun bir yazı tipi bulunmalıdır.
- Veritabanı bağlantı bilgileri kendi bilgisayarınıza göre düzenlenmelidir.

---


### ⭐ Eğer projeyi beğendiyseniz yıldız vermeyi unutmayın.

</div>
