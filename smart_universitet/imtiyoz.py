"""Strategy pattern - imtiyoz hisoblash usullari."""
from abc import ABC, abstractmethod
class ImtiyozStrategy(ABC):
    @abstractmethod
    def qolla(self, summa): ...
    @property
    def nom(self): return self.__class__.__name__
class Imtiyozsiz(ImtiyozStrategy):
    def qolla(self, summa): return summa
class FoizliImtiyoz(ImtiyozStrategy):
    def __init__(self, foiz): self.foiz = foiz
    def qolla(self, summa): return summa * (1 - self.foiz / 100)
class AlochiImtiyozi(ImtiyozStrategy):
    def qolla(self, summa): return summa * 0.5
