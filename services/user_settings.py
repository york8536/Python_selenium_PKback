"""登入。"""
# pylint: disable=missing-function-docstring
import datetime
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException # 錯誤類型搭配except使用
from selenium.webdriver.support.ui import WebDriverWait #顯性等待
from selenium.webdriver.support import expected_conditions as EC


def add_user_csv(driver, user_name_list, phone_num_list, password):
    """
    user_name_list 預期格式: [['SilentGamer72'], ['PixelNinja88'], ...]
    """
    try:
        total_count = len(user_name_list)

        for i, row in enumerate(user_name_list):
            # 1. 每次開始前先前往添加頁面
            driver.get('http://app.pk-live.com/user/admin_index/add.html')
            time.sleep(1)
            # 2. 從 CSV row 取得暱稱
            current_nickname = row

            # --- 填寫手機號碼 (假設使用 config 的基礎號碼 + 編號) ---
            phone_input = driver.find_element(By.XPATH, "/html/body/div[2]/form/div[1]/div/input")
            phone_input.clear()
            # 為了避免重複，建議手機號碼也要根據 i 變動
            phone_input.send_keys(phone_num_list[i])

            # --- 填寫密碼 ---
            pwd_input = driver.find_element(By.XPATH, "/html/body/div[2]/form/div[3]/div/input")
            pwd_input.clear()
            pwd_input.send_keys(password)

            # --- 填寫暱稱 (來自 CSV) ---
            name_input = driver.find_element(By.XPATH, "/html/body/div[2]/form/div[4]/div/input")
            name_input.clear()
            name_input.send_keys(current_nickname)

            # --- 提交 ---
            submit_btn = driver.find_element(By.XPATH, "//*[@id='add-page']/body/div[2]/form/div[9]/div/button")
            submit_btn.click()

            print(f"進度: {i+1}/{total_count} | 已添加暱稱: {current_nickname}")

            # 稍微等待頁面處理完成
            time.sleep(1)

    except NoSuchElementException as e:
        print(f"找不到元素，停止於第 {i+1} 筆: {e}")

def level_up(driver, user_id_list):
    total = len(user_id_list)
    try:
        for index, user_id in enumerate(user_id_list):
            driver.get(f'http://app.pk-live.com/user/admin_index/edit/id/{user_id}.html')  

            # 執行升等
            consumption_input = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.ID, "input-consumption")))
            consumption_input.clear()
            consumption_input.send_keys("10240001")

            driver.find_element(By.CLASS_NAME, "btn-primary").click()

            # 修正後的進度顯示
            print(f"Level up count: {index + 1}/{total} (User: {user_id})")
            time.sleep(0.5)

    except NoSuchElementException as e:
        print(f"Level up 過程中發生錯誤: {e}")


def add_money(driver, user_id_list): # 加錢
    try:
        driver.get('http://app.pk-live.com/admin/manual/add.html')
        for i, user_item in enumerate(user_id_list, start=1):
            user_id_input = driver.find_element(By.ID, "input-touid")
            user_id_input.clear()
            user_id_input.send_keys(user_item)

            money_input = driver.find_element(By.ID, "input-coin")
            money_input.clear()
            money_input.send_keys('999999')

            add_money_submit = driver.find_element(By.CLASS_NAME, "btn-primary")
            add_money_submit.click()
            print(f"add_money count: {i}/{len(user_id_list)}")
            time.sleep(2)
    except NoSuchElementException as e:
        print(f"add_money-Error: {e}")
