import random
import webbrowser

class Karakter:
    def __init__(self, isim):
        self.isim = isim
        self.yas = 0
        self.para = 100
        self.saglik = 100
        self.mutluluk = 100
        self.yasiyor_mu = True
        self.egitim = "Yok"
        self.meslek = "İşsiz"
        self.maas = 0
        self.is_performansi = 0
        self.universite_okuyor = False
        self.uni_yil = 0

    def durum_goster(self):
        print("\n" + "═"*40)
        print(f"👤 {self.isim.upper()} | 🎂 {self.yas} Yaşında")
        print(f"💰 Nakit: ${self.para} | 💼 Maaş: ${self.maas}")
        print(f"❤️ Sağlık: %{self.saglik} | 😊 Mutluluk: %{self.mutluluk}")
        print(f"🎓 Eğitim: {self.egitim} | 🛠️ Meslek: {self.meslek}")
        if self.meslek != "İşsiz":
            print(f"📈 İş Performansı: %{self.is_performansi}")
        print("═"*40)

    def is_ara(self):
        if self.yas < 18:
            print("⚠️ Henüz reşit değilsin, sadece part-time işler bulabilirsin.")
            ilanlar = [("Broşür Dağıtıcısı", 50), ("Kurye Yardımı", 80)]
        elif self.egitim == "Üniversite Mezunu":
            print("🎓 Diploman sayesinde yüksek maaşlı işlere başvurabilirsin.")
            ilanlar = [("Yazılım Geliştirici", 2500), ("Mühendis", 2200), ("Avukat", 3000), ("Banka Müdürü", 2800)]
        else:
            print("💼 Lise mezunu olarak genel işlere başvurabilirsin.")
            ilanlar = [("Kasiyer", 500), ("Güvenlik Görevlisi", 600), ("Satış Danışmanı", 550)]

        print("\n--- İŞ İLANLARI ---")
        for i, (is_adi, is_maas) in enumerate(ilanlar, 1):
            print(f"{i}. {is_adi} - Maaş: ${is_maas}")
        
        secim = input("\nBaşvurmak istediğin işin numarası (Vazgeçmek için 0): ")
        if secim != '0' and secim.isdigit() and int(secim) <= len(ilanlar):
            secilen_is = ilanlar[int(secim)-1]
            self.meslek = secilen_is[0]
            self.maas = secilen_is[1]
            self.is_performansi = 50
            print(f"✅ Tebrikler! {self.meslek} olarak işe alındın.")
        else:
            print("İş arayışından vazgeçtin.")

    def calis(self):
        if self.meslek == "İşsiz":
            print("❌ Şu an bir işin yok. Önce iş bulmalısın!")
            return

        print(f"🛠️ {self.meslek} olarak bir yıl boyunca sıkı çalıştın.")
        self.para += self.maas
        self.is_performansi += random.randint(5, 15)
        self.mutluluk -= 10
        self.saglik -= 5
        
        if self.is_performansi >= 100:
            zam = int(self.maas * 0.20)
            self.maas += zam
            self.is_performansi = 60
            print(f"🎊 HARİKA! Terfi aldın ve maaşına ${zam} zam yapıldı!")

    def egitim_al(self):
        # (Eski eğitim kodları buraya gelecek - Kısaltma için burayı geçiyorum ama mantık aynı)
        if 6 <= self.yas <= 17:
             print("📚 Okula gittin, notların yükseliyor.")
             self.mutluluk += 5
        elif self.yas >= 18 and self.egitim == "Lise Mezunu":
            self.universite_secimi()
        else:
            print("Eğitim için şu an uygun bir dönem değil.")

    def universite_secimi(self):
        print("\n🎓 --- ÜNİVERSİTE TERCİH DÖNEMİ ---")
        # (Önceki yazdığımız üniversite seçim kodları...)
        bolum = input("Hangi bölümü tercih ediyorsun?: ")
        self.egitim = f"Üniversite Mezunu ({bolum})"
        print(f"✅ {bolum} bölümünden başarıyla mezun oldun!")

    def yas_atla(self):
        self.yas += 1
        print(f"\n🌟 {self.yas}. YAŞINA GİRDİN!")
        
        if self.meslek != "İşsiz":
            # İş hayatı stresi ve sağlık kontrolü
            if self.saglik < 20:
                print("⚠️ Sağlığın çok kötü olduğu için işten çıkarıldın!")
                self.meslek = "İşsiz"
                self.maas = 0

        # Rastgele Olay
        if random.randint(1, 10) == 1:
            kayip = random.randint(100, 500)
            print(f"💸 Beklenmedik bir borç çıktı! ${kayip} kaybettin.")
            self.para -= kayip

        if self.saglik <= 0 or self.yas >= 100:
            self.yasiyor_mu = False

def oyun_baslat():
    print("✨ LIFE SIMULATOR: KARİYER GÜNCELLEMESİ ✨")
    isim = input("Karakter ismi: ")
    oyuncu = Karakter(isim)

    while oyuncu.yasiyor_mu:
        oyuncu.durum_goster()
        print("1. Yaş Atla (+1 Yıl)")
        print("2. İş Ara / Değiştir")
        print("3. Çalış (Para Kazan & Terfi Al)")
        print("4. Eğitim Al / Okula Git")
        print("5. Doktora Git ($100)")
        print("6. Oyunu Kapat")
        
        secim = input("\nSeçimin: ")

        if secim == '1': oyuncu.yas_atla()
        elif secim == '2': oyuncu.is_ara()
        elif secim == '3': oyuncu.calis()
        elif secim == '4': oyuncu.egitim_al()
        elif secim == '5':
            if oyuncu.para >= 100:
                oyuncu.para -= 100
                oyuncu.saglik = 100
                print("💉 İyileştin!")
            else: print("❌ Paran yetersiz!")
        elif secim == '6': break

    print(f"Oyun bitti. {oyuncu.isim} {oyuncu.yas} yaşında emekli oldu (veya öldü).")

if __name__ == "__main__":
    oyun_baslat()