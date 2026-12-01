from locaators.signup import signup
from fixtures.browsers import page

class signupage:
    def __init__(self, page):
        self.page = page

    def menuju_halaman_login(self):
        self.page.get_by_role(signup.button_login[0], name=signup.button_login[1]).click()

    def isi_nama(self,nama):
        self.page.get_by_test_id(signup.field_nama[0]).fill(nama)

    def isi_email(self,email):
        self.page.get_by_test_id(signup.field_email[0]).fill(email)

    def klik_tombol_signup(self):
        self.page.get_by_test_id(signup.button_signup[0]).click()
        