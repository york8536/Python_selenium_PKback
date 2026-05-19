"""登入。"""
# pylint: disable=missing-function-docstring

from selenium.common.exceptions import NoSuchElementException, WebDriverException # 錯誤類型搭配except使用
from selenium.webdriver.common.by import By

# ------------------------------------------------------------------- action
def load_website(driver, url): # 開啟網頁
    try:
        driver.get(url) # 開啟網址
    except WebDriverException as e:
        print(f"開啟網頁時發生錯誤: {e}")
        return None

def pk_back_login(driver, account, password): # 登入
    try:
        driver.find_element(By.ID, "input_username").send_keys(account)
        driver.find_element(By.ID, "input_password").send_keys(password)
        input("請手動輸入驗證碼後，按 Enter 繼續...") # 手動輸入驗證碼
        # driver.find_element(By.CLASS_NAME, "btn-primary").click() # 點登入
        driver.find_element(By.CLASS_NAME, "navbar-brand")
        print('pk_back_login-OK')
    except NoSuchElementException as e:
        print(f"pk_back_login-Error: {e}")
