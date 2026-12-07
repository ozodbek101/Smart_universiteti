"""Smart Universitet - ko'p bosqichli interaktiv menyu bilan fanga yozilish tizimi."""
import os
import time

from smart_universitet.royxat import Royxat
from smart_universitet.fanlar import FanFactory
from smart_universitet.imtiyoz import Imtiyozsiz, FoizliImtiyoz, AlochiImtiyozi
from smart_universitet.yozilish import StandartYozilish, TezkorKorib, RasmiySertifikat, Kafolat
from smart_universitet.kuzatuvchi import YozilishKuzatuvchi, Talaba, Dekanat, Oqituvchi
from smart_universitet.tolov import EskiXmlTolov, XmlTolovAdapter


TALABA_ISM = "Rustamov Ozodbek"
GURUH = "311-24"


class C:
    """ANSI ranglar."""
    B = "\033[94m"; G = "\033[92m"; Y = "\033[93m"; R = "\033[91m"
    CY = "\033[96m"; DIM = "\033[90m"; BOLD = "\033[1m"; END = "\033[0m"


def som(n):
    return f"{int(n):,}".replace(",", " ") + " so'm"


def ramka(matn):
    w = 52
    print(C.B + "╔" + "═" * w + "╗")
    print("║" + C.BOLD + C.CY + matn.center(w) + C.END + C.B + "║")
    print("╚" + "═" * w + "╝" + C.END)


def chiziq():
    print(C.DIM + "  " + "─" * 52 + C.END)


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
tanlangan_xizmat = []      # tanlangan xizmat indekslari


def _bor(fan):
    return any(e["fan"].nom == fan.nom for e in royxat.fanlar)


def _tanlov(sarlavha_matn, maksimal):
    """Foydalanuvchidan 1..maksimal oralig'ida raqam so'raydi. Bekor bo'lsa None."""
    t = input(C.Y + f"\n  {sarlavha_matn} (0 — orqaga): " + C.END).strip()
    if t.isdigit() and 1 <= int(t) <= maksimal:
        return int(t)
    if t != "0":
        print(C.R + "  Noto'g'ri raqam." + C.END)
    return None


# ---------- Fanlar bo'limi ----------
def katalog_korish():
    print(C.BOLD + "\n  📚 Fanlar katalogi" + C.END)
    chiziq()
    print(C.DIM + "   №  Fan nomi             Kredit  Baho        Narx" + C.END)
    for i, k in enumerate(FanFactory.kalitlar(), 1):
        f = FanFactory.yarat(k)
        belgi = C.G + " ✓" + C.END if _bor(f) else ""
        print(f"   {i}. {f.nom:<20} {f.kredit:^6} {f.baho:^5} {som(f.narx):>12}{belgi}")
    chiziq()


def fan_qoshish():
    katalog_korish()
    n = _tanlov("Fan raqami", len(FanFactory.kalitlar()))
    if n is None:
        return
    f = FanFactory.yarat(FanFactory.kalitlar()[n - 1])
    if _bor(f):
        royxat.fanlar = [e for e in royxat.fanlar if e["fan"].nom != f.nom]
        print(C.R + f"  ✗ '{f.nom}' ro'yxatdan olib tashlandi." + C.END)
    else:
        royxat.qoshish(f)
        print(C.G + f"  ✓ '{f.nom}' qo'shildi." + C.END)


def mening_fanlarim():
    print(C.BOLD + "\n  📋 Mening fanlarim" + C.END)
    if not royxat.fanlar:
        print(C.DIM + "  Ro'yxat bo'sh. 'Fan qo'shish' orqali fan tanlang." + C.END)
        return
    chiziq()
    for i, e in enumerate(royxat.fanlar, 1):
        print(f"   {i}. {e['fan'].tavsif()}")
    chiziq()
    print(f"  Jami: {len(royxat.fanlar)} ta fan, {sum(e['fan'].kredit for e in royxat.fanlar)} kredit")


