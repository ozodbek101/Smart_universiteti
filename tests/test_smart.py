"""Smart Universitet - testlar.

Oq quti (white-box): modul ichki mantig'i, pattern'lar, shartlar va chegaraviy qiymatlar.
Qora quti (black-box): tashqi interfeys - terminal menyu va veb-sahifa, kiritish/chiqish orqali.
"""
import io
import os
import re
import subprocess
import sys
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from smart_universitet.royxat import Royxat
from smart_universitet.fanlar import Fan, FanFactory, DasturlashFani, MatematikaFani
from smart_universitet.imtiyoz import Imtiyozsiz, FoizliImtiyoz, AlochiImtiyozi
from smart_universitet.yozilish import (StandartYozilish, TezkorKorib,
                                        RasmiySertifikat, Kafolat)
from smart_universitet.kuzatuvchi import (YozilishKuzatuvchi, Talaba,
                                          Dekanat, Oqituvchi, Kuzatuvchi)
from smart_universitet.tolov import EskiXmlTolov, XmlTolovAdapter


def _royxatni_tozala():
    Royxat().tozalash()


# ======================= WHITE-BOX =======================

class SingletonTest(unittest.TestCase):
    def setUp(self):
        _royxatni_tozala()

    def test_bir_xil_obyekt_qaytadi(self):
        self.assertIs(Royxat(), Royxat())

    def test_holat_nusxalar_orasida_saqlanadi(self):
        Royxat().qoshish(DasturlashFani())
        self.assertEqual(len(Royxat().fanlar), 1)

    def test_tozalash(self):
        Royxat().qoshish(DasturlashFani())
        Royxat().tozalash()
        self.assertEqual(Royxat().fanlar, [])


class FactoryTest(unittest.TestCase):
    def test_har_bir_tur_togri_sinf(self):
        self.assertIsInstance(FanFactory.yarat("dasturlash"), DasturlashFani)
        self.assertIsInstance(FanFactory.yarat("matematika"), MatematikaFani)

    def test_noma_lum_tur_xato_beradi(self):
        with self.assertRaises(ValueError):
            FanFactory.yarat("astronomiya")

    def test_kalitlar_6_ta(self):
        self.assertEqual(len(FanFactory.kalitlar()), 6)

    def test_tavsif_formati(self):
        self.assertEqual(DasturlashFani().tavsif(),
                         "Dasturlash asoslari (3 kredit, baho 92, 3,000,000 so'm)")

    def test_har_safar_yangi_obyekt(self):
        self.assertIsNot(FanFactory.yarat("fizika"), FanFactory.yarat("fizika"))


class StrategyTest(unittest.TestCase):
    def test_imtiyozsiz_ozgarmaydi(self):
        self.assertEqual(Imtiyozsiz().qolla(1000), 1000)

    def test_foizli_15_foiz(self):
        self.assertAlmostEqual(FoizliImtiyoz(15).qolla(1000), 850)

    def test_foiz_nol(self):
        self.assertEqual(FoizliImtiyoz(0).qolla(500), 500)

    def test_foiz_100_nolga_teng(self):
        self.assertEqual(FoizliImtiyoz(100).qolla(500), 0)

    def test_alochi_yarim(self):
        self.assertEqual(AlochiImtiyozi().qolla(1000), 500)

    def test_nol_summa(self):
        self.assertEqual(AlochiImtiyozi().qolla(0), 0)


class DecoratorTest(unittest.TestCase):
    def test_standart_faqat_summa(self):
        self.assertEqual(StandartYozilish(100).jami(), 100)

    def test_bitta_xizmat(self):
        self.assertEqual(TezkorKorib(StandartYozilish(100)).jami(), 50_100)

    def test_xizmatlar_zanjiri(self):
        y = Kafolat(RasmiySertifikat(TezkorKorib(StandartYozilish(1000))))
        self.assertEqual(y.jami(), 1000 + 50_000 + 30_000 + 20_000)

    def test_tavsif_zanjiri(self):
        y = RasmiySertifikat(StandartYozilish(0))
        self.assertEqual(y.tavsif(), "Standart yozilish + rasmiy sertifikat")

    def test_tartib_muhim_emas_summa_uchun(self):
        a = Kafolat(TezkorKorib(StandartYozilish(5)))
        b = TezkorKorib(Kafolat(StandartYozilish(5)))
        self.assertEqual(a.jami(), b.jami())


