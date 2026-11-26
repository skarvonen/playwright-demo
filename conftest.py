import pytest
from playwright.sync_api import Page
from models.todo import TodoPage

@pytest.fixture
def empty_todo_page(page: Page) -> TodoPage:
    pom = TodoPage(page)
    pom.navigate()
    return pom

@pytest.fixture
def todo_page_5_items(empty_todo_page: TodoPage) -> TodoPage:
    for n in range(1, 6):
        empty_todo_page.add_todo(f"Do task {n}")
    empty_todo_page.activate_all()
    return empty_todo_page

@pytest.fixture
def todo_page_3_active_2_completed(todo_page_5_items: TodoPage) -> TodoPage:
    todo_texts = todo_page_5_items.get_todo_list().all_inner_texts()
    todo_page_5_items.toggle_todo_by_text(todo_texts[1])
    todo_page_5_items.toggle_todo_by_text(todo_texts[3])
    return todo_page_5_items
