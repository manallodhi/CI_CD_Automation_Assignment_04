
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"


def login(driver):

    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys(PASSWORD)

    driver.find_element(By.ID, "login-button").click()

    wait.until(
        EC.visibility_of_element_located((By.ID, "inventory_container"))
    )


def open_cart(driver):

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    return WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart_list"))
    )


# TC03: Add a named product and open cart

def test_TC03_add_product_to_cart(driver):

    login(driver)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    open_cart(driver)

    product = driver.find_element(
        By.CLASS_NAME, "inventory_item_name"
    )

    quantity = driver.find_element(
        By.CLASS_NAME, "cart_quantity"
    )

    assert product.text == "Sauce Labs Backpack"
    assert quantity.text == "1"


# TC04: Add a product and then remove it

def test_TC04_remove_product_from_cart(driver):

    login(driver)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    ).click()

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.invisibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    open_cart(driver)

    cart_items = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    assert len(cart_items) == 0


# TC12: Add two different products and open cart

def test_TC12_add_two_products(driver):

    login(driver)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-bike-light"
    ).click()

    badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    )

    assert badge.text == "2"

    open_cart(driver)

    products = driver.find_elements(
        By.CLASS_NAME, "inventory_item_name"
    )

    product_names = [product.text for product in products]

    assert "Sauce Labs Backpack" in product_names
    assert "Sauce Labs Bike Light" in product_names


# TC13: Continue shopping and preserve cart contents

def test_TC13_continue_shopping(driver):

    login(driver)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    open_cart(driver)

    driver.find_element(
        By.ID, "continue-shopping"
    ).click()

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "inventory_container")
        )
    )

    badge = driver.find_element(
        By.CLASS_NAME, "shopping_cart_badge"
    )

    remove_button = driver.find_element(
        By.ID, "remove-sauce-labs-backpack"
    )

    assert badge.text == "1"
    assert remove_button.is_displayed()
