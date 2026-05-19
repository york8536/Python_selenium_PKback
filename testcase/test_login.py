"""測試登入功能。"""
# pylint: disable=missing-function-docstring
import config.add_user_config as config
from services import login

def test_login_flow(driver):
    # 開啟網站並登入
    login.load_website(driver, config.URL)
    login.pk_back_login(driver, config.ACCOUNT, config.PASSWORD)
