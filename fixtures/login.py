from pages.login import LoginPage
from utils.config import *
from data.login import LOGIN_DATA
import pytest

@pytest.fixture 
def test_login(page):
    login_page = LoginPage(page)
    page.goto(URL_PROD)
    login_page.menuju_halaman_login()
    login_page.isi_email(LOGIN_DATA["valid_user"]["email"])
    login_page.isi_password(LOGIN_DATA["valid_user"]["password"])
    login_page.klik_login()
    return page