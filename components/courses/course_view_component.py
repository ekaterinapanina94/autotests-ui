from components.base_component import BaseComponent
from playwright.sync_api import Page

from components.courses.course_view_menu_component import CourseViewMenuComponent
from elements.text import Text
from elements.image import Image


class CourseViewComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page)

        self.menu = CourseViewMenuComponent(page)

        self.title = Text(page, 'course-widget-title-text', 'Title')
        self.image = Image(page, 'course-preview-image', 'Preview')
        self.max_score = Text(page, 'course-max-score-info-row-view-text', 'Max Score')
        self.min_score = Text(page, 'course-min-score-info-row-view-text', 'Min Score')
        self.estimated_time_text = Text(page, 'course-estimated-time-info-row-view-text', 'Estimated Time')

    def check_visible(self, title: str, index: int, max_score: str, min_score: str, estimated_time: str):
        self.image.check_visible(nth=index)

        self.title.check_visible(nth=index)
        self.title.check_have_text(title, nth=index)

        self.max_score.check_visible(nth=index)
        self.max_score.check_have_text(f'Max score: {max_score}', nth=index)

        self.min_score.check_visible(nth=index)
        self.min_score.check_have_text(f'Min score: {min_score}', nth=index)

        self.estimated_time_text.check_visible(nth=index)
        self.estimated_time_text.check_have_text(f'Estimated time: {estimated_time}', nth=index)
