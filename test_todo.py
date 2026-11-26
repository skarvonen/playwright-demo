from playwright.sync_api import Page, expect
from models.todo import TodoPage
import random
import string
import re


def test_add_two_todos_to_empty_page(empty_todo_page: TodoPage):
    empty_todo_page.add_todo("Task 1")
    expect(empty_todo_page.get_last_todo_item()).to_have_text("Task 1")
    empty_todo_page.add_todo("Task 2")
    expect(empty_todo_page.get_last_todo_item()).to_have_text("Task 2")


def test_add_new_todo_to_list(todo_page_5_items: TodoPage):
    todo_page_5_items.add_todo("Another task")
    expect(todo_page_5_items.get_todo_by_text("Another task")).to_be_visible()


def test_delete_last_todo_item(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    todo_item_to_delete = todo_items.pop(-1)
    todo_page_5_items.delete_todo_by_text(todo_item_to_delete)
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)


def test_delete_first_todo_item(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    todo_item_to_delete = todo_items.pop(0)
    todo_page_5_items.delete_todo_by_text(todo_item_to_delete)
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)


def test_delete_middle_todo_item(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    todo_item_to_delete = todo_items.pop(2)
    todo_page_5_items.delete_todo_by_text(todo_item_to_delete)
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)


def test_delete_all_todo_items_descendic(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    while todo_items:
        todo_item_to_delete = todo_items.pop()
        todo_page_5_items.delete_todo_by_text(todo_item_to_delete)
        expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)


def test_delete_all_todo_items_ascendic(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    while todo_items:
        todo_item_to_delete = todo_items.pop(0)
        todo_page_5_items.delete_todo_by_text(todo_item_to_delete)
        expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)


def test_mark_last_todo_item_done(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    nr_of_todos = len(todo_items)
    todo_item_to_mark_done = todo_items[-1]
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos} items left")
    todo_page_5_items.toggle_todo_by_text(todo_item_to_mark_done)
    expect(todo_page_5_items.get_todo_toggle_by_text(todo_item_to_mark_done)).to_be_checked()
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos-1} items left")


def test_mark_first_todo_item_done(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    nr_of_todos = len(todo_items)
    todo_item_to_mark_done = todo_items[0]
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos} items left")
    todo_page_5_items.toggle_todo_by_text(todo_item_to_mark_done)
    expect(todo_page_5_items.get_todo_toggle_by_text(todo_item_to_mark_done)).to_be_checked()
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos-1} items left")


def test_mark_middle_todo_item_done(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    nr_of_todos = len(todo_items)
    todo_item_to_mark_done = todo_items[2]
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos} items left")
    todo_page_5_items.toggle_todo_by_text(todo_item_to_mark_done)
    expect(todo_page_5_items.get_todo_toggle_by_text(todo_item_to_mark_done)).to_be_checked()
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos-1} items left")


def test_mark_all_todo_items_done_one_by_one(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    nr_of_todos = len(todo_items)
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos} items left")
    i = 0
    for todo_item in todo_items:
        i += 1
        todo_page_5_items.toggle_todo_by_text(todo_item)
        expect(todo_page_5_items.get_todo_toggle_by_text(todo_item)).to_be_checked()
        expect(todo_page_5_items.get_todo_count()).to_have_text(f"{nr_of_todos-i} item{'' if (nr_of_todos-i) == 1 else 's'} left")


def test_views_when_only_active_tasks(todo_page_5_items: TodoPage):
    todo_page_5_items.activate_all()
    expect(todo_page_5_items.page).to_have_url(re.compile(r".*/#/"))
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"5 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_count(5)
    todo_page_5_items.activate_active()
    expect(todo_page_5_items.page).to_have_url(re.compile(r".*/#/active"))
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"5 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_count(5)
    todo_page_5_items.activate_completed()
    expect(todo_page_5_items.page).to_have_url(re.compile(r".*/#/completed"))
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"5 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_count(0)
    todo_page_5_items.activate_all()
    expect(todo_page_5_items.page).to_have_url(re.compile(r".*/#/"))
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"5 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_count(5)


