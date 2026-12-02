"""Singleton pattern - yagona yozilish ro'yxati (Royxat)."""


class Royxat:
    """Butun tizimda bitta nusxada mavjud bo'ladigan yozilish ro'yxati."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.fanlar = []
        return cls._instance

    def qoshish(self, fan, miqdor=1):
        self.fanlar.append({"fan": fan, "miqdor": miqdor})

    def tozalash(self):
        self.fanlar = []

    def jami_kredit(self):
        return sum(e["fan"].kredit * e["miqdor"] for e in self.fanlar)

    def jami_summa(self):
        return sum(e["fan"].narx * e["miqdor"] for e in self.fanlar)
