# playwright-demo

A small practice project I created to learn Playwright with Python and pytest.
It tests the public [TodoMVC demo app](https://demo.playwright.dev/todomvc/) provided by the Playwright team.

The goal is learning, not completeness: the project is deliberately simple, and I wrote
most of the code by hand to learn the tool properly. I used an AI assistant as a
discussion partner for design questions.

## Stack

- Python 3.12, managed with [uv](https://docs.astral.sh/uv/)
- pytest
- pytest-playwright (Chromium)

## Structure

```
models/todo.py     Page object for the TodoMVC page
conftest.py        pytest fixtures that set up the test state
test_todo.py       The tests
```

## Design

**Page object.** `TodoPage` in `models/todo.py` wraps the page's locators and user
actions (add, toggle, delete, switch view, clear completed). Tests call these actions
and make their own assertions, so the tests read as user scenarios and the locators
live in one place.

**Locators.** Elements are found by user-facing attributes where possible: role and
accessible name (`get_by_role`), placeholder text and `data-testid` attributes, rather
than CSS or XPath selectors.

**Layered fixtures.** The starting state for each test is built from fixtures that
extend each other:

- `empty_todo_page` – the page opened with an empty list
- `todo_page_5_items` – five todos added on top of the empty page
- `todo_page_3_active_2_completed` – two of the five marked as completed

Each test starts from the state it needs, in a fresh browser context, so tests are
independent of each other.

**Web-first assertions.** Assertions use Playwright's `expect`, which waits
automatically until the condition is met. There are no fixed sleeps. Lists are
checked with `to_have_text([...])`, which verifies the count, the order and the text
of every item in one assertion.

## What is tested

- Adding todos, including duplicates, long texts and Nordic characters (ä, ö, å)
- Deleting the first, middle and last todo, and deleting all todos in both directions
- Marking todos completed and checking the "items left" counter, including singular and plural
- The All / Active / Completed views, including URL routing between them
- Completing a todo while in the Active view

## Running the tests

```bash
uv sync
uv run playwright install chromium
uv run pytest
```

Useful options:

```bash
uv run pytest --headed                                      # watch the browser
uv run pytest --tracing retain-on-failure                   # save a trace for failed tests
uv run playwright show-trace test-results/<test>/trace.zip  # open a saved trace
```