def test_views_when_active_and_completed_tasks(todo_page_3_active_2_completed: TodoPage):
    todo_page_3_active_2_completed.activate_all()
    todo_items = todo_page_3_active_2_completed.get_todo_list().all_inner_texts()
    expect(todo_page_3_active_2_completed.get_todo_count()).to_have_text(f"3 items left")
    expect(todo_page_3_active_2_completed.get_todo_list()).to_have_count(5)
    expect(todo_page_3_active_2_completed.get_todo_list()).to_have_text(todo_items)
    todo_page_3_active_2_completed.activate_active()
    expect(todo_page_3_active_2_completed.get_todo_count()).to_have_text(f"3 items left")
    expect(todo_page_3_active_2_completed.get_todo_list()).to_have_count(3)
    expect(todo_page_3_active_2_completed.get_todo_list()).to_have_text((todo_items[0], todo_items[2], todo_items[4]))
    todo_page_3_active_2_completed.activate_completed()
    expect(todo_page_3_active_2_completed.get_todo_count()).to_have_text(f"3 items left")
    expect(todo_page_3_active_2_completed.get_todo_list()).to_have_count(2)
    expect(todo_page_3_active_2_completed.get_todo_list()).to_have_text((todo_items[1], todo_items[3]))
    

def test_complete_task_in_active_view(todo_page_5_items: TodoPage):
    todo_items = todo_page_5_items.get_todo_list().all_inner_texts()
    todo_page_5_items.activate_active()
    expect(todo_page_5_items.page).to_have_url(re.compile(r".*/#/active"))
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"5 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)
    todo_page_5_items.toggle_todo_by_text(todo_items[0])
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"4 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items[1:])
    todo_page_5_items.activate_completed()
    expect(todo_page_5_items.page).to_have_url(re.compile(r".*/#/complete"))
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"4 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items[0])
    todo_page_5_items.activate_all()
    expect(todo_page_5_items.get_todo_count()).to_have_text(f"4 items left")
    expect(todo_page_5_items.get_todo_list()).to_have_text(todo_items)    


def test_add_one_new_todo(empty_todo_page: Page):
    add_single_todo(empty_todo_page)


def test_add_multiple_new_todo(empty_todo_page: Page):
    todo_texts = []
    for _ in range(5):
        todo_texts.append(get_new_todo_sentence())
        empty_todo_page.add_todo(todo_texts[-1])
        for todo_text in todo_texts:
            expect(empty_todo_page.get_todo_list()).to_have_text(todo_texts)


def test_add_long_todo(empty_todo_page: Page):
    add_single_todo(empty_todo_page, words=100)


def test_add_short_todo(empty_todo_page: Page):
    todo_text = "A"
    empty_todo_page.add_todo(todo_text)
    expect(empty_todo_page.get_todo_by_text(todo_text)).to_be_visible()


def test_add_scandinavian_characters_todo(empty_todo_page: Page):
    add_single_todo(empty_todo_page, char_set="äöåÄÖÅ")


def test_same_todo_multiple_times(empty_todo_page: Page):
    todo_text = get_new_todo_sentence()
    empty_todo_page.add_todo(todo_text)
    expect(empty_todo_page.get_todo_list()).to_have_text(todo_text)
    empty_todo_page.add_todo(todo_text)
    expect(empty_todo_page.get_todo_list()).to_have_text((todo_text, todo_text))
    empty_todo_page.add_todo(todo_text)
    expect(empty_todo_page.get_todo_list()).to_have_text((todo_text, todo_text, todo_text))
    empty_todo_page.add_todo(todo_text)
    expect(empty_todo_page.get_todo_list()).to_have_text((todo_text, todo_text, todo_text, todo_text))        


def add_single_todo(todo_page: TodoPage, char_set=None, words=None):
    todo_text = get_new_todo_sentence(words, char_set)
    todo_page.add_todo(todo_text)
    expect(todo_page.get_todo_by_text(todo_text)).to_be_visible()


def get_new_todo_sentence(words: int|None = None, char_set: str|None = None) -> str:
    words = random.randint(3, 10) if words is None else words
    char_set = string.ascii_letters + string.digits if char_set is None else char_set
    sentence_words = []
    for _ in range(words):
        word_length = random.randint(2, 10)
        sentence_words.append("".join(random.choices(char_set, k=word_length)))
    return " ".join(sentence_words) + "."
