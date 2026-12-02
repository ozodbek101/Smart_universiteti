"""Factory Method pattern - fan obyektlarini yagona nuqtadan yaratish."""
from abc import ABC
class Fan(ABC):
    nom = "Fan"; kredit = 0; baho = 0; narx = 0
    def tavsif(self):
        return f"{self.nom} ({self.kredit} kredit, baho {self.baho}, {self.narx:,} so'm)"
class DasturlashFani(Fan): nom, kredit, baho, narx = "Dasturlash asoslari", 3, 92, 3_000_000
class MatematikaFani(Fan): nom, kredit, baho, narx = "Matematika", 4, 85, 2_500_000
class FizikaFani(Fan): nom, kredit, baho, narx = "Fizika", 5, 88, 1_000_000
class InglizTiliFani(Fan): nom, kredit, baho, narx = "Ingliz tili", 2, 90, 1_500_000
class TarixFani(Fan): nom, kredit, baho, narx = "Tarix", 3, 80, 1_200_000
class IqtisodFani(Fan): nom, kredit, baho, narx = "Iqtisod", 3, 86, 1_800_000
class FanFactory:
    _turlar = {"dasturlash": DasturlashFani, "matematika": MatematikaFani,
               "fizika": FizikaFani, "ingliz": InglizTiliFani,
               "tarix": TarixFani, "iqtisod": IqtisodFani}
    @classmethod
    def yarat(cls, tur):
        if tur not in cls._turlar:
            raise ValueError(f"Noma'lum fan turi: {tur}")
        return cls._turlar[tur]()
    @classmethod
    def kalitlar(cls):
        return list(cls._turlar.keys())
