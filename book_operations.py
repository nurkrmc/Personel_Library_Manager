from library_app.file_handler import (
    export_to_csv,
    import_from_csv)
from library_app.services.book_service import (
    kitap_ekle,
    kitaplari_listele,
    kitap_ara,
    kitap_sil,
    kitap_guncelle,
    kitaplari_kaydet,
    kitaplari_yukle
)


def kitap_menu():
    kitaplar = kitaplari_yukle()

    while True:
        print("\n--- KUTUPHANE YONETIMI ---")
        print("1 - Kitap ekle")
        print("2 - Kitaplari listele")
        print("3 - Kitap ara")
        print("4 - Kitap sil")
        print("5 - Kitap guncelle")
        print("6 - CSV dosyasina aktar")
        print("7 - CSV dosyasindan yukle")
        print("8 - cikis")

        secim = input("Seciminiz: ")

        if secim == "1":
            kitap = input("Kitap adi: ")
            kitap_ekle(kitaplar, kitap)
            kitaplari_kaydet(kitaplar)

        elif secim == "2":
            kitaplari_listele(kitaplar)

        elif secim == "3":
            kitap = input("Aranacak kitap: ")
            kitap_ara(kitaplar, kitap)

        elif secim == "4":
            kitap = input("Silinecek kitap: ")
            kitap_sil(kitaplar, kitap)
            kitaplari_kaydet(kitaplar)

        elif secim == "5":
            eski = input("Eski kitap adi: ")
            yeni = input("Yeni kitap adi: ")
            kitap_guncelle(kitaplar, eski, yeni)
            kitaplari_kaydet(kitaplar)

        elif secim == "6":
            export_to_csv(kitaplar, "data/books.csv")

        elif secim == "7":
            kitaplar = import_from_csv("data/books.csv")
            kitaplari_kaydet(kitaplar)

        elif secim == "8":
            print("Program kapatiliyor.")
            break

        else:
            print("Gecersiz secim!")