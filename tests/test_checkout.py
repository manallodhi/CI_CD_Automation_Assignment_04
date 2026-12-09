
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


def add_product(driver, product_id):

    driver.find_element(
        By.ID, f"add-to-cart-{product_id}"
    ).click()


def start_checkout(driver):

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart_list"))
    )

    driver.find_element(
        By.ID, "checkout"
    ).click()

    wait.until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    )


def enter_customer_details(driver):

    driver.find_element(By.ID, "first-name").send_keys("Manal")

    driver.find_element(By.ID, "last-name").send_keys("Lodhi")

    driver.find_element(By.ID, "postal-code").send_keys("75000")



# TC05: Checkout with a missing required field

def test_TC05_checkout_missing_field(driver):

    login(driver)

    add_product(driver, "sauce-labs-backpack")

    start_checkout(driver)

    wait = WebDriverWait(driver, 15)

    driver.find_element(By.ID, "first-name").send_keys("Manal")
    driver.find_element(By.ID, "last-name").send_keys("Lodhi")

    # Leave postal code empty intentionally

    continue_button = wait.until(
        EC.element_to_be_clickable((By.ID, "continue"))
    )

    continue_button.click()

    error = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert "Postal Code is required" in error.text

    assert driver.find_element(
        By.ID, "first-name"
    ).is_displayed()




# TC06: Complete checkout successfully

def test_TC06_complete_checkout(driver):

    login(driver)

    add_product(driver, "sauce-labs-backpack")

    start_checkout(driver)

    enter_customer_details(driver)

    driver.find_element(By.ID, "continue").click()

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "checkout_summary_container")
        )
    )

    driver.find_element(By.ID, "finish").click()

    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    )

    assert confirmation.text == "Thank you for your order!"


# TC14: Verify subtotal, tax and total

def test_TC14_checkout_price_calculation(driver):

    login(driver)

    add_product(driver, "sauce-labs-backpack")

    add_product(driver, "sauce-labs-bike-light")

    start_checkout(driver)

    enter_customer_details(driver)

    driver.find_element(By.ID, "continue").click()

    wait = WebDriverWait(driver, 15)

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "checkout_summary_container")
        )
    )

    item_prices = driver.find_elements(
        By.CLASS_NAME, "inventory_item_price"
    )

    prices = [
        float(price.text.replace("$", ""))
        for price in item_prices
    ]

    calculated_subtotal = sum(prices)

    subtotal = float(
        driver.find_element(
            By.CLASS_NAME, "summary_subtotal_label"
        ).text.split("$")[1]
    )

    tax = float(
        driver.find_element(
            By.CLASS_NAME, "summary_tax_label"
        ).text.split("$")[1]
    )

    total = float(
        driver.find_element(
            By.CLASS_NAME, "summary_total_label"
        ).text.split("$")[1]
    )

    assert round(calculated_subtotal, 2) == subtotal

    assert round(subtotal + tax, 2) == total


# TC15: Cancel checkout and return to cart


# TC15: Cancel checkout and return to cart

def test_TC15_cancel_checkout(driver):

    login(driver)

    add_product(driver, "sauce-labs-backpack")

    start_checkout(driver)

    # Cancel checkout
    driver.find_element(By.ID, "cancel").click()

    wait = WebDriverWait(driver, 15)

    # Wait for cart page to appear
    cart = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_list")
        )
    )

    # Verify selected product is still present
    product_name = cart.find_element(
        By.CLASS_NAME, "inventory_item_name"
    )

    assert product_name.text == "Sauce Labs Backpack"

    # Verify cart contains exactly one item
    cart_items = driver.find_elements(
        By.CLASS_NAME, "cart_item"
    )

    assert len(cart_items) == 1
