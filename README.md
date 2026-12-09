# Ladybird Russian Addon

Патч-аддон для [Ladybird](https://ladybird.org): русская локализация интерфейса + усиленный блокировщик рекламы (русские filter-листы).

По аналогии с [ladybird-profiles](https://github.com/OverjoyedFrankenstein/ladybird-profiles): применяет патчи к исходникам Ladybird, собирает и устанавливает.

## Что делает

1. **Русская локализация UI** — переводы Qt (`.ts` → `.qm`), подключение `QTranslator` при запуске.
2. **Русские filter-листы** — RU AdList, AdGuard Russian, AdGuard Base/Tracking/Annoyance, подключаются автоматически.
3. **Установка в один шаг** — `python3 install.py` скачивает Ladybird, применяет патчи, собирает, устанавливает.

## Требования

- macOS 14.4+ (Apple Silicon) или Linux (x86_64/aarch64)
- Python 3.9+
- ~10 GB свободного места (сборка Ladybird)
- Инструменты сборки: см. [Ladybird build instructions](https://github.com/LadybirdBrowser/ladybird/blob/master/Documentation/BuildInstructionsLadybird.md)

## Установка

```bash
git clone https://github.com/alien177122/ladybird-russian-addon.git
cd ladybird-russian-addon
python3 install.py
```

По умолчанию скачивает последний Ladybird, применяет патчи, собирает, устанавливает в `/Applications/Ladybird.app` (macOS) или `/usr/local/bin/ladybird` (Linux).

Опции:
```bash
python3 install.py --version 2026.49.2
python3 install.py --skip-build          # только применить патчи
python3 install.py --source /path/to/ladybird  # использовать локальный клон
```

## Русские filter-листы (без патча)

Если не хотите собирать Ladybird, используйте [ladybird-filter-lists](https://github.com/alien177122/ladybird-filter-lists):

```bash
pip install ladybird-filter-lists
ladybird-filters install ruadlist
ladybird-filters install adguard-russian
```

## Структура

- `patches/` — патчи к исходникам Ladybird
- `translations/` — Qt translation files (`.ts`)
- `filters/` — русские filter-листы + скрипт установки
- `install.py` — установщик

## Лицензия

BSD-2-Clause (как Ladybird).
EOF