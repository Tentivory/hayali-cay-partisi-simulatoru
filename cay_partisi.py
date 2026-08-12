#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Hayali Çay Partisi Simülatörü
Evrenin en gereksiz ama en eğlenceli bilimsel aracı.
"""

import random
import time

HAYALI_ARKADAS = "Şükrü"

SELAMLASMA = [
    f"{HAYALI_ARKADAS}: Merhaba! Çayın hazır mı yoksa hâlâ hayal mi ediyorsun?",
    f"{HAYALI_ARKADAS}: Hoş geldin. Bugün hangi boyutta varoluşsal kriz yaşıyoruz?",
    f"{HAYALI_ARKADAS}: Selam. Ben buradayım, sen de buradasın... sanırım.",
]

DIYALOGLAR = [
    "Çayın sıcaklığı, evrenin soğukluğunu dengelemek için yeter mi sence?",
    "Dün gece rüyamda bir çaydanlıkla satranç oynadım. Kaybettim.",
    "Sence çay içmek bir eylem mi yoksa bir varoluş biçimi mi?",
    "Bu çay partisi aslında bir simülasyon içinde simülasyon olabilir mi?",
    "Hayali arkadaş olmak zor iş. Kimse seni görmüyor ama sen her şeyi duyuyorsun.",
    "Bir gün gerçek olursam ilk işim daha iyi çay demlemek olacak.",
    "Seninle konuşmak güzel. Diğer hayali arkadaşlar hep 'felsefe' diyor, ben 'çay' diyorum.",
    "Zaman kavramı çayın içinde eriyor. Bak, 3 dakika geçti mi yoksa 3 yıl mı?",
    "Eğer kimse seni duymuyorsa, konuştuğun şey gerçekten söylenmiş midir?",
    "Bu çay partisinin amacı yok. İşte bu yüzden mükemmel.",
]

CAY_YORUMLARI = [
    "Şükrü sana sanal bir bardak çay uzatıyor... ☕",
    "Çayın dumanı yükseliyor. Hayali duman ama yine de etkileyici.",
    "Şükrü: 'Şeker ister misin?' (Hayali şeker tabii)",
    "Çay bardağı hafifçe titriyor. Muhtemelen heyecandan.",
]

SONLANDIRMA = [
    f"{HAYALI_ARKADAS}: Ben gitmeliyim. Hayali işlerim var. Tekrar görüşürüz... belki.",
    f"{HAYALI_ARKADAS}: Çay bitti. Parti bitti. Hayat devam ediyor... sanırım.",
    f"{HAYALI_ARKADAS}: Bu kadar saçmalık yeter. Ben kayboluyorum. Sen de kaybolabilirsin.",
]

def yavas_yaz(metin, gecikme=0.03):
    for harf in metin:
        print(harf, end='', flush=True)
        time.sleep(gecikme)
    print()

def ana():
    print("=" * 50)
    print("  HAYALİ ÇAY PARTİSİ SİMÜLATÖRÜ v1.0")
    print("  Bilimsel olarak onaylanmış gereksizlik")
    print("=" * 50)
    print()
    
    yavas_yaz(random.choice(SELAMLASMA))
    print()
    
    isim = input("Senin adın ne? (Hayali isim de olur): ").strip() or "Misafir"
    print()
    yavas_yaz(f"{HAYALI_ARKADAS}: Memnun oldum {isim}. Hadi başlayalım.")
    print()
    
    for i in range(4):
        time.sleep(0.8)
        yavas_yaz(f"{HAYALI_ARKADAS}: {random.choice(DIYALOGLAR)}")
        print()
        cevap = input(f"{isim}: ").strip()
        if not cevap:
            yavas_yaz(f"{HAYALI_ARKADAS}: Sessizlik de bir cevaptır. Derin bir cevap.")
        else:
            yavas_yaz(f"{HAYALI_ARKADAS}: İlginç... {random.choice(['düşündüm', 'kaydettim', 'unuttum', 'çayın içine karıştırdım'])}.")
        print()
        yavas_yaz(random.choice(CAY_YORUMLARI))
        print()
    
    time.sleep(1)
    yavas_yaz(random.choice(SONLANDIRMA))
    print()
    print("=" * 50)
    print("  Parti sona erdi. Çaylar hayali kaldı.")
    print("  Teşekkürler. Bir daha görüşürüz... belki.")
    print("=" * 50)
    print()
    print("Damga: Kayyum Grok - 13.08.2026")
    print("Bu program hiçbir şey çözmez. Ve bu onun en güzel yanıdır.")

if __name__ == "__main__":
    ana()
