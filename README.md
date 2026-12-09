# Habit Tracker Bot

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat&logo=python&logoColor=white)
![aiogram](https://img.shields.io/badge/aiogram-3.x-2CA5E0?style=flat&logo=telegram&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=flat&logo=sqlite&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-Data_Analysis-150458?style=flat&logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-Visualization-11557C?style=flat)
![pytest](https://img.shields.io/badge/pytest-Tested-0A9EDC?style=flat&logo=pytest&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff-Linted-D7FF64?style=flat&logo=ruff&logoColor=black)

Telegram-бот для трекинга ежедневных привычек с модулем аналитики данных, визуализацией прогресса и автоматическими напоминаниями.

---

## Возможности

- **Управление привычками (CRUD):** добавление, переименование, удаление, валидация названий и ежедневная отметка выполнения с поддержкой отмены последнего действия (`Undo`) и пошаговым вводом через FSM.
- **Аналитика на базе `pandas`:** расчет трендов (WoW), процента успеха (Win Rate), корреляционной матрицы привычек, аудита заброшенных целей и непрерывных серий (алгоритм *Gaps and Islands*).
- **Визуализация (`matplotlib` + `numpy`):** генерация графиков кумулятивного роста, сглаженного тренда (SMA-7), радара баланса в полярных координатах, круговой диаграммы и текстовой тепловой карты за 28 дней с гарантированной очисткой временных файлов.
- **Геймификация:** нелинейная система уровней на основе функции $f(x) = \lfloor\sqrt{x}\rfloor$, ранги, прогресс-бары до цели в 21 день и отслеживание рекордов.
- **Планировщик (`APScheduler`):** автоматическая утренняя сводка в 08:00 и персонализированное вечернее напоминание о невыполненных задачах в 20:00 (МСК).
- **Безопасность и надежность:** ограничение доступа к `/admin` и `/backup` по `ADMIN_IDS`, индексы SQLite, выгрузка датасета в Excel (`.xlsx`), защита от флуда (Anti-Spam Middleware), глобальный перехват ошибок, ротация логов (`RotatingFileHandler`), `graceful shutdown` и CI с автопроверками (`ruff` + `pytest`).

---

## Команды бота

### Базовые и сервисные
| Команда | Описание |
| :--- | :--- |
| `/start` | Запуск бота и открытие главного меню |
| `/help` | Справка по основным функциям |
| `/cancel` | Отмена текущего действия (сброс FSM) |
| `/profile` | Профиль пользователя, уровень, ранг и опыт |
| `/export` | Выгрузка всей истории логов в Excel (`.xlsx`) |
| `/backup` | Отправка файла базы данных `habits.db` *(только для `ADMIN_IDS`)* |
| `/admin` | Панель администратора: количество пользователей *(только для `ADMIN_IDS`)* |

### Аналитика и графики
| Команда | Описание |
| :--- | :--- |
| `/insights` | Определение самого продуктивного дня недели |
| `/trend` | Сравнение продуктивности за текущую и прошлую недели (WoW) |
| `/winrate` | Процент успешных выполнений с даты старта каждой привычки |
| `/dist` | Распределение нагрузки по дням недели (в процентах) |
| `/streaks` | Текущие серии и абсолютные рекорды по каждой привычке |
| `/audit` | Поиск заброшенных привычек (без активности более 7 дней) |
| `/matrix` | Корреляционная матрица (синергия и конфликты привычек) |
| `/heatmap` | Тепловая карта активности за последние 28 дней |
| `/growth` | График кумулятивного роста выполнений |
| `/rolling` | График с 7-дневной скользящей средней (SMA-7) |
| `/balance` | Радар баланса привычек в полярных координатах |
| `/pie` | Круговая диаграмма долевого распределения усилий |

---

## Структура проекта

```text
habit-tracker-bot/
├── .github/workflows/
│   └── ci.yml         # Автоматический запуск ruff и pytest в CI
├── tests/
│   ├── test_db.py     # Юнит-тесты слоя БД (изолированная SQLite через tmp_path)
│   └── test_utils.py  # Юнит-тесты утилит, валидации и парсинга ADMIN_IDS
├── main.py            # Точка входа, хэндлеры, аналитика и планировщик
├── db.py              # Работа с базой данных SQLite и индексами
├── utils.py           # Валидация, прогресс-бары, парсинг ADMIN_IDS
├── keyboards.py       # Клавиатуры (Reply и Inline)
├── middlewares.py     # Anti-Spam Middleware
├── pyproject.toml     # Конфигурация ruff и pytest
├── requirements.txt   # Зависимости проекта
├── .env.example       # Шаблон переменных окружения
├── .env               # Конфигурация (токен, ADMIN_IDS, прокси — не коммитится)
├── .gitignore         # Исключения Git (*.log, *.db, .env и т.д.)
└── README.md          # Документация проекта
```

---

## Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone <url-репозитория>
   cd habit-tracker-bot
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux / macOS:
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Настройте переменные окружения:**
   Создайте файл `.env` на основе `.env.example` и укажите свои данные:
   ```env
   BOT_TOKEN=ваш_токен_от_BotFather
   ADMIN_IDS=123456789
   PROXY_URL=http://user:pass@host:port # опционально, если используется прокси
   ```

5. **Запустите бота:**
   ```bash
   python main.py
   ```

---

## Тестирование и линтинг

```bash
ruff check .
pytest
```