from playwright.sync_api import Page

def test_login(page: Page):
    page.goto("https://app.hectorai.live/")

    page.locator("input[name='email']").first.fill("admin@hectorai.live")
    page.get_by_placeholder("Enter Password").first.fill("HECTOr@2620")
    page.locator("#submit_btn").first.click()

    page.wait_for_timeout(5000)