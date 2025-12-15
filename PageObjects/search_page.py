class SearchPage():
    def __init__(self, page):
        self.page = page

    def search_item(self, item):
        self.page.goto("https://cellphones.com.vn/")

        self.page.get_by_placeholder("Bạn muốn mua gì hôm nay?").fill(item)
        self.page.keyboard.press("Enter")
        self.page.wait_for_url("https://cellphones.com.vn/catalogsearch/result*")

