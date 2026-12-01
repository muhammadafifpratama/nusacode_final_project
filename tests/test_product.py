from pages.product import product_page
from playwright.sync_api import expect

def test_product(test_login,page):
    checkout = product_page(test_login)
    checkout.saatnya_belanja()
    checkout.cari_barang()
    checkout.klik_search()
    # checkout.blue_top()
    # expect(checkout.blue_top()).to_be_visible()
    # print(checkout.blue_top().text_content())
    # page.pause()
    nama_baju = checkout.blue_top()
    assert nama_baju == "Blue Top"
    print(nama_baju)
