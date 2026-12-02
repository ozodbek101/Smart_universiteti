"""Observer pattern - holat o'zgarishi haqida xabar."""
from abc import ABC, abstractmethod
class Kuzatuvchi(ABC):
    @abstractmethod
    def yangila(self, holat): ...
class Talaba(Kuzatuvchi):
    def __init__(self, ism): self.ism = ism
    def yangila(self, holat): print(f"    [SMS] {self.ism}: yozilish holati -> {holat}")
class Dekanat(Kuzatuvchi):
    def yangila(self, holat): print(f"    [Dekanat] yozilish holati -> {holat}")
class Oqituvchi(Kuzatuvchi):
    def yangila(self, holat): print(f"    [O'qituvchi] yozilish holati -> {holat}")
class YozilishKuzatuvchi:
    def __init__(self):
        self._obunachilar = []; self._holat = "Qabul qilindi"
    def obuna(self, k): self._obunachilar.append(k)
    @property
    def holat(self): return self._holat
    @holat.setter
    def holat(self, yangi):
        self._holat = yangi
        for k in self._obunachilar: k.yangila(yangi)
