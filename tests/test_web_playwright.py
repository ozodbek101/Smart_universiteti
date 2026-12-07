"""Veb-sahifani brauzerda sinash (Playwright). Brauzer bo'lmasa testlar o'tkazib yuboriladi."""
import os
import re
import threading
import urllib.request

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

playwright_sync = pytest.importorskip("playwright.sync_api")


def _matn(text):
    """Brauzerdagi matnni normallashtiradi: ming ajratgich (NBSP) oddiy bo'shliqqa, 'so'm' olib tashlanadi."""
    return re.sub(r"\s", " ", text).replace(" so'm", "").strip()


def _yangi_holat(page):
    """Har test toza holatdan boshlanishi uchun savat (localStorage) tozalanadi."""
    page.evaluate("localStorage.clear()")
    page.reload()


@pytest.fixture(scope="module")
def sayt_url():
    import web_server
    httpd, port = web_server._port_band_qilish(18100)
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{port}/"
    httpd.shutdown()
    httpd.server_close()


@pytest.fixture(scope="module")
def sahifa(sayt_url):
    try:
        pw = playwright_sync.sync_playwright().start()
        browser = pw.chromium.launch()
    except Exception as e:  # brauzer o'rnatilmagan
        pytest.skip(f"Chromium topilmadi: {str(e).splitlines()[0]}")
    page = browser.new_page()
    page.goto(sayt_url)
    yield page
    browser.close()
    pw.stop()


def test_katalog_6_fan(sahifa):
    _yangi_holat(sahifa)
    assert sahifa.locator(".fan").count() == 6


def test_fan_qoshish_savat_va_jami(sahifa):
    _yangi_holat(sahifa)
    sahifa.locator('button.add[data-id="mat"]').click()
    assert sahifa.locator("#cart .item").count() == 1
    assert _matn(sahifa.locator("#sum").inner_text()) == "2 500 000"


def test_imtiyoz_15_foiz(sahifa):
    _yangi_holat(sahifa)
    sahifa.locator('button.add[data-id="mat"]').click()
    sahifa.select_option("#imtiyoz", "15")
    assert _matn(sahifa.locator("#afterImt").inner_text()) == "2 125 000"


def test_qidiruv(sahifa):
    _yangi_holat(sahifa)
    sahifa.fill("#q", "fizika")
    assert sahifa.locator(".fan").count() == 1


def test_yozilish_tugmasi_holati(sahifa):
    _yangi_holat(sahifa)
    assert sahifa.locator("#enroll").is_disabled()
    sahifa.locator('button.add[data-id="tar"]').click()
    assert sahifa.locator("#enroll").is_enabled()


def test_tanlov_saqlanadi(sahifa):
    _yangi_holat(sahifa)
    sahifa.locator('button.add[data-id="fiz"]').click()
    sahifa.reload()
    assert sahifa.locator("#cart .item").count() == 1


def test_tozalash_tugmasi(sahifa):
    _yangi_holat(sahifa)
    sahifa.locator('button.add[data-id="ing"]').click()
    sahifa.locator("#clear").click()
    assert sahifa.locator("#cart .empty").count() == 1
