from playwright.sync_api import Page, expect
from Cellphones_AutomationTest_Playwright.PageObjects.login_page import LoginPage
from Cellphones_AutomationTest_Playwright.PageObjects.search_page import SearchPage

def test_login_to_cart(page: Page, account_setup):

# --- Login ---
    Login = LoginPage(page)
    Login.navigate_login_page()
    username, password = account_setup
    Login.account_login(username, password)
    # check tên đăng nhập
    page.wait_for_url("https://cellphones.com.vn/")
    expect(page.locator("//button[@aria-controls='radix-«R5k4rajb»']")).to_have_text("Phát")

# --- Search item ---
    item = "samsung galaxy s25"
    Search = SearchPage(page)
    Search.search_item(item)
    GetText = page.locator("//div[@class = 'product-info-container product-item']").all_text_contents()
    # check 3 item đầu tiên là Samsung S25
    for text in GetText[:3]:
        assert "samsung galaxy s25" in text.lower()

# --- Add 1st Item to Cart ---
    page.locator(".product-info").nth(0).click()
    page.get_by_role("button", name="Thêm vào giỏ").nth(0).click()
    # check notification
    expect(page.get_by_text("Thêm vào giỏ hàng thành công")).to_be_visible()

# --- Check Cart ---
    page.locator("//span[text()='Giỏ hàng']").click()
    first_item = page.locator(".product-name").nth(0).inner_text()
    # check item trong cart
    assert item in first_item.lower()
    # delete item, kiểm tra thông báo
    page.locator(".remove-item").nth(0).click()
    expect(page.get_by_text("Giỏ hàng của bạn đang trống")).to_be_visible()
