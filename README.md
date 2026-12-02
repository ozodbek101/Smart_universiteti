# Smart Universitet — Fanga yozilish (menyuli dastur)

Universitetning fanlarga yozilish va kontrakt to'lovi jarayonini modellashtiruvchi
kichik Python loyihasi. Dastur **interaktiv menyu** orqali ishlaydi va ichida
6 ta klassik dizayn pattern qo'llanilgan.

## Ishga tushirish

```bash
cd ~/Desktop/Smart
python3 main.py
```

Menyu bo'limlari:

1. Fanlar katalogi — mavjud fanlar ro'yxati
2. Fan qo'shish / olib tashlash
3. Imtiyozni tanlash (Imtiyozsiz / 15% / A'lochi 50%)
4. Qo'shimcha xizmatlar (tezkor ko'rib chiqish, sertifikat, kafolat)
5. Tanlovim va hisob — umumiy summa
6. Yozilishni tasdiqlash — holat xabarlari va to'lov
0. Chiqish

## Veb-sayt

`web/index.html` — xuddi shu jarayonning brauzerda ishlaydigan interaktiv varianti.
Ochish: `open web/index.html`

## Ishlatilgan patternlar

| Pattern | Fayl |
|---------|------|
| Singleton | `smart_universitet/royxat.py` |
| Factory Method | `smart_universitet/fanlar.py` |
| Strategy | `smart_universitet/imtiyoz.py` |
| Decorator | `smart_universitet/yozilish.py` |
| Observer | `smart_universitet/kuzatuvchi.py` |
| Adapter | `smart_universitet/tolov.py` |
