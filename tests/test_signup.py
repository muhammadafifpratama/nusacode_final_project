from pages.signup import signupage
from utils.config import *
from data.login import LOGIN_DATA

def test_signup(page):
    signup_page = signupage(page)
    page.goto(URL_PROD)
    signup_page.menuju_halaman_login()
    signup_page.isi_nama(LOGIN_DATA["valid_user"]["name"])
    signup_page.isi_email(LOGIN_DATA["valid_user"]["email"])
    signup_page.klik_tombol_signup()
    # page.pause()