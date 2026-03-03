import re

from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.test_data import BASE_URL, EXPECTED_TITLE, REGISTER_URL, VALID_EMAIL, VALID_PASSWORD, INVALID_EMAIL, \
    INVALID_PASSWORD, SIGNIN_URL


def test_tc01_url_loads(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    expect(page).to_have_url(re.compile(r"guvi.in"))

def test_tc02_page_title(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    expect(page).to_have_title(EXPECTED_TITLE)

def test_tc03_login_button(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    expect(page.locator(HomePage.LOGIN_BUTTON)).to_be_visible()
    home.click_login()
    expect(page).to_have_url(re.compile(r"sign-in"))

def test_tc04_signup_button(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    expect(page.locator(HomePage.SIGNUP_BUTTON)).to_be_visible()
    home.click_signup()
    expect(page).to_have_url(re.compile(r"register"))

def test_tc05_navigate_to_register(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    home.click_signup()
    expect(page).to_have_url(re.compile(r"register"))
    expect( page.locator('//input').first).to_be_visible()

def test_tv06_valid_login(page):
    login= LoginPage(page)
    login.navigate(SIGNIN_URL)
    login.login(VALID_EMAIL, VALID_PASSWORD)
    login.login_button()
    page.wait_for_selector(LoginPage.PRODUCTS, timeout=10000)
    expect(page.locator(LoginPage.PRODUCTS)).to_be_visible()


def test_tv07_invalid_login(page):
    home = HomePage(page)
    user_login = LoginPage(page)
    home.navigate(BASE_URL)
    home.click_login()
    user_login.invalid_login(INVALID_EMAIL,INVALID_PASSWORD)
    user_login.login_button()
    assert page.locator("//div[contains(@class,'invalid-feedback')]").count() > 0, "Error message not displayed"

def test_tc08_menu_items(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    assert page.locator(HomePage.COURSE_MENU).is_visible(), "Courses menu not visible"
    assert page.locator(HomePage.LIVE_CLASS_MENU).is_visible(), "LIVE Classes menu not visible"
    assert page.locator(HomePage.PRACTICE_MENU).is_visible(), "Practice menu not visible"

def test_tc09_smart_widget(page):
    home = HomePage(page)
    home.navigate(BASE_URL)
    page.wait_for_timeout(3000)
    expect(page.locator(HomePage.SMART_WIDGET)).to_be_visible()

def test_tc10_logout(page):
    login = LoginPage(page)
    login.navigate(SIGNIN_URL)
    login.login(VALID_EMAIL, VALID_PASSWORD)
    login.login_button()
    page.wait_for_selector(LoginPage.PRODUCTS, timeout=10000)
    login.profile_avatar()
    login.logout()









