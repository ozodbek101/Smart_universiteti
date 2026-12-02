"""Factory Method pattern - fan obyektlarini yagona nuqtadan yaratish."""
from abc import ABC


class Fan(ABC):
    """Fan uchun asosiy (abstrakt) sinf."""

    nom = "Fan"
    kredit = 0
    narx = 0

    def tavsif(self):
        return f"{self.nom} ({self.kredit} kredit, {self.narx:,} so'm)"


class DasturlashFani(Fan):
    nom, kredit, narx = "Dasturlash asoslari", 3, 3_000_000


class MatematikaFani(Fan):
    nom, kredit, narx = "Matematika", 4, 2_500_000


class FizikaFani(Fan):
    nom, kredit, narx = "Fizika", 5, 1_000_000


class FanFactory:
    """Factory Method: tur bo'yicha mos Fan obyektini qaytaradi."""

    _turlar = {
        "dasturlash": DasturlashFani,
        "matematika": MatematikaFani,
        "fizika": FizikaFani,
    }

    @classmethod
    def yarat(cls, tur):
        if tur not in cls._turlar:
            raise ValueError(f"Noma'lum fan turi: {tur}")
        return cls._turlar[tur]()
