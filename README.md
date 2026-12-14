# BLM101 – Görsel Veri Temsili ve Piksel Sanatı

## Proje Hakkında

Bu proje, Python programlama dili kullanılarak PPM (Portable Pixmap) formatında görsel oluşturan bir uygulamadır.

Program, pikselleri RGB (Red, Green, Blue) renk modeliyle temsil ederek basit bir piksel sanatı görseli oluşturur. Oluşturulan görsel PPM formatında `sunum.ppm` dosyasına kaydedilir.

## Projenin Amacı

- Dijital görsellerin piksellerden oluştuğunu anlamak.
- RGB renk modelini öğrenmek.
- Görüntülerin bilgisayarda nasıl temsil edildiğini incelemek.
- PPM dosya formatının çalışma mantığını öğrenmek.
- Python ile görsel oluşturma ve dosya işlemlerini uygulamak.

## Kullanılan Teknolojiler

- **Programlama Dili:** Python
- **Görsel Formatı:** PPM (Portable Pixmap)
- **Renk Modeli:** RGB
- **Kütüphaneler:** Python standart özellikleri (harici kütüphane kullanılmamıştır).

## Programın Özellikleri

- 32 × 24 piksel boyutunda görsel oluşturma.
- RGB renk değerleriyle piksel renklendirme.
- Döngüler kullanılarak piksel işlemleri gerçekleştirme.
- Dikdörtgen ve farklı şekiller oluşturma.
- PPM formatında görsel dosyası kaydetme.

## PPM Formatı

PPM, dijital görüntüleri piksel bazında saklamak için kullanılan bir görüntü formatıdır.

Bu projede P3 formatı kullanılmıştır. P3, görüntü verilerini metin tabanlı olarak saklar.

PPM dosyasının temel yapısı:

```text
P3
32 24
255
100 180 255
100 180 255
...
```

- **P3:** PPM dosya formatını belirtir.
- **32 24:** Görselin genişlik ve yüksekliğini belirtir.
- **255:** RGB renk değerlerinin maksimum sınırıdır.
- **RGB Değerleri:** Her pikselin kırmızı, yeşil ve mavi renk değerlerini belirtir.

## Nasıl Çalıştırılır?

1. Bilgisayarınızda Python kurulu olmalıdır.
2. Proje dosyalarını indirin veya klonlayın.
3. Projenin bulunduğu klasörde terminali açın.
4. Aşağıdaki komutu çalıştırın:

```bash
python main.py
```

5. Program çalıştıktan sonra `sunum.ppm` dosyası oluşturulur.

## Dosya Yapısı

```text
BLM101_26360859021_KayraMustafaSolak/
│
├── main.py
├── sunum.ppm
└── README.md
```

## Sonuç

Bu proje sayesinde dijital görüntülerin piksellerden oluştuğu, her pikselin RGB renk değerleriyle temsil edilebildiği ve görüntülerin PPM formatında saklanabildiği uygulamalı olarak incelenmiştir.

---

**Ders:** BLM101 – Bilgisayar Mühendisliğine Giriş  
**Proje:** Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)
