
import pytest
import task_manager
import database


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    db_path = tmp_path / "test_tasks.db"
    monkeypatch.setattr(database, "DB_NAME", str(db_path))
    database.create_table()


def test_add_task(test_db):
    task_manager.add_task("Study for Exam", "2026-10-30")
    tasks = task_manager.view_tasks()

    assert len(tasks) == 1
    assert tasks[0][1] == "Study for Exam"


def test_empty_task_name(test_db):
    with pytest.raises(ValueError):
        task_manager.add_task("", "2026-10-30")


def test_complete_task(test_db):
    task_manager.add_task("Finish Assignment", "2026-10-30")
    task_id = task_manager.view_tasks()[0][0]

    task_manager.complete_task(task_id)

    assert task_manager.view_tasks()[0][3] == 1


def test_delete_task(test_db):
    task_manager.add_task("Read Chapter", "2026-10-30")
    task_id = task_manager.view_tasks()[0][0]

    task_manager.delete_task(task_id)

    assert task_manager.view_tasks() == []

@pytest.mark.parametrize("name", [" ", "   ", "\t", "\n"])
def test_whitespace_task_name(test_db, name):
    with pytest.raises(ValueError):
        task_manager.add_task(name, "2026-12-10")


def test_single_character_task_name(test_db):
    task_manager.add_task("A", "2026-12-10")
    assert task_manager.view_tasks()[0][1] == "A"


def test_long_task_name(test_db):
    name = "A" * 1000
    task_manager.add_task(name, "2026-12-10")
    assert task_manager.view_tasks()[0][1] == name


def test_task_name_with_spaces(test_db):
    task_manager.add_task("  Study Python  ", "2026-12-10")
    assert task_manager.view_tasks()[0][1] == "Study Python"


def test_complete_nonexistent_task(test_db):
    task_manager.complete_task(999)
    assert task_manager.view_tasks() == []


def test_delete_nonexistent_task(test_db):
    task_manager.delete_task(999)
    assert task_manager.view_tasks() == []