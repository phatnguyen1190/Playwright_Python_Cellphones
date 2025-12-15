import time
from Cellphones_AutomationTest_Playwright.PageObjects.search_page import SearchPage
from playwright.sync_api import Page, expect


def test_search(page: Page):
    item = "Iphone 17"

    search = SearchPage(page)
    search.search_item(item)

    get_text = page.locator("//div[@class = 'product-info-container product-item']").all_text_contents()
# check 5 item đầu tiên là iphone 17
    for text in get_text[:5]:
        assert "iphone 17" in text.lower()