def fan_tafsiloti():
    katalog_korish()
    n = _tanlov("Fan raqami", len(FanFactory.kalitlar()))
    if n is None:
        return
    f = FanFactory.yarat(FanFactory.kalitlar()[n - 1])
    print(C.BOLD + f"\n  🔎 {f.nom}" + C.END)
    chiziq()
    print(f"   Kredit : {f.kredit}")
    print(f"   Baho   : {f.baho}")
    print(f"   Narx   : {som(f.narx)}")
    print(f"   Holat  : {'tanlangan' if _bor(f) else 'tanlanmagan'}")
    chiziq()


# ---------- Imtiyoz va xizmatlar ----------
def imtiyoz_tanlash():
    global imtiyoz_idx
    print(C.BOLD + "\n  🎁 Imtiyozni tanlang" + C.END)
    for i, (nom, _) in enumerate(IMTIYOZLAR, 1):
        strelka = C.G + " ◄ joriy" + C.END if i - 1 == imtiyoz_idx else ""
        print(f"   {i}. {nom}{strelka}")
    n = _tanlov("Tanlov", len(IMTIYOZLAR))
    if n is not None:
        imtiyoz_idx = n - 1
        print(C.G + f"  ✓ Tanlandi: {IMTIYOZLAR[imtiyoz_idx][0]}" + C.END)


def xizmat_tanlash():
    print(C.BOLD + "\n  ➕ Qo'shimcha xizmatlar" + C.END)
    print(C.DIM + "  (tanlangan xizmatni qayta tanlasangiz o'chadi)" + C.END)
    for i, (nom, _, narx) in enumerate(XIZMATLAR, 1):
        bel = C.G + "[✓]" + C.END if (i - 1) in tanlangan_xizmat else "[ ]"
        print(f"   {i}. {bel} {nom:<24} +{som(narx)}")
    n = _tanlov("Raqam", len(XIZMATLAR))
    if n is None:
        return
    idx = n - 1
    if idx in tanlangan_xizmat:
        tanlangan_xizmat.remove(idx)
    else:
        tanlangan_xizmat.append(idx)


def joriy_sozlamalar():
    print(C.BOLD + "\n  ⚙  Joriy sozlamalar" + C.END)
    chiziq()
    print(f"   Imtiyoz : {IMTIYOZLAR[imtiyoz_idx][0]}")
    xiz = ", ".join(XIZMATLAR[i][0] for i in tanlangan_xizmat) or "yo'q"
    print(f"   Xizmatlar: {xiz}")
    chiziq()


# ---------- To'lov ----------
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
        print(C.DIM + "\n  Ro'yxat bo'sh. Avval fan qo'shing." + C.END)
        return
    print(C.BOLD + "\n  🧾 Mening tanlovim" + C.END)
    for e in royxat.fanlar:
        print(f"    • {e['fan'].tavsif()}")
    summa, after, yoz = _hisob()
    xiz = ", ".join(XIZMATLAR[i][0] for i in tanlangan_xizmat) or "yo'q"
    chiziq()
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
    for k in (Talaba(TALABA_ISM), Dekanat(), Oqituvchi()):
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


# ---------- Talaba bo'limi ----------
def talaba_profili():
    print(C.BOLD + "\n  👤 Talaba profili" + C.END)
    chiziq()
    print(f"   Ism-familiya : {TALABA_ISM}")
    print(f"   Guruh        : {GURUH}")
    print(f"   Tanlangan fan: {len(royxat.fanlar)} ta")
    print(f"   Imtiyoz      : {IMTIYOZLAR[imtiyoz_idx][0]}")
    chiziq()


def baholar():
    print(C.BOLD + "\n  🎓 Baholar" + C.END)
    if not royxat.fanlar:
        print(C.DIM + "  Hali fan tanlanmagan." + C.END)
        return
    chiziq()
    jami_kr = 0
    jami_ball = 0
    for e in royxat.fanlar:
        f = e["fan"]
        jami_kr += f.kredit
        jami_ball += f.kredit * f.baho
        print(f"   {f.nom:<20} {f.kredit:^4} kr   baho: {f.baho}")
    chiziq()
    ortacha = jami_ball / jami_kr if jami_kr else 0
    print(C.G + f"  O'rtacha baho (kreditga og'irlangan): {ortacha:.1f}" + C.END)