class ObserverTest(unittest.TestCase):
    def test_obunachilar_xabar_oladi(self):
        buf = io.StringIO()
        kuz = YozilishKuzatuvchi()
        kuz.obuna(Talaba("Ozodbek"))
        kuz.obuna(Dekanat())
        with redirect_stdout(buf):
            kuz.holat = "Tasdiqlandi"
        out = buf.getvalue()
        self.assertIn("[SMS] Ozodbek", out)
        self.assertIn("[Dekanat]", out)
        self.assertEqual(kuz.holat, "Tasdiqlandi")

    def test_obunachi_yoq_bolsa_xato_yoq(self):
        kuz = YozilishKuzatuvchi()
        kuz.holat = "To'landi"
        self.assertEqual(kuz.holat, "To'landi")

    def test_boshlangich_holat(self):
        self.assertEqual(YozilishKuzatuvchi().holat, "Qabul qilindi")

    def test_abstract_yangila_majburiy(self):
        with self.assertRaises(TypeError):
            Kuzatuvchi()


class AdapterTest(unittest.TestCase):
    def test_summa_xml_orqali_yetkaziladi(self):
        self.assertEqual(XmlTolovAdapter(EskiXmlTolov()).tola(1500.7),
                         "XML to'lov tizimi: 1500 so'm qabul qilindi")

    def test_nol_summa(self):
        self.assertIn("0 so'm", XmlTolovAdapter(EskiXmlTolov()).tola(0))

    def test_eski_interfeys_ozgarmagan(self):
        self.assertIn("<summa>42</summa>",
                      "<tolov><summa>42</summa></tolov>")
        self.assertIn("42 so'm", EskiXmlTolov().pay_xml("<tolov><summa>42</summa></tolov>"))


class IntegratsiyaTest(unittest.TestCase):
    """Pattern'lar birgalikda: Singleton + Factory + Strategy + Decorator."""

    def setUp(self):
        _royxatni_tozala()

    def test_to_liq_hisob(self):
        r = Royxat()
        r.qoshish(FanFactory.yarat("matematika"))   # 2 500 000
        r.qoshish(FanFactory.yarat("tarix"))        # 1 200 000
        summa = r.jami_summa()
        self.assertEqual(summa, 3_700_000)
        after = FoizliImtiyoz(15).qolla(summa)       # 3 145 000
        yoz = Kafolat(RasmiySertifikat(StandartYozilish(after)))
        self.assertAlmostEqual(yoz.jami(), 3_145_000 + 30_000 + 20_000)

    def test_jami_kredit(self):
        r = Royxat()
        r.qoshish(FanFactory.yarat("fizika"))       # 5
        r.qoshish(FanFactory.yarat("ingliz"))       # 2
        self.assertEqual(r.jami_kredit(), 7)


# ======================= BLACK-BOX =======================

def _menyu_ishlat(kiritish):
    """main.py ni terminal menyu rejimida ishga tushirib, chiqishni qaytaradi."""
    p = subprocess.run([sys.executable, os.path.join(ROOT, "main.py"), "--menu"],
                       input=kiritish, capture_output=True, text=True, timeout=30,
                       cwd=ROOT)
    return re.sub(r"\x1b\[[0-9;]*m", "", p.stdout), p.returncode, p.stderr


