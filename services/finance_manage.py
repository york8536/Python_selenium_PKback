"""財務管理。"""
# pylint: disable=missing-function-docstring

import time
from selenium.common.exceptions import NoSuchElementException # 錯誤類型搭配except使用
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ------------------------------------------------------------------- action
def get_family_accounts(driver, family_id): # 財務管理>家族結算紀錄
    try:
        driver.get('http://app.pk-live.com/admin/familyaccounts/index.html')
        time.sleep(1) # 等畫面刷新
        family_id_input = driver.find_element(By.NAME, "family_id")
        family_id_input.clear()
        family_id_input.send_keys(family_id)
        search_btn = driver.find_element(By.XPATH, '//input[@type="submit"]')
        search_btn.click()
        time.sleep(3) # 等表格刷新
        rows = WebDriverWait(driver, 5).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table.table tr")))
        all_data = []
        if len(rows) == 0:
            print("沒有資料")
        else:
            for row in rows:
                cols = row.find_elements(By.CSS_SELECTOR, "th, td")
                row_data = [col.text.strip() for col in cols]
                all_data.append(row_data)
            print(f"get_month_income: {all_data}")
            return all_data

    except NoSuchElementException as e:
        print(f"get_family_accounts-Error: {e}")

def get_account_id(driver, family_id): # 財務管理>家族結算紀錄>取得帳務ID
    try:
        driver.get('http://app.pk-live.com/admin/familyaccounts/index.html')
        family_id_input = driver.find_element(By.NAME, "family_id")
        family_id_input.clear()
        family_id_input.send_keys(family_id)
        search_btn = driver.find_element(By.XPATH, '//input[@type="submit"]')
        search_btn.click()
        time.sleep(1) # 等畫面刷新
        account_id = driver.find_element(By.XPATH, "/html/body/div[2]/form[2]/table/tbody/tr[1]/td[1]").text
        print(account_id)
        return account_id
    except NoSuchElementException as e:
        print(f"get_family_accounts-Error: {e}")


def checkout_family_accounts(driver, account_id): # 財務管理>家族結算紀錄>結清帳款
    try:
        driver.get(f'http://app.pk-live.com/admin/familyaccounts/settle/id/{account_id}.html')
        handling_fee_input = driver.find_element(By.NAME, "handling_fee")
        handling_fee_input.clear()
        handling_fee_input.send_keys('1')
        transaction_number = driver.find_element(By.NAME, "transaction_number")
        transaction_number.clear()
        transaction_number.send_keys('automation')
        handler_input = driver.find_element(By.NAME, "handler")
        handler_input.clear()
        handler_input.send_keys('automation')
        checkout_submit = driver.find_element(By.CLASS_NAME, 'btn-primary')
        checkout_submit.click()
        print("checkout_family_accounts-OK")

    except NoSuchElementException as e:
        print(f"checkout_family_accounts-Error: {e}")

def get_account_status(driver, family_id): # 財務管理>家族結算紀錄>取得帳務狀態
    try:
        driver.get('http://app.pk-live.com/admin/familyaccounts/index.html')
        family_id_input = driver.find_element(By.NAME, "family_id")
        family_id_input.clear()
        family_id_input.send_keys(family_id)
        search_btn = driver.find_element(By.XPATH, '//input[@type="submit"]')
        search_btn.click()
        time.sleep(1) # 等畫面刷新
        account_status = driver.find_element(By.XPATH, "/html/body/div[2]/form[2]/table/tbody/tr[1]/td[12]").text
        print(account_status)
        return account_status
    except NoSuchElementException as e:
        print(f"get_family_accounts-Error: {e}")
