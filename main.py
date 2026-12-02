"""Smart Universitet - barcha dizayn patternlari birgalikda ishlaydigan demo."""
from smart_universitet.royxat import Royxat
from smart_universitet.fanlar import FanFactory
from smart_universitet.imtiyoz import Imtiyozsiz, FoizliImtiyoz, AlochiImtiyozi
from smart_universitet.yozilish import StandartYozilish, TezkorKorib, RasmiySertifikat
from smart_universitet.kuzatuvchi import YozilishKuzatuvchi, Talaba, Dekanat, Oqituvchi
from smart_universitet.tolov import EskiXmlTolov, XmlTolovAdapter


def main():
    print("=== Smart Universitet - fanga yozilish ===\n")

    # 1) Singleton + 2) Factory Method
    royxat = Royxat()
    royxat.tozalash()
    for tur in ("dasturlash", "matematika", "fizika"):
        fan = FanFactory.yarat(tur)
        royxat.qoshish(fan)
        print("Qo'shildi:", fan.tavsif())
    print(f"\nJami: {royxat.jami_kredit()} kredit, {royxat.jami_summa():,} so'm")

    # 3) Strategy
    summa = royxat.jami_summa()
    print("\n--- Imtiyozlar (Strategy) ---")
    for strat in (Imtiyozsiz(), FoizliImtiyoz(15), AlochiImtiyozi()):
        print(f"  {strat.nom:<16}: {strat.qolla(summa):>14,.0f} so'm")

    # 4) Decorator
    print("\n--- Qo'shimcha xizmatlar (Decorator) ---")
    yoz = RasmiySertifikat(TezkorKorib(StandartYozilish(AlochiImtiyozi().qolla(summa))))
    print(" ", yoz.tavsif())
    print(f"  Yakuniy summa: {yoz.jami():,.0f} so'm")

    # 5) Observer
    print("\n--- Yozilish jarayoni (Observer) ---")
    kuz = YozilishKuzatuvchi()
    for k in (Talaba("Ozodbek"), Dekanat(), Oqituvchi()):
        kuz.obuna(k)
    for holat in ("Tekshirilmoqda", "Tasdiqlandi", "To'landi"):
        print(f"[Holat -> {holat}]")
        kuz.holat = holat

    # 6) Adapter
    print("\n--- To'lov (Adapter) ---")
    tolov = XmlTolovAdapter(EskiXmlTolov())
    print(" ", tolov.tola(yoz.jami()))


if __name__ == "__main__":
    main()
