from playwright.sync_api import expect, sync_playwright
import pytest


@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

        email_input = page.get_by_test_id('registration-form-email-input').locator('input')
        email_input.fill('user@gmail.com')

        username_input = page.get_by_test_id('registration-form-username-input').locator('input')
        username_input.fill('username')

        password_input = page.get_by_test_id('registration-form-password-input').locator('input')
        password_input.fill('password')

        registration_button = page.get_by_test_id('registration-page-registration-button')
        registration_button.click()

        page.wait_for_function("() => localStorage.getItem('persist:users')?.includes('user@gmail.com')")
        context.storage_state(path='new-browser-state.json')

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state='new-browser-state.json')
        page = context.new_page()

        page.goto('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses')

        title = page.get_by_test_id('courses-list-toolbar-title-text')
        expect(title).to_be_visible()
        expect(title).to_have_text('Courses')

        results_title = page.get_by_test_id('courses-list-empty-view-title-text')
        expect(results_title).to_be_visible()
        expect(results_title).to_have_text('There is no results')

        empty_icon = page.get_by_test_id('courses-list-empty-view-icon')
        expect(empty_icon).to_be_visible()

        empty_description_text = page.get_by_test_id('courses-list-empty-view-description-text')
        expect(empty_description_text).to_be_visible()
        expect(empty_description_text).to_have_text('Results from the load test pipeline will be displayed here')
