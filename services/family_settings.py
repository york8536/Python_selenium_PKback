"""家族管理。"""
# pylint: disable=missing-function-docstring

import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException, TimeoutException # 錯誤類型搭配except使用
import config.add_user_config as config


# ------------------------------------------------------------------- action
def quit_family(driver, user_id_list): # 踢出家族
    try:
        # 先進入家族成員列表頁面
        driver.get('http://app.pk-live.com/admin/familyuser/index.html')
        
        # 使用 [1:] 避開第一筆資料（會長），並從 1 開始計數
        for i, user_item in enumerate(user_id_list[1:], start=1):
            # 1. 定位 UID 輸入框並填入成員 ID
            # 假設 user_item 直接就是 ID 字串，若 user_item 是列表請改用 user_item[1]
            user_id_input = driver.find_element(By.NAME, "uid")
            user_id_input.clear()
            user_id_input.send_keys(str(user_item)) 

            # 2. 點擊搜尋按鈕
            get_search_btn = driver.find_element(By.CLASS_NAME, "btn-primary")
            get_search_btn.click()
            
            # 稍微等待搜尋結果加載
            time.sleep(1.5)

            try:
                # 3. 執行刪除（踢出）動作
                delete = driver.find_element(By.CLASS_NAME, "btn-danger")
                delete.click()

                confirm = driver.find_element(By.CLASS_NAME, "aui_state_highlight")
                confirm.click()
                
                
                print(f"成功踢出第 {i} 筆: UID {user_item}")
            except NoSuchElementException:
                # 如果搜尋不到該 UID 或沒有刪除按鈕，代表該員已不在家族中
                print(f"第 {i} 筆: UID {user_item} 不在家族中，跳過")

            # 4. 為了維持穩定，每筆處理完畢後稍微停頓
            time.sleep(2)
            
            # 如果搜尋後頁面結構改變，可以考慮重新導向回 index 頁面
            # driver.get('http://app.pk-live.com/admin/familyuser/index.html')

    except Exception as e:
        print(f"quit_family-Error: 執行發生錯誤。錯誤訊息: {e}")


def add_family(driver, user_id_list): # 創建家族
    try:
        driver.get('http://app.pk-live.com/admin/family/add.html')
        family_name = driver.find_element(By.ID, "input-name")
        time.sleep(1)
        family_name.send_keys(f"家族{config.today}")
        user_id = driver.find_element(By.ID, "input-uid")
        user_id.send_keys(user_id_list[0][1])
        summary = driver.find_element(By.ID, "input-briefing")
        summary.send_keys("歡迎加入")
        idcard_number = driver.find_element(By.ID, "input-carded")
        idcard_number.send_keys("A123456789")
        divide = driver.find_element(By.ID, "input-divide_family")
        divide.send_keys("10")
        divide = driver.find_element(By.ID, "input-reason")
        divide.send_keys("AUTO TEST")
        add_family_submit = driver.find_element(By.CLASS_NAME, "btn-primary")
        add_family_submit.click()
        time.sleep(3)
        print("add_family-OK")

    except NoSuchElementException as e:
        print(f"add_family-Error: {e}")


def get_family_id(driver, user_id_list): # 取得家族ID
    try:
        driver.get('http://app.pk-live.com/admin/family/index.html')
        user_id = driver.find_element(By.NAME, "uid")
        user_id.send_keys(user_id_list[0][1])
        search_btn = driver.find_element(By.XPATH, '//input[@type="submit"]')
        search_btn.click()
        family_id = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((
                By.XPATH, '/html/body/div[2]/form[2]/table/tbody/tr/td[1]'))).text
        print(f"get_family_id: {family_id}")
        return family_id
    except NoSuchElementException as e:
        print(f"get_family_id-Error: {e}")


