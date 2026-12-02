"""Smart Universitet - interaktiv menyuli fanga yozilish tizimi."""
import os
import time

from smart_universitet.royxat import Royxat
from smart_universitet.fanlar import FanFactory
from smart_universitet.imtiyoz import Imtiyozsiz, FoizliImtiyoz, AlochiImtiyozi
from smart_universitet.yozilish import StandartYozilish, TezkorKorib, RasmiySertifikat, Kafolat
from smart_universitet.kuzatuvchi import YozilishKuzatuvchi, Talaba, Dekanat, Oqituvchi
from smart_universitet.tolov import EskiXmlTolov, XmlTolovAdapter


class C:
    """ANSI ranglar."""
    B = "\033[94m"; G = "\033[92m"; Y = "\033[93m"; R = "\033[91m"
    CY = "\033[96m"; DIM = "\033[90m"; BOLD = "\033[1m"; END = "\033[0m"


def som(n):
    return f"{int(n):,}".replace(",", " ") + " so'm"


def tozala():
    os.system("cls" if os.name == "nt" else "clear")


def ramka(matn):
    w = 52
    print(C.B + "╔" + "═" * w + "╗")
    print("║" + C.BOLD + C.CY + matn.center(w) + C.END + C.B + "║")
    print("╚" + "═" * w + "╝" + C.END)


# ---------- Holat ----------
IMTIYOZLAR = [
    ("Imtiyozsiz", Imtiyozsiz()),
    ("Foizli imtiyoz — 15%", FoizliImtiyoz(15)),
    ("A'lochi imtiyozi — 50%", AlochiImtiyozi()),
]
XIZMATLAR = [
    ("Tezkor ko'rib chiqish", TezkorKorib, 50_000),
    ("Rasmiy sertifikat", RasmiySertifikat, 30_000),
    ("Qo'shimcha kafolat", Kafolat, 20_000),
]

royxat = Royxat()          # Singleton
imtiyoz_idx = 0            # tanlangan imtiyoz
tanlangan_xizmat = []     # tanlangan xizmat indekslari


def _bor(fan):
    return any(e["fan"].nom == fan.nom for e in royxat.fanlar)


def katalog_korish():
    print(C.BOLD + "\n  📚 Fanlar katalogi" + C.END)
    print(C.DIM + "  ─────────────────────────────────────────────────────" + C.END)
    print(C.DIM + "   №  Fan nomi             Kredit  Baho        Narx" + C.END)
    for i, k in enumerate(FanFactory.kalitlar(), 1):
        f = FanFactory.yarat(k)
        belgi = C.G + " ✓" + C.END if _bor(f) else ""
        print(f"   {i}. {f.nom:<20} {f.kredit:^6} {f.baho:^5} {som(f.narx):>12}{belgi}")
    print(C.DIM + "  ─────────────────────────────────────────────────────" + C.END)


def fan_qoshish():
    katalog_korish()
    t = input(C.Y + "\n  Fan raqami (qaytish uchun 0): " + C.END).strip()
    if not t.isdigit():
        print(C.R + "  Raqam kiriting." + C.END)
        return
    n = int(t)
    kalitlar = FanFactory.kalitlar()
    if n == 0 or n > len(kalitlar):
        return
    f = FanFactory.yarat(kalitlar[n - 1])
    if _bor(f):
        royxat.fanlar = [e for e in royxat.fanlar if e["fan"].nom != f.nom]
        print(C.R + f"  ✗ '{f.nom}' ro'yxatdan olib tashlandi." + C.END)
    else:
        royxat.qoshish(f)
        print(C.G + f"  ✓ '{f.nom}' qo'shildi." + C.END)


def imtiyoz_tanlash():
    global imtiyoz_idx
    print(C.BOLD + "\n  🎁 Imtiyozni tanlang" + C.END)
    for i, (nom, _) in enumerate(IMTIYOZLAR, 1):
        strelka = C.G + " ◄ joriy" + C.END if i - 1 == imtiyoz_idx else ""
        print(f"   {i}. {nom}{strelka}")
    t = input(C.Y + "  Tanlov: " + C.END).strip()
    if t.isdigit() and 1 <= int(t) <= len(IMTIYOZLAR):
        imtiyoz_idx = int(t) - 1
        print(C.G + f"  ✓ Tanlandi: {IMTIYOZLAR[imtiyoz_idx][0]}" + C.END)


