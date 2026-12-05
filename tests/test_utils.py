import pytest

from utils import get_streak_emoji, make_progress_bar, parse_admin_ids, validate_habit_name


@pytest.mark.parametrize(
    "streak, expected",
    [
        (-1, "🧊"),
        (0, "🧊"),
        (1, "🌱"),
        (2, "🌱"),
        (3, "🌿"),
        (6, "🌿"),
        (7, "🔥"),
        (13, "🔥"),
        (14, "⚡️"),
        (20, "⚡️"),
        (21, "👑"),
        (100, "👑"),
    ],
)
def test_get_streak_emoji(streak, expected):
    assert get_streak_emoji(streak) == expected


def test_make_progress_bar_normal():
    assert make_progress_bar(0, 10) == "░░░░░░░░░░"
    assert make_progress_bar(5, 10) == "█████░░░░░"
    assert make_progress_bar(10, 10) == "██████████"


def test_make_progress_bar_bounds():
    # Перевыполнение цели не должно ломать длину шкалы
    assert make_progress_bar(50, 21) == "██████████"
    # Отрицательный прогресс и нулевая цель
    assert make_progress_bar(-5, 10) == "░░░░░░░░░░"
    assert make_progress_bar(5, 0) == "░░░░░░░░░░"


def test_validate_habit_name():
    assert validate_habit_name("  Бег  ", ["Чтение"]) == ("Бег", None)
    assert validate_habit_name(None, [])[0] is None
    assert validate_habit_name("   ", [])[0] is None
    assert validate_habit_name("А" * 26, [])[0] is None
    assert validate_habit_name("Чтение", ["Чтение"])[0] is None

def test_parse_admin_ids():
    assert parse_admin_ids("123, 456,789") == {123, 456, 789}
    assert parse_admin_ids("123, abc, ") == {123}
    assert parse_admin_ids("") == set()
    assert parse_admin_ids(None) == set()