def add_member(driver, family_id, user_id_list): # 新增成員
    try:
        # 如果頁面會跳轉，建議把 driver.get 放進迴圈內，或是確認提交後的行為
        driver.get('http://app.pk-live.com/admin/familyuser/add.html')
        
        # 遍歷清單，跳過第一個（會長）
        # 此時 user_id_list 為 ["ID1", "ID2", "ID3"...]
        for i, user_item in enumerate(user_id_list[1:], start=1):
            
            # 填入家族 ID (如果每次提交後頁面刷新，這行也要在迴圈內)
            family_id_input = driver.find_element(By.ID, "input-familyid")
            family_id_input.clear()
            family_id_input.send_keys(family_id)

            # 填入用戶 ID
            user_id_input = driver.find_element(By.ID, "input-uid")
            user_id_input.clear()
            time.sleep(0.5)
            
            # --- 關鍵修正：直接傳入 user_item ---
            # 因為現在 user_item 就是 "105954" 這樣的字串
            user_id_input.send_keys(user_item)
            
            add_member_submit = driver.find_element(By.XPATH, '//button[@type="submit"]')
            add_member_submit.click()
            
            # 這裡的時間取決於伺服器反應速度，3 秒通常很穩
            time.sleep(3) 
            
            print(f"add_member count: {i}/{len(user_id_list)-1} (Processed ID: {user_item})")
            
            # 如果提交後頁面跳轉回列表，必須重新導向回新增頁面
            if i < len(user_id_list) - 1:
                driver.get('http://app.pk-live.com/admin/familyuser/add.html')

    except NoSuchElementException as e:
        print(f"add_member-Error: 找不到網頁元素，請檢查 XPATH 或 ID 是否正確。錯誤訊息: {e}")


def get_month_income(driver, family_id): # 家族管理>本月收益>表格
    try:
        driver.get(f'http://app.pk-live.com/admin/family/profitmonth/id/{family_id}.html')
        time.sleep(1) # 等畫面刷新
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
        print(f"get_month_income-Error: {e}")
    except TimeoutException as e:
        print(f"get_month_income-OtherError: {e}")


def get_month_total_income(driver, family_id): # 家族管理>本月收益>總收益
    try:
        driver.get(f'http://app.pk-live.com/admin/family/profitmonth/id/{family_id}.html')
        time.sleep(1) # 等畫面刷新
        month_total_income = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "form[name='form1']"))).text
        all_data = [[month_total_income]]
        settle_btn = driver.find_element(By.CLASS_NAME, "btn-primary")
        settle_btn.click()
        print(f'get_month_total_income: {month_total_income}')
        return  all_data
    except NoSuchElementException as e:
        print(f"get_month_total_income-Error: {e}")


def get_settle_income(driver, family_id): # 家族管理>結算紀錄>表格
    try:
        driver.get(f'http://app.pk-live.com/admin/family/settlelist/id/{family_id}.html')
        time.sleep(1) # 等畫面刷新
        rows = WebDriverWait(driver, 5).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "table.table tr")))
        all_data = []
        if len(rows) == 0:
            print("沒有資料")
        else:
            for row in rows:
                cols = row.find_elements(By.CSS_SELECTOR, "th, td")  # 同時抓 th & td
                row_data = [col.text.strip() for col in cols]
                all_data.append(row_data)
            print(f"get_settle_income: {all_data}")
            return all_data

    except NoSuchElementException as e:
        print(f"get_settle_income-Error: {e}")
    except TimeoutException as e:
        print(f"get_settle_income-OtherError: {e}")


def get_last_month_balance(driver, family_id): # 家族管理>結算紀錄>上月結餘
    try:
        driver.get(f'http://app.pk-live.com/admin/family/settlelist/id/{family_id}.html')
        time.sleep(1) # 等畫面刷新
        last_month_balance = driver.find_element(By.CSS_SELECTOR, "form[name='form1']").text
        all_data = [[last_month_balance]]
        print(f'get_month_total_income: {last_month_balance}')
        return  all_data
    except NoSuchElementException as e:
        print(f"get_month_total_income-Error: {e}")


def get_member_income(driver, user_id): # 取得成員收益-目前是壞的取不到資料做不了
    try:
        driver.get(f'http://app.pk-live.com/admin/family/profit/uid/{user_id}.html')
        return
    except NoSuchElementException as e:
        print(f"get_member_income-Error: {e}")
