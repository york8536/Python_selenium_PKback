"""測試家族收益功能。"""
# pylint: disable=missing-function-docstring
from services.family_settings import (
    get_family_id,
    get_last_month_balance,
    get_month_income,
    get_month_total_income,
    get_settle_income
)
from services.finance_manage import (
    checkout_family_accounts,
    get_account_id,
    get_family_accounts,
    get_account_status,
)
from services.user_settings import get_user_id
from tools.common import save_to_csv
import config.add_user_config as config


def test_family_income_flow(driver):
    # 取基本資料
    user_id_list = get_user_id(driver, config.ADD_COUNT)
    family_id = get_family_id(driver, user_id_list)

    # 取家族數據
    month_income_table = get_month_income(driver, family_id)
    save_to_csv(month_income_table, "家族月收益.csv") # 家族管理>本月收益>表格
    month_total_income = get_month_total_income(driver, family_id)  #183
    save_to_csv(month_total_income, "當前總收益.csv") # 家族管理>本月收益>總收益
    settle_income_table = get_settle_income(driver, family_id) #177
    save_to_csv(settle_income_table, "結算紀錄.csv") # 家族管理>結算紀錄>表格
    last_month_balance = get_last_month_balance(driver, family_id)
    save_to_csv(last_month_balance, "上月結餘.csv") # 家族管理>結算紀錄>上月結餘
    family_accounts_table = get_family_accounts(driver, family_id)
    save_to_csv(family_accounts_table, "家族結算紀錄.csv") # 財務管理>家族結算紀錄

    if get_account_status(driver, family_id) == '待处理' :
        account_id = get_account_id(driver, family_id) # 財務管理>家族結算紀錄>取得帳務ID
        checkout_family_accounts(driver, account_id) # 財務管理>家族結算紀錄>結清帳款
        get_account_status(driver, family_id)
