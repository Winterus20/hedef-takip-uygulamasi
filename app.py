#Hedef takip uygulaması
import json
import os

class Hedef():
    def __init__(self, hedef_adi, oncelik):
        self.hedef_adi = hedef_adi
        self.oncelik = oncelik
        self.durum = "Tamamlanmadı ❌"

    def durum_degistir(self):
        if self.durum == "Tamamlanmadı ❌":
            self.durum = "Tamamlandı ✅"
        else:
            self.durum = "Tamamlanmadı ❌"

    def to_dict(self):
        return {"durum": self.durum, "oncelik": self.oncelik}


def verileri_kaydet():
    kaydedilecek_veri = {}

    for hedef_adi, hedef_nesnesi in hedefler.items():
        kaydedilecek_veri[hedef_adi] = hedef_nesnesi.to_dict()

    with open(json_dosya, "w", encoding="utf-8") as dosya:
        json.dump(kaydedilecek_veri, dosya, ensure_ascii=False, indent=4)

def verileri_yukle():
    try:
        with open(json_dosya, "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)

        yuklenen_hedefler = {}

        for hedef_adi, hedef_detaylari in veriler.items():
            oncelik = hedef_detaylari["oncelik"]

            yeni_hedef = Hedef(hedef_adi=hedef_adi, oncelik=oncelik)

            yeni_hedef.durum = hedef_detaylari["durum"]
            yuklenen_hedefler[hedef_adi] = yeni_hedef

        return yuklenen_hedefler
    
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

hedef_uygulamasi = os.path.dirname(__file__)
json_dosya = os.path.join(hedef_uygulamasi, "hedefler.json")


hedefler = verileri_yukle()


def _hedef_detaylarini_goster(gosterilecek_nesne):
    print(f"""Hedef adı: {gosterilecek_nesne.hedef_adi}
--> Hedef Önceliği: {gosterilecek_nesne.oncelik}
--> Hedef Durumu: {gosterilecek_nesne.durum}""")

def hedef_ekle():
    hedef_adi = input("Lütfen eklemek istediğin hedefi gir: ")
    if hedef_adi in hedefler:
        print("Bu hedef zaten var.")
    else:
        secim = int(input("--------------------\n1 - Yüksek\n2 - Orta\n3 - Düşük\nLütfen hedef önceliğin giriniz: "))
        if secim == 1:
            oncelik_metni = "Yüksek"
        elif secim == 2:
            oncelik_metni = "Orta"
        else:
            oncelik_metni = "Düşük"

        yeni_hedef = Hedef(hedef_adi=hedef_adi, oncelik=oncelik_metni)

        hedefler[hedef_adi] = yeni_hedef
        verileri_kaydet()
        print("Hedef başarıyla eklendi.")

def hedef_sil():
    hedef = input("Lütfen silmek istediğiniz hedefin adını girin: ")
    if not hedef in hedefler:
        print("Böyle bir hedef bulunamadı.")
    else:
        print(f"{hedef} hedefi başarıyla silindi.")
        hedefler.pop(hedef)
        verileri_kaydet()

def hedef_guncelle():
    hedef_adi = input("Lütfen güncellemek istediğin hedefin adını gir: ")
    if hedef_adi in hedefler:
        hedefler[hedef_adi].durum_degistir()
        verileri_kaydet()
        yeni_durum = hedefler[hedef_adi].durum
        print(f"Hedef durumu '{yeni_durum}' olarak güncellendi.")

    else:
        print(f"{hedef_adi} adında bir hedef bulunamadı.")


def hedef_goster():
    if not hedefler:
        print("Hiç hedefiniz yok.")
    else:
        print("---------- HEDEFLERIN ----------")
        for hedef_adi, hedef_nesnesi in hedefler.items():
            _hedef_detaylarini_goster(hedef_nesnesi)
        
        print("--------------------------------")

def hedef_ara():
    arama = input("Lütfen aramak istediğiniz kelimeyi giriniz: ").lower()
    bulunanlar = {
        hedef_adi : hedef_nesnesi
        for hedef_adi, hedef_nesnesi in hedefler.items()
        if arama in hedef_adi.lower()
    }

    if not bulunanlar:
        print(f"{arama} içeren bir hedef bulunamadı")

    else:
        print(f"---- {arama} içeren hedefler ----")
        for hedef_nesnesi in bulunanlar.values():
            _hedef_detaylarini_goster(hedef_nesnesi)
            
def durum_raporu():
    toplam_hedef = len(hedefler.keys())

    if toplam_hedef == 0:
        print("Rapor oluşturulacak yeterli veri yok.")
        return
    tamamlanan_hedef = sum(1 for hedef_nesnesi in hedefler.values() if hedef_nesnesi.durum == "Tamamlandı ✅")
    tamamlanmayan_hedef = sum(1 for hedef_nesnesi in hedefler.values() if hedef_nesnesi.durum == "Tamamlanmadı ❌")

    basari_orani = (tamamlanan_hedef / toplam_hedef) * 100

    print(f"""---------- Durum Raporu ----------
Toplam hedef sayısı : {toplam_hedef}
Tamamlanan hedef sayısı: {tamamlanan_hedef}
Tamamlanmayan hedef sayısı: {tamamlanmayan_hedef}
Başarı oranı {basari_orani}""")


menu = """Hedef takip uygulamasına hoşgeldin lütfen bir işlem seç.
1 - Hedef Listesini Göster
2 - Hedef Ekle
3 - Hedef Sil
4 - Hedef Güncelleme
5 - Hedef Ara
6 - Durum Raporu
0 - Çıkış"""

while True:
    print(menu)
    try:
        cevap = int(input("Yapmak istediğiniz işlemi seçiniz:"))
    except ValueError:
        print("Lütfen geçerli bir işlem seçiniz.")
        continue

    if cevap == 1:
        hedef_goster()

    elif cevap == 2:
        hedef_ekle()

    elif cevap == 3:
        hedef_sil()

    elif cevap == 4:
        hedef_guncelle()

    elif cevap == 5:
        hedef_ara()

    elif cevap == 6:
        durum_raporu()

    elif cevap == 0:
        verileri_kaydet()
        print("Programdan çıkılıyor.")
        break
    else:
        print("Geçersiz işlem girdiniz.")