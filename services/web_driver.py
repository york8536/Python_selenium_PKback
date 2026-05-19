"""WebDriver 設定模組。"""
# pylint: disable=missing-function-docstring
import sys
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
from selenium.common.exceptions import WebDriverException # 錯誤類型搭配except使用

# ------------------------------------------------------------------- action
def setup_driver(): # 建立ChromeDriver並套用基礎設定
    try:
        options = Options()

        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
        options.add_experimental_option("prefs", prefs)  # 關閉密碼儲存提示

        # options.executable_path = "D:/chromedriver.exe"  # 設定ChromeDriver路徑
        # options.add_argument("--auto-open-devtools-for-tabs")  # 開啟F12
        options.add_experimental_option('useAutomationExtension', False) # 停用Automation Extension
        options.add_experimental_option(
            "excludeSwitches", ['enable-automation']) # 排除 enable-automation 開關

        driver = webdriver.Chrome(options=options) # 建立ChromeDriver實例
        driver.maximize_window() # 視窗最大化
        driver.implicitly_wait(5)  # 設置隱性等待
        sys.stdout.reconfigure(encoding='utf-8') # 套用UTF-8編碼 輸出中文用
        return driver
    except WebDriverException as e:
        print(f"ChromeDriver設定異常: {e}")
        return None

def setup_driver_headless(): # 無頭模式
    try:
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_experimental_option('useAutomationExtension', False)
        options.add_experimental_option("excludeSwitches", ['enable-automation'])

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(5)
        sys.stdout.reconfigure(encoding='utf-8')
        return driver

    except WebDriverException as e:
        print(f"ChromeDriver 設定異常: {e}")
        return None
