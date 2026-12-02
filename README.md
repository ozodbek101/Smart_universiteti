# Smart Universitet — Dizayn Patternlari Loyihasi

Universitetning **fanlarga yozilish va kontrakt to'lovi** jarayonini modellashtiruvchi
kichik Python loyihasi. Loyihada 6 ta klassik GoF dizayn patterni qo'llanilgan.

## Ishlatilgan patternlar

| Pattern | Fayl | Vazifasi |
|---------|------|----------|
| Singleton | `smart_universitet/royxat.py` | Yagona yozilish ro'yxati |
| Factory Method | `smart_universitet/fanlar.py` | Fan obyektlarini yaratish |
| Strategy | `smart_universitet/imtiyoz.py` | Imtiyoz (chegirma) hisoblash |
| Decorator | `smart_universitet/yozilish.py` | Yozilishga qo'shimcha xizmatlar |
| Observer | `smart_universitet/kuzatuvchi.py` | Holat o'zgarishi haqida xabar |
| Adapter | `smart_universitet/tolov.py` | Eski XML to'lovni JSON ga ulash |

## Ishga tushirish

```bash
python3 main.py
```

## Tuzilishi

```
Smart/
├── main.py                     # Demo (barcha patternlar birga)
├── README.md
└── smart_universitet/
    ├── royxat.py               # Singleton
    ├── fanlar.py               # Factory Method
    ├── imtiyoz.py              # Strategy
    ├── yozilish.py             # Decorator
    ├── kuzatuvchi.py           # Observer
    └── tolov.py                # Adapter
```
