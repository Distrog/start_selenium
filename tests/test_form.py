from selenium.webdriver.common.by import By


def test_successful_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    username = driver.find_element(By.ID, 'username')
    username.clear()
    username.send_keys("tomsmith")

    password = driver.find_element(By.ID, 'password')
    password.clear()
    password.send_keys("SuperSecretPassword!")

    button = driver.find_element(By.TAG_NAME, 'button')
    button.click()

    flash = driver.find_element(By.ID, 'flash')

    assert "You logged into a secure area" in flash.text


def test_unsuccessful_login(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    username = driver.find_element(By.ID, 'username')
    username.clear()
    username.send_keys("incorrect_username")

    password = driver.find_element(By.ID, 'password')
    password.clear()
    password.send_keys("SuperSecretPassword!")

    button = driver.find_element(By.TAG_NAME, 'button')
    button.click()

    flash = driver.find_element(By.ID, 'flash')

    assert "Your username is invalid!" in flash.text
