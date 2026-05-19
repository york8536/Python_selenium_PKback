"""測試入口點。"""
from services.web_driver import setup_driver, setup_driver_headless
from testcase import test_login, test_user_and_family


driver_headless = setup_driver_headless()
driver = setup_driver()
test_login.test_login_flow(driver)
# -------------------------------------------------------以上勿動

# 填入CSV檔案名稱, 密碼, 家族ID
test_user_and_family.test_add_user_join_family(driver, '菜菜家族', 'qwe123', '244')
# test_user_and_family.test_add_money_and_level(driver, '蛋塔聯盟') # 別亂塞錢



# -------------------------------------------------------以下勿動
input("程式執行完畢，按 Enter 關閉瀏覽器...")
driver.quit()
