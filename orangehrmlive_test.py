from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(2)


def delay():
    time.sleep(3)


def start_login():
    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    delay()
    current_url = driver.current_url
    assert "dashboard" in current_url, "Login Test Failed!"
    print("\nLogin Test Passed!")


def wrong_login():
    driver.find_element(By.NAME, "username").clear()
    driver.find_element(By.NAME, "username").send_keys("Wrong")
    driver.find_element(By.NAME, "password").clear()
    driver.find_element(By.NAME, "password").send_keys("uncorrect")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    delay()
    current_url = driver.current_url
    assert "login" in current_url.lower(), "Wrong login Test Failed!"
    print("\nWrong login Test Passed!")


def admin_page_check():
    driver.find_element(By.XPATH, "//*[@id='app']/div[1]/div[1]/aside/nav/div[2]/ul/li[1]/a").click()
    delay()
    current_url = driver.current_url
    assert "admin" in current_url.lower(), "Admin page check test Failed!"
    print("\nAdmin page check test Passed!")
    delay()


def logout():
    driver.find_element(By.XPATH, "//*[@id='app']/div[1]/div[1]/header/div[1]/div[3]/ul/li/span/i").click()
    driver.find_element(By.XPATH, "//*[@id='app']/div[1]/div[1]/header/div[1]/div[3]/ul/li/ul/li[4]/a").click()
    delay()
    current_url = driver.current_url
    assert "login" in current_url.lower(), "Logout test Failed!"
    print("\nLogout test Passed!")
    delay()


wrong_login()
start_login()
admin_page_check()
logout()
driver.quit()
