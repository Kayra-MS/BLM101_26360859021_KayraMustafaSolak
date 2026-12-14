# BLM101 - Proje 2
# Python ile PPM Formatinda Gorsel Uretici (Pixel Art Generator)
#
# Program kullanicidan desen turu, gorsel boyutu ve RGB renkleri alir.
# Secilen deseni piksel piksel olusturur ve P3 (metin tabanli) PPM
# formatinda bir dosyaya kaydeder. Harici kutuphane kullanilmaz.


def tam_sayi_oku(mesaj, en_az, en_fazla):
    """Kullanicidan belirtilen aralikta bir tam sayi alir."""
    while True:
        try:
            deger = int(input(mesaj))
            if en_az <= deger <= en_fazla:
                return deger
            print(f"Lutfen {en_az} ile {en_fazla} arasinda bir deger girin.")
        except ValueError:
            print("Hatali giris. Lutfen tam sayi girin.")


def rgb_renk_oku(renk_adi):
    """RGB rengini R,G,B seklinde alir; her bilesen 0-255 arasindadir."""
    while True:
        giris = input(
            f"{renk_adi} rengini R,G,B olarak girin (ornek: 255,0,0): "
        )
        try:
            parcalar = giris.split(",")
            if len(parcalar) != 3:
                raise ValueError

            kirmizi = int(parcalar[0].strip())
            yesil = int(parcalar[1].strip())
            mavi = int(parcalar[2].strip())

            if all(0 <= bilesen <= 255 for bilesen in (kirmizi, yesil, mavi)):
                return (kirmizi, yesil, mavi)

            print("RGB bilesenleri 0 ile 255 arasinda olmalidir.")
        except ValueError:
            print("Gecersiz RGB. Ornekteki gibi uc tam sayi girin: 255,0,0")


def bos_gorsel_olustur(genislik, yukseklik, renk):
    """Yukseklik satir ve genislik pikselden olusan 2 boyutlu piksel listesi."""
    gorsel = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            satir.append(renk)
        gorsel.append(satir)
    return gorsel


def satranc_deseni_olustur(genislik, yukseklik, renk1, renk2, kare_boyutu):
    """Iki rengi kare kare degistirerek satranc tahtasi deseni olusturur."""
    gorsel = bos_gorsel_olustur(genislik, yukseklik, renk1)

    for y in range(yukseklik):
        for x in range(genislik):
            # Bulunulan kare satirinin ve sutununun toplami tekse ikinci renk kullanilir.
            kare_satiri = y // kare_boyutu
            kare_sutunu = x // kare_boyutu

            if (kare_satiri + kare_sutunu) % 2 == 1:
                gorsel[y][x] = renk2
            else:
                gorsel[y][x] = renk1

    return gorsel


def cizgili_deseni_olustur(genislik, yukseklik, renk1, renk2, cizgi_sayisi):
    """Iki rengi yatay seritler halinde art arda kullanir."""
    gorsel = bos_gorsel_olustur(genislik, yukseklik, renk1)

    for y in range(yukseklik):
        # Her piksel satirinin hangi seride oldugunu hesaplar.
        serit_no = (y * cizgi_sayisi) // yukseklik

        if serit_no % 2 == 0:
            renk = renk1
        else:
            renk = renk2

        for x in range(genislik):
            gorsel[y][x] = renk

    return gorsel


def gradyan_deseni_olustur(genislik, yukseklik, renk1, renk2):
    """Soldan saga renk1'den renk2'ye dogrusal RGB renk gecisi yapar."""
    gorsel = bos_gorsel_olustur(genislik, yukseklik, renk1)

    for y in range(yukseklik):
        for x in range(genislik):
            # Genislik 1 ise bolme hatasi olmamasi icin ilk renk kullanilir.
            if genislik == 1:
                oran = 0
            else:
                oran = x / (genislik - 1)

            kirmizi = round(renk1[0] + (renk2[0] - renk1[0]) * oran)
            yesil = round(renk1[1] + (renk2[1] - renk1[1]) * oran)
            mavi = round(renk1[2] + (renk2[2] - renk1[2]) * oran)

            gorsel[y][x] = (kirmizi, yesil, mavi)

    return gorsel