def xizmat_tanlash():
    print(C.BOLD + "\n  ➕ Qo'shimcha xizmatlar" + C.END)
    print(C.DIM + "  (tanlangan xizmatni qayta tanlasangiz o'chadi)" + C.END)
    for i, (nom, _, narx) in enumerate(XIZMATLAR, 1):
        bel = C.G + "[✓]" + C.END if (i - 1) in tanlangan_xizmat else "[ ]"
        print(f"   {i}. {bel} {nom:<24} +{som(narx)}")
    t = input(C.Y + "  Raqam (qaytish 0): " + C.END).strip()
    if t.isdigit() and 1 <= int(t) <= len(XIZMATLAR):
        idx = int(t) - 1
        if idx in tanlangan_xizmat:
            tanlangan_xizmat.remove(idx)
        else:
            tanlangan_xizmat.append(idx)


def _hisob():
    """Strategy + Decorator qo'llangan yakuniy yozilish obyektini qaytaradi."""
    summa = royxat.jami_summa()
    after = IMTIYOZLAR[imtiyoz_idx][1].qolla(summa)   # Strategy
    yoz = StandartYozilish(after)                      # Decorator
    for idx in tanlangan_xizmat:
        yoz = XIZMATLAR[idx][1](yoz)
    return summa, after, yoz


def tanlovim():
    if not royxat.fanlar:
        print(C.DIM + "\n  Ro'yxat bo'sh. Avval fan qo'shing (2-menyu)." + C.END)
        return
    print(C.BOLD + "\n  🧾 Mening tanlovim" + C.END)
    for e in royxat.fanlar:
        print(f"    • {e['fan'].tavsif()}")
    summa, after, yoz = _hisob()
    xiz = ", ".join(XIZMATLAR[i][0] for i in tanlangan_xizmat) or "yo'q"
    print(C.DIM + "  ─────────────────────────────────────────────" + C.END)
    print(f"  Fanlar summasi : {som(summa)}")
    print(f"  Imtiyoz        : {IMTIYOZLAR[imtiyoz_idx][0]}  →  {som(after)}")
    print(f"  Xizmatlar      : {xiz}")
    print(C.BOLD + C.G + f"  JAMI TO'LOV    : {som(yoz.jami())}" + C.END)


def tasdiqlash():
    if not royxat.fanlar:
        print(C.R + "\n  Avval kamida bitta fan tanlang." + C.END)
        return
    _, _, yoz = _hisob()
    kuz = YozilishKuzatuvchi()                          # Observer
    for k in (Talaba("Ozodbek"), Dekanat(), Oqituvchi()):
        kuz.obuna(k)
    print(C.BOLD + "\n  🔔 Yozilish jarayoni" + C.END)
    for holat in ("Tekshirilmoqda", "Tasdiqlandi", "To'landi"):
        time.sleep(0.4)
        print(C.CY + f"  [Holat → {holat}]" + C.END)
        kuz.holat = holat
    tolov = XmlTolovAdapter(EskiXmlTolov())             # Adapter
    time.sleep(0.3)
    print(C.G + C.BOLD + "\n  💳 " + tolov.tola(yoz.jami()) + C.END)
    print(C.G + "  ✓ Yozilish muvaffaqiyatli yakunlandi!" + C.END)


def menyu():
    while True:
        print()
        ramka("SMART UNIVERSITET  —  Fanga yozilish")
        print(C.DIM + f"  Tanlangan: {len(royxat.fanlar)} ta fan   |   "
              f"Imtiyoz: {IMTIYOZLAR[imtiyoz_idx][0]}" + C.END)
        print(f"""
   {C.B}1{C.END}) Fanlar katalogi
   {C.B}2{C.END}) Fan qo'shish / olib tashlash
   {C.B}3{C.END}) Imtiyozni tanlash
   {C.B}4{C.END}) Qo'shimcha xizmatlar
   {C.B}5{C.END}) Tanlovim va hisob
   {C.B}6{C.END}) Yozilishni tasdiqlash
   {C.B}0{C.END}) Chiqish""")
        t = input(C.Y + "\n  Tanlovingiz: " + C.END).strip()
        if t == "1":
            katalog_korish()
        elif t == "2":
            fan_qoshish()
        elif t == "3":
            imtiyoz_tanlash()
        elif t == "4":
            xizmat_tanlash()
        elif t == "5":
            tanlovim()
        elif t == "6":
            tasdiqlash()
        elif t == "0":
            print(C.B + "\n  Xayr! Smart Universitet 🎓\n" + C.END)
            break
        else:
            print(C.R + "  Noto'g'ri tanlov, 0-6 oralig'ida kiriting." + C.END)


if __name__ == "__main__":
    try:
        menyu()
    except (KeyboardInterrupt, EOFError):
        print(C.B + "\n  Xayr! 🎓\n" + C.END)
