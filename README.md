# TEKSAN Ölçüm Sistemleri

Bu proje, su sayaçlarının takibini, sayaç verilerinin kaydını, güncellenmesini, silinmesini ve PDF raporlama ile grafik gösterimini sağlayan bir masaüstü uygulamasıdır.

## Özellikler

- Sayaç ekleme, güncelleme ve silme
- Sayaçlara ait okuma değerlerini ekleme ve listeleme
- Seçilen sayaç için PDF raporu oluşturma
- Sayaç okuma verilerini grafik şeklinde gösterme
- MySQL veritabanı bağlantısı üzerinden veri yönetimi

## Dosya Yapısı

- `Main.py` : Uygulamayı başlatan ana giriş noktası
- `gui.py` : Tkinter tabanlı kullanıcı arayüzü
- `baglanti_kur.py` : MySQL bağlantı ayarları
- `sayac_ekle.py` : Sayaç ekleme işlemi
- `sayac_guncelle.py` : Sayaç güncelleme işlemi
- `sayac_sil.py` : Sayaç silme işlemi
- `sayac_listele.py` : Sayaç listesini ekrana getirme
- `sayac_okuma.py` : Sayaç okuma değerlerini ekleme ve listeleme
- `sayac_rapor.py` : PDF raporu oluşturma
- `su_sayac_sistemi.sql` : Veritabanı şeması veya veritabanı yedek dosyası

## Gereksinimler

- Python 3.8+ veya daha yeni bir sürüm
- MySQL Server
- Aşağıdaki Python paketleri:
  - `mysql-connector-python`
  - `matplotlib`
  - `fpdf2`

## Kurulum

1. Proje klasörüne gidin:

```bash
cd "c:\Su Sayaç Takip Sistemi"
```

2. Sanal ortam oluşturun ve etkinleştirin:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

3. Gerekli paketleri yükleyin:

```powershell
pip install mysql-connector-python matplotlib fpdf2
```

4. MySQL veritabanını hazırlayın:

- `su_sayac_sistemi` adında bir veritabanı oluşturun.
- `su_sayac_sistemi.sql` içindeki tablo tanımlarını kullanarak veritabanını oluşturun.

5. `baglanti_kur.py` içindeki veritabanı ayarlarını kendi MySQL bilgilerinize göre güncelleyin.

## Çalıştırma

```powershell
python Main.py
```

## Git Kullanımı

Projeyi Git ile takip etmek isterseniz:

```bash
git init
git add .
git commit -m "İlk commit"
```

> Not: `.gitignore` dosyası içinde `.venv/`, `__pycache__/` ve `*.pdf` gibi proje dışı veya geçici dosyalar listelenmiştir. Bu sayede sanal ortam ve geçici dosyalar Git deposuna eklenmez.

## Veritabanı Tabloları

Uygulamanın çalışması için en azından aşağıdaki tabloların tanımlı olması gerekir:

- `sayaclar`
- `okumalar`

## Notlar

- `sayac_rapor.py` PDF raporu oluşturmak için Windows üzerindeki `arial.ttf` veya `calibri.ttf` font dosyasını bekler.
- `baglanti_kur.py` içindeki parolayı kendi ortamınıza göre değiştirin.
- Eğer PDF raporu veya grafik kısmı çalışmazsa gerekli paketlerin yüklü olduğundan emin olun.

---

Bu proje, su sayaçlarının takibini kolaylaştırmak için hazırlanmış bir masaüstü uygulamasıdır. README dosyasını GitHub üzerinde açtığınızda hem HTML uyumlu hem de okunabilir bir biçimde görüntülenecektir.
