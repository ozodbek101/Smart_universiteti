"""Adapter pattern - eski XML to'lovni JSON interfeysga ulash."""
from abc import ABC, abstractmethod
class ITolov(ABC):
    @abstractmethod
    def tola(self, summa): ...
class EskiXmlTolov:
    def pay_xml(self, xml_data):
        summa = xml_data.split("<summa>")[1].split("</summa>")[0]
        return f"XML to'lov tizimi: {summa} so'm qabul qilindi"
class XmlTolovAdapter(ITolov):
    def __init__(self, eski): self._eski = eski
    def tola(self, summa):
        xml = f"<tolov><summa>{int(summa)}</summa></tolov>"
        return self._eski.pay_xml(xml)
