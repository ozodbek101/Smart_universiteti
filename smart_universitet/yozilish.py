"""Decorator pattern - yozilishga qo'shimcha xizmatlar."""
from abc import ABC, abstractmethod
class IYozilish(ABC):
    @abstractmethod
    def jami(self): ...
    @abstractmethod
    def tavsif(self): ...
class StandartYozilish(IYozilish):
    def __init__(self, summa): self._summa = summa
    def jami(self): return self._summa
    def tavsif(self): return "Standart yozilish"
class YozilishDecorator(IYozilish):
    narx = 0; xizmat = ""
    def __init__(self, yozilish): self._yozilish = yozilish
    def jami(self): return self._yozilish.jami() + self.narx
    def tavsif(self): return self._yozilish.tavsif() + " + " + self.xizmat
class TezkorKorib(YozilishDecorator): narx = 50_000; xizmat = "tezkor ko'rib chiqish"
class RasmiySertifikat(YozilishDecorator): narx = 30_000; xizmat = "rasmiy sertifikat"
class Kafolat(YozilishDecorator): narx = 20_000; xizmat = "qo'shimcha kafolat"
