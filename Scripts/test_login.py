import time
import pytest
from playwright.sync_api import Page, expect
from Cellphones_AutomationTest_Playwright.PageObjects.login_page import LoginPage

@pytest.fixture(scope="function")
def test_Web_Login(page: Page, account_setup):
    login = LoginPage(page)
    login.navigate_login_page()
    username,password = account_setup
    login.account_login(username, password)

# Kiểm tra sau khi login có navigate về homepage chứa tên user
    page.wait_for_url("https://cellphones.com.vn/")
    expect(page.locator("//button[@aria-controls='radix-«R5k4rajb»']")).to_have_text("Phát")
    time.sleep(3)
