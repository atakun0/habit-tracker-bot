import datetime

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

def test_streak_edge_cases():
    user_id = 303
    habit = "Спорт"
    today = datetime.date.today()

    def insert_dates(days_ago: list[int]):
        conn = db._connect()
        for d in days_ago:
            date_str = (today - datetime.timedelta(days=d)).isoformat()
            conn.execute(
                "INSERT INTO habit_logs (user_id, habit_name, date) VALUES (?, ?, ?)",
                (user_id, habit, date_str),
            )
        conn.commit()
        conn.close()

    # 3 дня подряд (сегодня, вчера, позавчера) + дубль за сегодня
    insert_dates([0, 0, 1, 2])
    assert db.get_habit_streak(user_id, habit) == 3

    # Серия, где последняя отметка была 2 дня назад — должна сброситься в 0
    other_habit = "Медитация"
    conn = db._connect()
    old_date = (today - datetime.timedelta(days=2)).isoformat()
    conn.execute(
        "INSERT INTO habit_logs (user_id, habit_name, date) VALUES (?, ?, ?)",
        (user_id, other_habit, old_date),
    )
    conn.commit()
    conn.close()
    assert db.get_habit_streak(user_id, other_habit) == 0