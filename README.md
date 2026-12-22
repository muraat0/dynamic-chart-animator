# 📊 Dinamik Grafik Animatörü (Dynamic Chart Animator)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-lightgrey?logo=flask)
![OpenCV](https://img.shields.io/badge/OpenCV-Image%20Processing-green?logo=opencv)

Statik bir fiyat grafiği ekran görüntüsünü (örneğin bir CS2 skin'inin fiyat geçmişi) alır ve grafik çizgisinin soldan sağa çizildiği, döngüyle oynayan bir GIF animasyonuna çevirir. Görsel yüklemek ve sonucu indirmek için basit bir Flask web arayüzü vardır.

## 🎬 Örnek

| Girdi (statik ekran görüntüsü) | Çıktı (animasyonlu GIF) |
|---|---|
| <img src="docs/ornek-girdi.jpeg" width="300" alt="Örnek girdi" /> | <img src="docs/ornek-cikti.gif" width="300" alt="Örnek çıktı" /> |

<!-- TODO: Web arayüzünün ekran görüntüsünü ekle, ör. docs/arayuz.png
![Arayüz](docs/arayuz.png)
-->

## ⚙️ Nasıl Çalışıyor?

`app.py` içindeki `process_image_to_video` fonksiyonu şu adımları izler:

1. **Çizgiyi bulur:** Görseli HSV renk uzayına çevirir ve `cv2.inRange` ile mavi tonlu pikselleri maskeler. Butonlar ve başlıklar karışmasın diye görselin üst %45'lik kısmı maskeden çıkarılır.
2. **Arka planı temizler:** Çizgi maskesini biraz genişletip `cv2.inpaint` ile çizginin altındaki alanı doldurur; böylece çizgisiz bir arka plan elde edilir.
3. **Kareleri üretir:** Çizginin en solundan en sağına kadar yaklaşık 120 adımda ilerler; her karede çizginin o noktaya kadar olan kısmını temiz arka planın üzerine koyar.
4. **GIF'i kaydeder:** Her kare Pillow ile 128 renkli uyarlamalı palete indirgenir (dosya boyutunu küçültmek için), son kare 30 kez tekrarlanarak animasyonun sonunda kısa bir bekleme oluşturulur. Kare süresi 33 ms olduğundan animasyon yaklaşık 5 saniye sürer.

> ⚠️ Çizgi tespiti yalnızca **mavi tonlu** çizgilerde çalışır. Farklı renkte bir grafik yüklenirse "Grafik tespit edilemedi" hatası döner.

## 🛠️ Kullanılan Teknolojiler

| Katman | Teknoloji |
|---|---|
| Web sunucusu | Flask (`app.py`) |
| Görüntü işleme | OpenCV, NumPy |
| GIF üretimi | Pillow |
| Arayüz | HTML, CSS, JavaScript (`templates/index.html`) |

## 🚀 Kurulum ve Çalıştırma

> Gereksinim: Python 3.8 veya üzeri

### Windows (tek tıkla)

1. `Kurulum.bat` dosyasını çalıştırarak bağımlılıkları kurun.
2. `Baslat.bat` dosyasını çalıştırın. Sunucu başlar ve tarayıcıda `http://127.0.0.1:5001` açılır.

### Manuel (tüm platformlar)

```bash
git clone https://github.com/muraat0/dynamic-chart-animator.git
cd dynamic-chart-animator

python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Ardından tarayıcıda **http://127.0.0.1:5001** adresini açın, grafik görselini seçin ve oluşan GIF'i **İndir** butonuyla kaydedin.

## 📂 Proje Yapısı

```text
├── app.py               # Flask sunucusu ve animasyon motoru
├── templates/
│   └── index.html       # Yükleme ve önizleme arayüzü
├── tests/               # Testler (pytest)
├── docs/                # Örnek girdi ve çıktı
├── uploads/             # Yüklenen görseller (çalışırken oluşur)
├── static/videos/       # Üretilen GIF'ler (çalışırken oluşur)
├── requirements.txt     # Python bağımlılıkları
├── Kurulum.bat          # Windows kurulum betiği
└── Baslat.bat           # Windows başlatma betiği
```

## 🧪 Testler

```bash
pip install pytest
python -m pytest
```

## 📝 Notlar ve Sınırlar

- Uygulama Flask'ın geliştirme sunucusunda çalışır; yalnızca kendi bilgisayarınızda kullanım içindir. Hata ayıklama modu kapalıdır, açmak için `FLASK_DEBUG=1` ayarlayın.
- Yüklenen görseller ve üretilen GIF'ler otomatik silinmez; `uploads/` ve `static/videos/` klasörlerinde birikir.
