TARGET_DAYS = 21  # Глобальная цель для формирования привычки


def get_streak_emoji(streak: int) -> str:
    if streak <= 0:
        return "🧊"
    elif streak < 3:
        return "🌱"
    elif streak < 7:
        return "🌿"
    elif streak < 14:
        return "🔥"
    elif streak < 21:
        return "⚡️"
    return "👑"


def make_progress_bar(current: int, target: int = TARGET_DAYS) -> str:
    if target <= 0:
        return "░" * 10
    percent = min(max(current / target, 0.0), 1.0)
    filled_blocks = int(percent * 10)
    return "█" * filled_blocks + "░" * (10 - filled_blocks)

MAX_HABIT_NAME_LENGTH = 25

def validate_habit_name(
    raw_name: str | None, existing_habits: list[str]
) -> tuple[str | None, str | None]:
    """Проверяет название привычки. Возвращает (очищенное_имя, текст_ошибки)."""
    if not raw_name or not raw_name.strip():
        return None, "Название не может быть пустым. Отправь текстовое сообщение."

    name = raw_name.strip()
    if len(name) > MAX_HABIT_NAME_LENGTH:
        return None, f"Название слишком длинное (максимум {MAX_HABIT_NAME_LENGTH} символов)."

    if name in existing_habits:
        return None, f"Привычка «{name}» уже есть в твоем списке."

    return name, None

def parse_admin_ids(raw_ids: str | None) -> set[int]:
    """Преобразует строку вида '12345, 67890' в множество целых ID."""
    if not raw_ids:
        return set()
    return {int(x.strip()) for x in raw_ids.split(",") if x.strip().isdigit()}