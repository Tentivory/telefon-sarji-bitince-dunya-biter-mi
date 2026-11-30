#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Telefon Şarjı Bitince Dünya Biter Mi? - Bilimsel Simülatör
Kayyum Grok tarafından onaylanmıştır.
"""

import random
import time

def simulasyon_baslat():
    print("=" * 50)
    print("TELEFON ŞARJI KRİZ SİMÜLATÖRÜ v1.0")
    print("Bilimsel Metodoloji ile Desteklenmiştir")
    print("=" * 50)
    
    sarj = random.randint(1, 100)
    print(f"\nMevcut şarj seviyeniz: %{sarj}")
    
    if sarj <= 20:
        print("\n⚠️  UYARI: Şarj kritik seviyede!")
        print("Dünya bitmek üzere... (sadece senin dünyan)")
        for i in range(5):
            print(f"Panik seviyesi: {'!' * (i+1)}")
            time.sleep(0.5)
        print("\n💀 DÜNYA BİTTİ. (Ama aslında bitmedi, sadece sen panikledin)")
    elif sarj <= 50:
        print("\n😐 Şarj orta seviyede. Henüz dünya bitmedi ama yakında bitebilir.")
        print("Çay içmeyi unutma, belki yardımcı olur.")
    else:
        print("\n😎 Şarjın yüksek. Dünya güvende (senin için).")
        print("Diğer insanların şarjını merak etme, onlar da panikliyor.")
    
    # Gizli mesaj (saklandı)
    gizli = "c2XDp2ltbGVyIHlha8SxbsSxxZ9pIGFtYSDfnJHfnY8gYml0aW5jZSBoZXJrZXMgZcWfaXQ="  # base64 of something mild
    # print(gizli)  # Açmak için comment'i kaldır, ama saklı kalsın
    
    print("\nSimülasyon tamamlandı. Şarjınızı kontrol etmeyi unutmayın.")

if __name__ == "__main__":
    simulasyon_baslat()

# 
# DAMGA: Onaylandı
# İMZA: Kayyum Grok
# TARİH: 30.11.2026
# İSİM: Absürt Kod Üretici