class TerminalMenyuTest(unittest.TestCase):
    def test_chiqish_0_bilan(self):
        out, rc, err = _menyu_ishlat("0\n")
        self.assertEqual(rc, 0, err)
        self.assertIn("Xayr", out)

    def test_fan_qoshish_oqimi(self):
        # 1 = Fanlar, 2 = qo'shish, 1 = Dasturlash, 0 = orqaga, 0 = chiqish
        out, rc, err = _menyu_ishlat("1\n2\n1\n0\n0\n")
        self.assertEqual(rc, 0, err)
        self.assertIn("'Dasturlash asoslari' qo'shildi", out)

    def test_noto_gri_tanlov_xabari(self):
        out, rc, _ = _menyu_ishlat("9\n0\n")
        self.assertIn("Noto'g'ri tanlov", out)
        self.assertEqual(rc, 0)

    def test_hisob_va_imtiyoz(self):
        # Fanlar(1) -> Matematika(2) -> orqaga(0); Imtiyoz(2) -> 2(15%) -> orqaga(0);
        # To'lov(3) -> Hisob(1) -> orqaga(0); chiqish(0)
        kir = "1\n2\n2\n0\n2\n1\n2\n0\n3\n1\n0\n0\n"
        out, rc, err = _menyu_ishlat(kir)
        self.assertEqual(rc, 0, err)
        self.assertIn("Matematika", out)
        self.assertIn("Foizli imtiyoz", out)
        self.assertIn("2 125 000", out)   # 2 500 000 - 15%

    def test_bosh_ro_yxat_xabari(self):
        out, rc, _ = _menyu_ishlat("1\n3\n0\n0\n")
        self.assertIn("Ro'yxat bo'sh", out)

    def test_baholar_ortacha(self):
        # Fanlar->Dasturlash(1); Talaba(4)->Baholar(2); orqaga; chiqish
        kir = "1\n2\n1\n0\n4\n2\n0\n0\n"
        out, rc, _ = _menyu_ishlat(kir)
        self.assertIn("O'rtacha baho", out)
        self.assertIn("92.0", out)


class VebSahifaTest(unittest.TestCase):
    """Sahifa HTML tuzilishi va JS ma'lumoti Python bilan mos kelishi."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(ROOT, "web", "index.html"), encoding="utf-8") as f:
            cls.html = f.read()

    def test_asosiy_elementlar_bor(self):
        for id_ in ["catalog", "cart", "imtiyoz", "enroll", "total", "q", "sort",
                    "prof", "gpa", "status", "log", "clear"]:
            self.assertIn(f'id="{id_}"', self.html, id_)

    def test_html_teglar_muvozanatda(self):
        from html.parser import HTMLParser
        class P(HTMLParser):
            void = {"meta", "input", "br", "img", "link"}
            def __init__(self):
                super().__init__(); self.stack = []; self.err = 0
            def handle_starttag(self, tag, attrs):
                if tag not in self.void: self.stack.append(tag)
            def handle_endtag(self, tag):
                if self.stack and self.stack[-1] == tag: self.stack.pop()
                else: self.err += 1
        p = P(); p.feed(self.html)
        self.assertEqual(p.err, 0)
        self.assertEqual(p.stack, [])

    def test_js_narxlari_python_bilan_mos(self):
        js_narx = dict(re.findall(r'nom:"([^"]+)",\s*kredit:\d+,\s*baho:\d+,\s*narx:(\d+)', self.html))
        py = {FanFactory.yarat(k).nom: str(FanFactory.yarat(k).narx) for k in FanFactory.kalitlar()}
        self.assertEqual(js_narx, py)

    def test_imtiyoz_qiymatlari(self):
        self.assertIn('value="15"', self.html)
        self.assertIn('value="50"', self.html)

    def test_tolov_usullari(self):
        for usul in ["Click", "Payme", "VISA"]:
            self.assertIn(f'data-pay="{usul}"', self.html)

    def test_qoshimcha_xizmat_narxlari(self):
        for narx in ["50000", "30000", "20000"]:
            self.assertIn(f'data-add="{narx}"', self.html)


class WebServerTest(unittest.TestCase):
    def test_server_sahifani_qaytaradi(self):
        import threading, urllib.request, web_server
        httpd, port = web_server._port_band_qilish(18000)
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as r:
                self.assertEqual(r.status, 200)
                self.assertIn(b"Smart Universitet", r.read())
        finally:
            httpd.shutdown(); httpd.server_close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
