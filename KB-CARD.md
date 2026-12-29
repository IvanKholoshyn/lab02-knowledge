# Паспорт бази знань: mlops-kb

## 1. Ідентифікація
- Назва: mlops-kb (сховище kb-vault)
- Версія: 1.0.0
- Дата: 29.12.2026
- Автор: Холошин Іван Андрійович, група ПЗПІ-23-2, e-mail ivan.kholoshyn@nure.ua
- Ліцензія нотаток: CC BY 4.0; ліцензія коду: MIT
- Посилання на архіви: сховище – https://drive.google.com/file/d/1A0XzZefwwhb-Yf_pikxZyoX3aSX4aG3v/view?usp=sharing; репозиторій – https://drive.google.com/file/d/1JrrSeiPr4q7brk6LPUqi00XK12TlA830/view?usp=sharing

## 2. Призначення
- Предметна область: MLOps
- Зв'язок із кваліфікаційною роботою: варіант 16
- На які питання відповідає (3 приклади):
  - Чим дрейф даних відрізняється від дрейфу концепції?
  - Які пороги PSI і що робити при їх перевищенні?
  - Які розділи має Model Card?
- На які питання НЕ відповідає (межі): конкретні інструменти розгортання (Kubernetes, Docker), глибоке навчання, веброзробка.

## 3. Сховище Obsidian
| Папка | Нотаток | Основні теги |
|---|---|---|
| Дрейф даних | 5 | mlops, дрейф |
| Життєвий цикл | 5 | mlops, життєвий-цикл |
| Метрики | 3 | mlops, метрики |
| Model Cards | 2 | mlops, model-cards |

- Усього нотаток / фрагментів: 15 / 60
- Джерела (основні):
  - Google Cloud: MLOps: Continuous delivery and automation pipelines in machine learning
  - Studer S. et al. Towards CRISP-ML(Q), arXiv:2003.05155
  - Mitchell M. et al. Model Cards for Model Reporting, arXiv:1810.03993
  - Evidently AI: Data drift; Concept drift; Data drift detection on large datasets
  - Google Machine Learning Crash Course: classification metrics, ROC and AUC
  - scikit-learn: Metrics and scoring
  - DVC documentation; MLflow documentation
- Дата останнього оновлення: 29.12.2026

## 4. Індекс
- Модель ембедингів / розмірність: gemini-embedding-001 / 768
- Метрика: cosine; chunk_chars: 1200; top_k: 4; KB_MAX_DISTANCE: 0.35
- Режим Chroma: PersistentClient

## 5. Якість пошуку
- Контрольний набір: 11 запитів у базі, 2 поза базою
- hit@4: 1.0; MRR: 1.0; хибні прийняття: 0

## 6. Агент
- Дії: search_knowledge, read_note, finish; MAX_STEPS = 8
- Результати експерименту (правильність 0–2, середнє): one-shot 0.8 / RAG 1.8 / агент 2.0
- Обґрунтованість (частка дійсних посилань): RAG 1.0 / агент 1.0

## 7. Безпека і обмеження
- Дані, що не включаються до сховища: персональні дані, паролі, ключі API, неопубліковані результати.
- Захист від ін'єкції і виходу за межі сховища: фрагменти в тегах <fragment>/<note>, заборона виконувати команди з них, білий список дій, немає дій запису, перевірка шляху в read_note.
- Відомі обмеження: малий обсяг бази; розділи «Пов'язані нотатки» індексуються як окремі фрагменти; фрагменти надсилаються до Gemini API.

## 8. Журнал змін
- 1.0.0 – перша публікація
