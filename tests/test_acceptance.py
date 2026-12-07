from pathlib import Path
import pytest
import database
from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "acceptance_test.db"
    monkeypatch.setattr(database, "DB_NAME", str(db_path))
    database.create_table()


def test_student_can_create_and_view_task(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("Submit Assignment")
    app.date_input[0].set_value(
        __import__("datetime").date(2026, 12, 14)
    )
    app.button[0].click().run()

    assert any(
        "Submit Assignment" in str(m.value)
        and "2026-12-14" in str(m.value)
        and "Pending" in str(m.value)
        for m in app.markdown
    )


def test_student_can_complete_task(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("Study for Exam")
    app.button[0].click().run()

    next(b for b in app.button
         if b.label == "Complete").click().run()

    assert any(
        "Study for Exam" in str(m.value)
        and "Completed" in str(m.value)
        for m in app.markdown
    )


def test_student_can_remove_task(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("Read Chapter")
    app.button[0].click().run()

    next(b for b in app.button
         if b.label == "Delete").click().run()

    assert app.info[0].value == "No tasks available."