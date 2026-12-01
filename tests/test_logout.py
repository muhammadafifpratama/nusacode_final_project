from pages.logout import logoutpage
from playwright.sync_api import expect

def test_logout(test_login,page):
    logout_page = logoutpage(test_login)
    logout_page.klik_logout()
    expect(logout_page.cari_tombol_login()).to_be_visible()
    # page.pause()