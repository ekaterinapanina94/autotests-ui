from playwright.sync_api import expect, Page
import pytest


@pytest.mark.courses
@pytest.mark.regression
@pytest.mark.usefixtures('initialize_browser_state')
def test_empty_courses_list(chromium_page_with_state: Page):
    chromium_page_with_state.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses')

    title = chromium_page_with_state.get_by_test_id('courses-list-toolbar-title-text')
    expect(title).to_be_visible()
    expect(title).to_have_text('Courses')

    results_title = chromium_page_with_state.get_by_test_id('courses-list-empty-view-title-text')
    expect(results_title).to_be_visible()
    expect(results_title).to_have_text('There is no results')

    empty_icon = chromium_page_with_state.get_by_test_id('courses-list-empty-view-icon')
    expect(empty_icon).to_be_visible()

    empty_description_text = chromium_page_with_state.get_by_test_id('courses-list-empty-view-description-text')
    expect(empty_description_text).to_be_visible()
    expect(empty_description_text).to_have_text('Results from the load test pipeline will be displayed here')
