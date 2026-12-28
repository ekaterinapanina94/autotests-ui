import pytest

from pages.create_course_page import CreateCoursePage
from pages.courses_list_page import CoursesListPage


@pytest.mark.courses
@pytest.mark.regression
def test_create_course(create_course_page: CreateCoursePage, courses_list_page: CoursesListPage):
    create_course_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses/create')
    create_course_page.create_course_toolbar.check_visible(is_create_course_disabled=True)
    create_course_page.image_upload_widget.check_visible(is_image_uploaded=False, identifier='create-course-preview')
    create_course_page.course_form.check_visible(
        title="", description="", estimated_time="", max_score="0", min_score="0")
    create_course_page.create_course_exercises_toolbar.check_visible()
    create_course_page.check_visible_exercises_empty_view()

    create_course_page.image_upload_widget.upload_preview_image('./testdata/files/image.png',
                                                                identifier='create-course-preview')
    create_course_page.image_upload_widget.check_visible(identifier='create-course-preview', is_image_uploaded=True)
    create_course_page.course_form.fill(
        title="Playwright", estimated_time="2 weeks", description="Playwright",
        max_score="100", min_score="10")
    create_course_page.create_course_toolbar.click_create_button()
    courses_list_page.toolbar_view.check_visible()
    courses_list_page.course_view.check_visible(
        title="Playwright", index=0, estimated_time="2 weeks",
        max_score="100", min_score="10")


@pytest.mark.regression
@pytest.mark.courses
def test_empty_courses_list(courses_list_page: CoursesListPage):
    courses_list_page.visit('https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses')
    courses_list_page.navbar.check_visible('username')
    courses_list_page.sidebar.check_visible()
    courses_list_page.toolbar_view.check_visible()
    courses_list_page.check_visible_empty_view()
