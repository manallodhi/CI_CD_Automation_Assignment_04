
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"


def login(driver, username, password=PASSWORD):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "user-name")
        )
    ).send_keys(username)

    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "login-button").click()


# TC01: Login with valid credentials

def test_TC01_valid_login(driver):

    login(driver, "standard_user")

    wait = WebDriverWait(driver, 15)

    inventory = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "inventory_container")
        )
    )

    assert inventory.is_displayed() == False


# TC02: Login with invalid password

def test_TC02_invalid_password(driver):

    login(driver, "standard_user", "wrong_password")

    wait = WebDriverWait(driver, 15)

    error = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert error.is_displayed()
    assert "do not match" in error.text
    assert driver.current_url == BASE_URL


# TC07: Login with locked-out account

def test_TC07_locked_out_user(driver):

    login(driver, "locked_out_user")

    wait = WebDriverWait(driver, 15)

    error = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert error.is_displayed()
    assert "locked out" in error.text
    assert driver.find_element(By.ID, "login-button").is_displayed()


# TC08: Login and logout through the menu

def test_TC08_logout(driver):

    login(driver, "standard_user")

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "inventory_container")
        )
    )

    driver.find_element(By.ID, "react-burger-menu-btn").click()

    logout = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "logout_sidebar_link")
        )
    )

    logout.click()

    login_button = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "login-button")
        )
    )

    assert login_button.is_displayed()
    assert driver.current_url == BASE_URL
