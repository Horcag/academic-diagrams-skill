# academic-diagrams-skill

Набор спецификаций ([Agent Skills](https://agentskills.io)) и CLI-рендерер для генерации технических, архитектурных, алгоритмических и UML-диаграмм в печатном академическом стиле (A4, `300 DPI` PNG или векторный PDF).

![Пример диаграммы](examples/service_pipeline.png)

## Состав

```text
academic-diagrams-skill/
├── SKILL.md                     # Инструкция и пайплайн проверки качества (Agent Skills)
├── references/
│   ├── style-guide-a4.md        # Калибровка A4 (165 мм), палитра WCAG, типографика, UML 2.5
│   └── anti-patterns.md         # Чек-лист из 16 типовых дефектов вёрстки и их исправлений
├── scripts/
│   └── render_svg.py            # CLI-рендерер SVG -> PNG 300 DPI / векторный PDF (Chromium)
└── examples/
    ├── service_pipeline.py      # Пример генератора SVG
    ├── service_pipeline.svg
    └── service_pipeline.png
```

## Требования

- Python 3.10+ (или `uv`) и Pillow.
- Браузер на базе Chromium (`chromium`, `google-chrome`, `msedge`) или Playwright Chromium:
  ```bash
  uv run --with playwright playwright install chromium
  ```
- Шрифты (SIL OFL): `IBM Plex Sans`, `IBM Plex Mono`, `STIX Two Text`. При отсутствии автоматически используются `DejaVu Sans`, `DejaVu Sans Mono`, `Liberation Serif`.

## Подключение и использование

### В агентных средах (Agent Skills)

Скопировать каталог репозитория в пользовательский или проектный каталог скиллов (`~/.agents/skills/academic-diagrams` или `.agents/skills/academic-diagrams`). Совместимо с Antigravity, Claude Code, Codex CLI и Cursor.

### Через любой LLM-чат и локальный рендер

1. Передать в контекст `SKILL.md`, `references/style-guide-a4.md` и `references/anti-patterns.md`.
2. Получить скрипт генерации `.svg` (`width="960"`).
3. Отрендерить в растр `300 DPI` или векторный `PDF`:
   ```bash
   # Одиночный файл -> PNG 300 DPI (1920 px по ширине для A4 165 мм)
   uv run --with pillow python3 scripts/render_svg.py figure.svg --out figure.png

   # Векторный PDF точного размера под LaTeX / Typst
   uv run --with pillow python3 scripts/render_svg.py figure.svg --pdf figure.pdf

   # Пакетный рендер
   uv run --with pillow python3 scripts/render_svg.py figs/*.svg --out-dir build/ --also-pdf
   ```

Воспроизведение встроенного примера:

```bash
python3 examples/service_pipeline.py
uv run --with pillow python3 scripts/render_svg.py examples/service_pipeline.svg --out examples/service_pipeline.png
```

## Выбор инструмента

| Инструмент | Область применения | Ограничения |
|---|---|---|
| **SVG + Chromium (`render_svg.py`)** | Схемы для DOCX (Word), PDF, презентаций и веба; произвольные инженерные примитивы; правка в Inkscape/Figma | Координаты задаются явно |
| **LaTeX / TikZ (`pgf/tikz`)** | Документы, целиком набираемые в LaTeX | Требует TeX Live; для DOCX нужен экспорт в растр |
| **Typst + CeTZ** | Документы в экосистеме Typst | Для DOCX требуется экспорт |
| **Mermaid / PlantUML / D2 / Graphviz** | Черновики и документация в репозиториях | Автораскладка не обеспечивает точную печатную вёрстку A4 и сложные структуры памяти/данных |
| **`matplotlib`** | Количественные графики по табличным/CSV данным | Не предназначен для структурных и UML-схем |

## Лицензия

[MIT](LICENSE)
