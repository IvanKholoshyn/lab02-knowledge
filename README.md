# lab02-knowledge

Лабораторна робота № 2, варіант 16 (MLOps). Агент з базою знань: сховище Obsidian + Chroma.

## Запуск (з каталогу kb-agent)

    uv sync
    cp .env.example .env          # вписати OBSIDIAN_VAULT і GEMINI_API_KEY
    uv run python -m kb.indexer
    uv run python -m eval.eval_retrieval
    uv run python -m eval.calibrate
    uv run python main.py "Як виявити дрейф даних і що записати в Model Card?"
    uv run python -m eval.citations traces/<файл>.json
    uv run python experiment.py
    uv run pytest -v
