"""Adapter pattern - eski XML to'lov xizmatini yangi JSON interfeysga ulash."""
from abc import ABC, abstractmethod


class ITolov(ABC):
    """Tizim kutadigan yangi (JSON asosidagi) to'lov interfeysi."""

    @abstractmethod
    def tola(self, summa):
        ...


class EskiXmlTolov:
    """Tashqi eski to'lov tizimi - faqat XML qabul qiladi (o'zgartirib bo'lmaydi)."""

    def pay_xml(self, xml_data):
        summa = xml_data.split("<summa>")[1].split("</summa>")[0]
        return f"XML to'lov tizimi: {summa} so'm qabul qilindi"


class XmlTolovAdapter(ITolov):
    """Adapter: yangi tola() chaqiruvini eski pay_xml() ga moslaydi."""

    def __init__(self, eski_tizim):
        self._eski = eski_tizim

    def tola(self, summa):
        xml = f"<tolov><summa>{int(summa)}</summa></tolov>"
        return self._eski.pay_xml(xml)
