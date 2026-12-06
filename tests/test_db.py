import pytest

import db


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_PATH", str(tmp_path / "test_habits.db"))
    db.init_db()


def test_habits_crud():
    user_id = 101
    db.add_habit(user_id, "Бег")
    db.add_habit(user_id, "Чтение")
    assert db.get_habits(user_id) == ["Бег", "Чтение"]
    assert db.get_all_users() == [user_id]

    db.rename_habit(user_id, "Бег", "Пробежка")
    assert db.get_habits(user_id) == ["Пробежка", "Чтение"]

    db.delete_habit(user_id, "Чтение")
    assert db.get_habits(user_id) == ["Пробежка"]


def test_logging_streak_and_undo():
    user_id = 202
    db.add_habit(user_id, "Код")

    assert db.check_habit_logged_today(user_id, "Код") is False
    assert db.get_habit_streak(user_id, "Код") == 0

    db.log_habit(user_id, "Код")
    assert db.check_habit_logged_today(user_id, "Код") is True
    assert db.get_habit_streak(user_id, "Код") == 1
    assert db.get_habit_stats(user_id) == [("Код", 1)]

    db.undo_habit_log(user_id, "Код")
    assert db.check_habit_logged_today(user_id, "Код") is False
    assert db.get_habit_stats(user_id) == []