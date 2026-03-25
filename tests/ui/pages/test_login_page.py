import pytest
from constants.ui.messages import LoginMessages


class TestLoginPage:

    @pytest.mark.parametrize(
        "username, password",
        [
            ("standard_user", "secret_sauce"),
            ("visual_user", "secret_sauce"),
        ])
    def test_login_with_correct_credentials(self, pages, username, password):
        pages.login_page.open()
        pages.login_page.login(username, password)
        pages.home_page.has_expected_url()
        pages.home_page.product_list.is_visible()

    @pytest.mark.parametrize(
        "username, password, error_message",
        [
            ("test_user", "", LoginMessages.PASSWORD_REQUIRED),
            ("", "test_password", LoginMessages.USERNAME_REQUIRED),
            ("", "", LoginMessages.USERNAME_REQUIRED)
        ]
    )
    def test_login_requires_username_and_password(
            self,
            pages,
            username,
            password,
            error_message
    ):
        pages.login_page.open()
        pages.login_page.login(username, password)
        pages.login_page.error_message_has_text(error_message)
