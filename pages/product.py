from locaators.product import product

class product_page:
    def __init__(self, page):
        self.page = page

    def saatnya_belanja(self):
        self.page.get_by_role(product.tombol_produk[0], name=product.tombol_produk[1]).click()

    def cari_barang(self):
        self.page.get_by_placeholder(product.tombol_search[0], exact= product.tombol_search[1]).fill("blue top")

    def klik_search(self):
        self.page.locator(product.submit_search[0]).click()

    def blue_top(self):
        cari_baju = self.page.get_by_text(product.blue_top[0], exact= product.blue_top[1]).first
        cari_baju.wait_for(state="visible")
        return cari_baju.text_content()
