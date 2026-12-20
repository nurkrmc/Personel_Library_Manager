# # from library_app.services.book_service import kitap_ekle, kitaplari_listele, kitap_ara, kitap_sil

# # kitaplar = []

# # kitap_ekle(kitaplar, "Küçük Prens")
# # kitap_ekle(kitaplar, "Harry Potter")
# # kitap_ekle(kitaplar, "Şeker Portakalipyhton -m library_app.app.main")

# # kitaplari_listele(kitaplar)

# # kitap_ara(kitaplar, "Harry Potter")

# # kitap_sil(kitaplar, "Küçük Prens")

# # kitaplari_listele(kitaplar)


# from library_app.services.book_service import (   
#     kitap_ekle,
#     kitaplari_listele,
#     kitap_ara,
#     kitap_sil,
#     kitaplari_kaydet,
#     kitaplari_yukle,
#     kitap_guncelle
# )

# # Kayitli kitaplari yukle
# kitaplar = kitaplari_yukle()

# # Yeni kitap ekle
# kitap_ekle(kitaplar, "Kucuk Prens")
# kitap_ekle(kitaplar, "Harry Potter")

# # Kitaplari kaydet
# kitaplari_kaydet(kitaplar)

# # Kitaplari listele
# kitaplari_listele(kitaplar)

# # Kitap güncelle
# kitap_guncelle(kitaplar, "Harry Potter", "Harry Potter ve Sirlar Odasi")

# # Güncellenmiş kitapları kaydet
# kitaplari_kaydet(kitaplar)

# # Kitapları tekrar listele
# kitaplari_listele(kitaplar)

from library_app.book_operations import kitap_menu

kitap_menu()