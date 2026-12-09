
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


# TC09: Verify product details match inventory listing

def test_TC09_product_details(driver):
    login(driver)

    inventory_name = driver.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    inventory_price = driver.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    driver.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).click()

    wait = WebDriverWait(driver, 15)

    details_name = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "inventory_details_name")
        )
    ).text

    details_price = driver.find_element(
        By.CLASS_NAME, "inventory_details_price"
    ).text

    assert details_name == inventory_name
    assert details_price == inventory_price


# TC10: Sort products by price (Low to High)

def test_TC10_sort_price_low_to_high(driver):
    login(driver)

    driver.find_element(
        By.CLASS_NAME, "product_sort_container"
    ).send_keys("Price (low to high)")

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_all_elements_located(
            (By.CLASS_NAME, "inventory_item_price")
        )
    )

    prices = driver.find_elements(
        By.CLASS_NAME, "inventory_item_price"
    )

    price_values = [
        float(price.text.replace("$", ""))
        for price in prices
    ]

    assert price_values == sorted(price_values)


# TC11: Sort products by name (Z to A)

def test_TC11_sort_name_Z_to_A(driver):
    login(driver)

    driver.find_element(
        By.CLASS_NAME, "product_sort_container"
    ).send_keys("Name (Z to A)")

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_all_elements_located(
            (By.CLASS_NAME, "inventory_item_name")
        )
    )

    products = driver.find_elements(
        By.CLASS_NAME, "inventory_item_name"
    )

    product_names = [product.text for product in products]

    assert product_names == sorted(product_names, reverse=True)
