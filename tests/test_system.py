from pathlib import Path
import pytest
import database
from streamlit.testing.v1 import AppTest

APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "system_test.db"
    monkeypatch.setattr(database, "DB_NAME", str(db_path))
    database.create_table()


def test_application_loads(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    assert len(app.exception) == 0
    assert app.title[0].value == "Student Task Manager"


def test_add_task_from_ui(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("Prepare Presentation")
    app.button[0].click().run()

    assert len(app.exception) == 0
    assert app.success[0].value == "Task added successfully!"


def test_empty_task_from_ui(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("")
    app.button[0].click().run()

    assert app.error[0].value == "Task name cannot be empty"


def test_complete_and_delete_from_ui(test_db):
    app = AppTest.from_file(str(APP_PATH)).run()

    app.text_input[0].set_value("Finish Project")
    app.button[0].click().run()

    next(b for b in app.button if b.label == "Complete").click().run()

    assert any("Completed" in str(m.value) for m in app.markdown)

    next(b for b in app.button if b.label == "Delete").click().run()

    assert app.info[0].value == "No tasks available."