import json
from pathlib import Path
DATA_DOSYASI=Path(__file__).resolve().parents[2]/"data"/"books.json"

def kitap_ekle(kitaplar, kitap_adi):

    kitap_adi = kitap_adi.strip()

    if not kitap_adi:
        print("Kitap adi bos olamaz!")

    elif kitap_adi in kitaplar:
        print("Bu kitap zaten mevcut!")

    else:
        kitaplar.append(kitap_adi)
        print("Kitap eklendi!")


def kitaplari_listele(kitaplar):
    if not kitaplar:
        print("Kutuphane su anda bos.")
    else:
        for kitap in kitaplar:
            print(kitap)


def kitap_ara(kitaplar, aranan_kitap):

    aranan_kitap = aranan_kitap.strip().lower()

    if not aranan_kitap:
        print("Arama bos olamaz!")
        return

    bulundu = False

    for kitap in kitaplar:
        if aranan_kitap in kitap.lower():
            print("Kitap bulundu:", kitap)
            bulundu = True

    if not bulundu:
        print("Kitap bulunamadi.")


def kitap_sil(kitaplar, silinecek_kitap):
    if silinecek_kitap in kitaplar:
        kitaplar.remove(silinecek_kitap)
        print("Kitap silindi.")
    else:
        print("Kitap bulunamadi.")
def kitaplari_kaydet(kitaplar):
    try:
        DATA_DOSYASI.parent.mkdir(parents=True, exist_ok=True)
        with open(DATA_DOSYASI, "w", encoding="utf-8")as dosya:
            json.dump(kitaplar, dosya, ensure_ascii=False, indent=4)
        print("kitaplar kaydedildi")
    except OSError as hata:
        print("kaydetme hatasi:", hata)

def kitaplari_yukle():
    try:
        if DATA_DOSYASI.exists():
            with open(DATA_DOSYASI, "r", encoding="utf-8") as dosya:
                return json.load(dosya)
        return []
    except (OSError, json.JSONDecodeError) as hata:
        print("yukleme hatasi", hata)
        return []
def kitap_guncelle(kitaplar, eski_kitap, yeni_kitap):
    if eski_kitap in kitaplar:
        index=kitaplar.index(eski_kitap)
        kitaplar[index]=yeni_kitap
        print("kitap guncellendi")
    else:
        print("kitap bulunamadi")