def ppm_dosyasi_yaz(dosya_adi, gorsel, genislik, yukseklik):
    """P3 PPM basligini ve tum RGB piksel degerlerini metin dosyasina yazar."""
    with open(dosya_adi, "w", encoding="ascii") as dosya:
        # P3: PPM'in metin tabanli RGB formati.
        dosya.write("P3\n")
        dosya.write("# BLM101 Proje 2 - Pixel Art Generator\n")
        dosya.write(f"{genislik} {yukseklik}\n")
        dosya.write("255\n")

        # Pikseller satir satir yazilir. Her piksel R G B uc degerinden olusur.
        for satir in gorsel:
            degerler = []
            for renk in satir:
                degerler.append(f"{renk[0]} {renk[1]} {renk[2]}")
            dosya.write("  ".join(degerler) + "\n")


def dosya_adi_oku():
    """Dosya adini alir; bos birakilirsa varsayilan ad kullanilir."""
    dosya_adi = input("Olusturulacak dosyanin adi (varsayilan: pixel_art.ppm): ").strip()

    if dosya_adi == "":
        dosya_adi = "pixel_art.ppm"

    if not dosya_adi.lower().endswith(".ppm"):
        dosya_adi += ".ppm"

    return dosya_adi


def desen_sec():
    """Menuyu gosterir ve kullanicidan gecerli desen secimini alir."""
    print("\n--- DESEN MENUYU ---")
    print("1 - Satranc tahtasi deseni")
    print("2 - Renkli bayrak / yatay cizgili desen")
    print("3 - Iki renk arasinda gradyan")

    return tam_sayi_oku("Desen seciminiz (1-3): ", 1, 3)


def main():
    """Programin ana akisini yonetir."""
    print("==========================================")
    print(" BLM101 - PPM FORMATINDA GORSEL URETICI")
    print("==========================================")

    while True:
        desen = desen_sec()

        # Proje isterinde orneklenen piksel boyutunu kullanici belirler.
        genislik = tam_sayi_oku("Gorsel genisligi (1-500 piksel): ", 1, 500)
        yukseklik = tam_sayi_oku("Gorsel yuksekligi (1-500 piksel): ", 1, 500)

        renk1 = rgb_renk_oku("Birinci")
        renk2 = rgb_renk_oku("Ikinci")

        if desen == 1:
            kare_boyutu = tam_sayi_oku("Bir karenin boyutu (piksel): ", 1, 500)
            gorsel = satranc_deseni_olustur(
                genislik, yukseklik, renk1, renk2, kare_boyutu
            )
        elif desen == 2:
            cizgi_sayisi = tam_sayi_oku("Yatay serit sayisi: ", 1, yukseklik)
            gorsel = cizgili_deseni_olustur(
                genislik, yukseklik, renk1, renk2, cizgi_sayisi
            )
        else:
            gorsel = gradyan_deseni_olustur(
                genislik, yukseklik, renk1, renk2
            )

        dosya_adi = dosya_adi_oku()
        ppm_dosyasi_yaz(dosya_adi, gorsel, genislik, yukseklik)

        print(f"\nGorsel basariyla olusturuldu: {dosya_adi}")
        print(f"Boyut: {genislik} x {yukseklik} piksel")
        print("Format: PPM (P3), renk modeli: RGB")

        devam = input("Baska bir gorsel olusturmak ister misiniz? (e/h): ").strip().lower()
        if devam != "e":
            print("Program sona erdi. Iyi calismalar!")
            break


# Bu kontrol, dosya baska bir Python dosyasindan ice aktarildiginda
# program menusunun otomatik olarak calismasini engeller.
if __name__ == "__main__":
    main()
