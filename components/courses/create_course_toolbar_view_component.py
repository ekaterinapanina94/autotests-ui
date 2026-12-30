from components.base_component import BaseComponent
from playwright.sync_api import Page
from elements.text import Text
from elements.button import Button


class CreateCourseToolBarViewComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)

        self.course_title = Text(page, 'create-course-toolbar-title-text', 'Course title')
        self.course_button = Button(page, 'create-course-toolbar-create-course-button', 'Create button')

    def check_visible(self, is_create_course_disabled=True):
        self.course_title.check_visible()
        self.course_title.check_have_text('Create course')
        self.course_button.check_visible()

        if is_create_course_disabled:
            self.course_button.check_disabled()
        else:
            self.course_button.check_enabled()

    def click_create_button(self):
        self.course_button.click()
