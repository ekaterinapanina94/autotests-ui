from components.base_component import BaseComponent
from playwright.sync_api import Page, expect


class CreateCourseToolBarViewComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)

        self.course_title = page.get_by_test_id('create-course-toolbar-title-text')
        self.course_button = page.get_by_test_id('create-course-toolbar-create-course-button')

    def check_visible(self, is_create_course_disabled=True):
        expect(self.course_title).to_be_visible()
        expect(self.course_title).to_have_text('Create course')
        expect(self.course_button).to_be_visible()

        if is_create_course_disabled:
            expect(self.course_button).to_be_disabled()
        else:
            expect(self.course_button).to_be_enabled()

    def click_create_button(self):
        self.course_button.click()
