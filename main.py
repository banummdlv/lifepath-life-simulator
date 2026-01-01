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
        self.iliski = "Bekar"
        self.partner = None
        self.evler = []
        self.arabalar = []
        self.uni_okuyor = False
        self.uni_yil = 0

    def egitim_durumu_guncelle(self):
        # Dinamik Eğitim Kontrolü
        if 0 <= self.yas <= 5: self.egitim = "Bebek / Okul Öncesi"
        elif 6 <= self.yas <= 9: self.egitim = "İlkokul Öğrencisi"
        elif 10 <= self.yas <= 13: self.egitim = "Ortaokul Öğrencisi"
        elif 14 <= self.yas <= 17: self.egitim = "Lise Öğrencisi"
        elif self.yas == 18 and "Lise" in self.egitim:
            self.egitim = "Lise Mezunu"
            self.universite_secimi()

    def universite_secimi(self):
        print("\n🎓 --- ÜNİVERSİTE TERCİH DÖNEMİ ---")
        secim = input("Üniversiteye gitmek istiyor musun? (E/H): ").upper()
        if secim == 'E':
            bolumler = ["Yazılım", "Tıp", "Hukuk", "Mühendislik", "İşletme"]
            print(f"Bölümler: {', '.join(bolumler)}")
            tercih = input("Hangi bölümü okumak istersin?: ")
            self.egitim = f"Üniversite ({tercih})"
            self.uni_okuyor = True
            print(f"✅ {tercih} bölümüne kaydoldun!")

    def durum_goster(self):
        self.egitim_durumu_guncelle()
        print("\n" + "═"*45)
        print(f"👤 {self.isim.upper()} | 🎂 Yaş: {self.yas} | ❤️ Sağlık: %{self.saglik}")
        print(f"💰 Para: ${self.para} | 😊 Mutluluk: %{self.mutluluk}")
        print(f"🎓 Eğitim: {self.egitim} | 💼 Meslek: {self.meslek}")
        print(f"💍 İlişki: {self.iliski} " + (f"({self.partner})" if self.partner else ""))
        print(f"🏠 Mülkler: {len(self.evler)} Ev, {len(self.arabalar)} Araç")
        print("═"*45)

    def is_ara(self):
        if self.yas < 18:
            print("🔞 Reşit olmadığın için tam zamanlı işe giremezsin.")
            return
        
        ilanlar = [("Kasiyer", 600), ("Güvenlik", 700), ("Satış Temsilcisi", 750)]
        if "Mezun" in self.egitim or "Üniversite" in self.egitim:
            ilanlar.append(("Yazılım Uzmanı", 3000))
            ilanlar.append(("Bölüm Müdürü", 2500))

        print("\n--- İŞ İLANLARI ---")
        for i, (ad, m) in enumerate(ilanlar, 1):
            print(f"{i}. {ad} - Maaş: ${m}")
        
        sec = input("Başvurmak istediğin iş (Vazgeçmek için 0): ")
        if sec.isdigit() and 0 < int(sec) <= len(ilanlar):
            self.meslek, self.maas = ilanlar[int(sec)-1]
            print(f"✅ {self.meslek} olarak işe alındın!")

    def market(self):
        print("\n1. Araç Galerisi | 2. Emlak Ofisi")
        sec = input("Nereye gitmek istersin?: ")
        if sec == '1':
            galeri = {"Eski Araba": 500, "Aile Arabası": 2500, "Spor Araba": 12000}
            for i, (ad, f) in enumerate(galeri.items(), 1): print(f"{i}. {ad} - ${f}")
            al = input("Seçim: ")
            if al.isdigit() and 0 < int(al) <= len(galeri):
                ad = list(galeri.keys())[int(al)-1]
                if self.para >= galeri[ad]:
                    self.para -= galeri[ad]; self.arabalar.append(ad); self.mutluluk += 15
                    print(f"🚗 {ad} satın alındı!")
        elif sec == '2':
            emlak = {"Stüdyo Daire": 6000, "Müstakil Ev": 20000, "Villa": 60000}
            for i, (ad, f) in enumerate(emlak.items(), 1): print(f"{i}. {ad} - ${f}")
            al = input("Seçim: ")
            if al.isdigit() and 0 < int(al) <= len(emlak):
                ad = list(emlak.keys())[int(al)-1]
                if self.para >= emlak[ad]:
                    self.para -= emlak[ad]; self.evler.append(ad); self.mutluluk += 25
                    print(f"🏠 {ad} satın alındı!")

    def sosyal_hayat(self):
        if self.yas < 15:
            print("👶 Sosyal hayat için henüz çok küçüksün.")
            return
        print("\n1. Sevgili Ara | 2. Partnerinle Vakit Geçir | 3. Ayrıl")
        sec = input("Seçim: ")
        if sec == '1' and self.iliski == "Bekar":
            aday = random.choice(["Elif", "Can", "Zeynep", "Mert"])
            if input(f"❤️ {aday} ile tanıştın, çıkmak ister misin? (E/H): ").upper() == 'E':
                self.iliski = "Sevgili"; self.partner = aday; self.mutluluk += 20
        elif sec == '2' and self.partner:
            print(f"🌹 {self.partner} ile harika vakit geçirdin.")
            self.mutluluk += 10; self.para -= 50

    def yas_atla(self):
        self.yas += 1
        print(f"\n🌟 {self.yas}. YAŞINA GİRDİN!")
        if self.meslek != "İşsiz": self.para += self.maas
        if self.uni_okuyor:
            self.uni_yil += 1
            if self.uni_yil >= 4:
                self.egitim = "Üniversite Mezunu"; self.uni_okuyor = False
                print("🎓 Mezuniyet töreninde kep attın!")
        
        if random.randint(1, 15) == 1:
            print("🏥 Bir kaza geçirdin! (Sağlık -20)"); self.saglik -= 20
        
        if self.saglik <= 0 or self.yas > 95: self.yasiyor_mu = False

def oyun_baslat():
    print("✨ LIFEPATH TR v2.0 ✨")
    p = Karakter(input("Karakter Adı: "))
    while p.yasiyor_mu:
        p.durum_goster()
        print("1. Yaş Atla | 2. Sosyal Hayat | 3. Market (Ev/Araba) | 4. İş Ara | 5. Doktora Git | 6. Çık")
        s = input("Seçim: ")
        if s == '1': p.yas_atla()
        elif s == '2': p.sosyal_hayat()
        elif s == '3': p.market()
        elif s == '4': p.is_ara()
        elif s == '5': 
            if p.para >= 100: p.para -= 100; p.saglik = 100; print("💉 İyileştin.")
            else: print("❌ Paran yetersiz.")
        elif s == '6': break
    print(f"💀 {p.isim} {p.yas} yaşında hayata gözlerini yumdu.")

if __name__ == "__main__":
    oyun_baslat()