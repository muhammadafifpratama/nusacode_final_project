from locaators.logout import logout
from locaators.signup import signup

class logoutpage:
    def __init__(self, page):
        self.page = page

    def klik_logout(self):
        self.page.get_by_role(logout.tombol_logout[0], name=logout.tombol_logout[1]).click()

    def cari_tombol_login(self):
        return self.page.get_by_role(signup.button_login[0], name=signup.button_login[1])