class LoginPage():
    def __init__(self, page):
        self.page = page


    def navigate_login_page(self):
        self.page.goto("https://cellphones.com.vn/")
        self.page.locator("//button[@aria-haspopup='dialog']", has_text="Đăng nhập").click()
        self.page.get_by_role("button", name="Đăng nhập").click()
        self.page.wait_for_url("https://smember.com.vn/login*")

    def account_login(self, username, password):
        self.page.get_by_placeholder("Nhập số điện thoại của bạn").fill(username)
        self.page.get_by_placeholder("Nhập mật khẩu của bạn").fill(password)
        self.page.locator("//button[text()='Đăng nhập']").click()
