from locaators.login import login
from locaators.signup import signup
from fixtures.browsers import page

class LoginPage:
    def __init__(self, page):
        self.page = page

    def menuju_halaman_login(self):
        self.page.get_by_role(signup.button_login[0], name=signup.button_login[1]).click()

    def isi_email(self,email):
        self.page.get_by_test_id(login.field_email[0]).fill(email)

    def isi_password(self,password):
        self.page.get_by_test_id(login.field_password[0]).fill(password)

    def klik_login(self):
        self.page.get_by_test_id(login.tombol_login[0]).click()

    def validate_name(self):
        locator = self.page.get_by_text(login.tulisan_nama[0] , exact = login.tulisan_nama[1])
        locator.wait_for(state="visible")
        return locator.text_content()