# ---------- Yordam ----------
def dastur_haqida():
    print(C.BOLD + "\n  ℹ  Dastur haqida" + C.END)
    chiziq()
    print("   Smart Universitet — fanga yozilish tizimi.")
    print("   Ishlatilgan dizayn patternlar:")
    print("   • Singleton     — royxat.py   (yagona ro'yxat)")
    print("   • Factory       — fanlar.py   (fan yaratish)")
    print("   • Strategy      — imtiyoz.py  (chegirma usullari)")
    print("   • Decorator     — yozilish.py (qo'shimcha xizmatlar)")
    print("   • Observer      — kuzatuvchi.py (holat xabarnomasi)")
    print("   • Adapter       — tolov.py    (eski XML to'lov tizimi)")
    chiziq()


# ---------- Menyu tizimi ----------
def sahifa(sarlavha, variantlar, asosiy=False, holat=""):
    """Umumiy menyu sahifasi. variantlar: [(nom, funksiya), ...].
    asosiy=True bo'lsa 0 — dasturdan chiqish, aks holda orqaga qaytish."""
    while True:
        print()
        ramka(sarlavha)
        if holat:
            print(C.DIM + holat + C.END)
        print()
        for i, (nom, _) in enumerate(variantlar, 1):
            print(f"   {C.B}{i}{C.END}) {nom}")
        print(f"   {C.B}0{C.END}) " + ("Chiqish" if asosiy else "← Orqaga"))
        t = input(C.Y + "\n  Tanlovingiz: " + C.END).strip()
        if t == "0":
            if asosiy:
                print(C.B + "\n  Xayr! Smart Universitet 🎓\n" + C.END)
            return
        if t.isdigit() and 1 <= int(t) <= len(variantlar):
            variantlar[int(t) - 1][1]()
        else:
            print(C.R + f"  Noto'g'ri tanlov, 0-{len(variantlar)} oralig'ida kiriting." + C.END)


def menyu():
    fanlar_menyu = [
        ("Fanlar katalogi", katalog_korish),
        ("Fan qo'shish / olib tashlash", fan_qoshish),
        ("Mening fanlarim", mening_fanlarim),
        ("Fan tafsiloti", fan_tafsiloti),
    ]
    imtiyoz_menyu = [
        ("Imtiyozni tanlash", imtiyoz_tanlash),
        ("Qo'shimcha xizmatlar", xizmat_tanlash),
        ("Joriy sozlamalar", joriy_sozlamalar),
    ]
    tolov_menyu = [
        ("Hisob (mening tanlovim)", tanlovim),
        ("Yozilishni tasdiqlash", tasdiqlash),
    ]
    talaba_menyu = [
        ("Profil", talaba_profili),
        ("Baholar va o'rtacha", baholar),
    ]
    asosiy = [
        ("📚 Fanlar", lambda: sahifa("FANLAR", fanlar_menyu)),
        ("🎁 Imtiyoz va xizmatlar", lambda: sahifa("IMTIYOZ VA XIZMATLAR", imtiyoz_menyu)),
        ("💳 To'lov", lambda: sahifa("TO'LOV", tolov_menyu)),
        ("🎓 Talaba", lambda: sahifa("TALABA", talaba_menyu)),
        ("ℹ  Dastur haqida", dastur_haqida),
    ]
    holat = (f"Tanlangan: {len(royxat.fanlar)} ta fan  |  "
             f"Imtiyoz: {IMTIYOZLAR[imtiyoz_idx][0]}")
    sahifa("SMART UNIVERSITET  —  Fanga yozilish", asosiy, asosiy=True, holat=holat)


if __name__ == "__main__":
    import sys
    if "--menu" in sys.argv:
        # Terminal menyusi: python3 main.py --menu
        try:
            menyu()
        except (KeyboardInterrupt, EOFError):
            print(C.B + "\n  Xayr! 🎓\n" + C.END)
    else:
        # Standart: veb-sayt brauzerda ochiladi
        import web_server
        web_server.run()
