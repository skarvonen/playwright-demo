from playwright.sync_api import Page, Locator, expect


class TodoPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = self.page.get_by_role("heading", name="todos")
        self.todo_input = self.page.get_by_placeholder("What needs to be done?")
        self.todo_items = self.page.get_by_test_id("todo-item")
        self.todo_count = self.page.get_by_test_id("todo-count")
        self.clear_completed = self.page.get_by_role("button", name="Clear completed")

    def navigate(self, url:str = "https://demo.playwright.dev/todomvc/"):
        self.page.goto(url)
        expect(self.title).to_be_visible()
        
    def add_todo(self, todo_text):
        self.todo_input.fill(todo_text)
        self.todo_input.press("Enter")

    def get_todo_list(self) -> Locator:
        return self.page.get_by_test_id("todo-item")

    def get_last_todo_item(self) -> Locator:
        return self.get_todo_list().last

    def get_todo_by_text(self, text: str) -> Locator:
        return self.todo_items.filter(has_text=text)

    def get_todo_toggle_by_text(self, todo_text):
        todo_item = self.get_todo_by_text(todo_text)
        return todo_item.get_by_role("checkbox", name="Toggle Todo")
    
    def toggle_todo_by_text(self, todo_text):
        self.get_todo_toggle_by_text(todo_text).click()

    def delete_todo_by_text(self, todo_text):
        todo_item = self.get_todo_by_text(todo_text)
        todo_item.hover()
        todo_item.get_by_role("button", name="Delete").click()

    def get_todo_count(self):
        return self.todo_count

    def activate_all(self):
        self.page.get_by_role("link", name="All").click()

    def activate_active(self):
        self.page.get_by_role("link", name="Active").click()

    def activate_completed(self):
        self.page.get_by_role("link", name="Completed").click()

    def click_clear_completed(self):
        self.clear_completed.click()
    