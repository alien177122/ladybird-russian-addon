# Patches

Патчи применяются к исходникам Ladybird в порядке имени файла.

## 0001-russian-ui.patch

Добавляет русскую локализацию UI:
- Подключает `QTranslator` в `main.cpp` / `BrowserWindow`.
- Загружает `ladybird_ru.qm` из ресурсов.
- Добавляет пункт «Язык» в настройки (или использует системную локаль).

> Примечание: точные пути зависят от версии Ladybird. Патч может потребовать адаптации.
> Если патч не применяется, следуйте инструкции в `patches/README.md` и примените вручную.

## Как создать патч вручную

1. Клонируйте Ladybird: `git clone https://github.com/LadybirdBrowser/ladybird.git`
2. Внесите изменения (добавьте QTranslator, скопируйте .ts в UI/translations).
3. `git diff > patches/0001-russian-ui.patch`
4. Запустите `python3 install.py --source /path/to/ladybird`
EOF