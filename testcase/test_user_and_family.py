"""建立用戶及相關設定。"""
# pylint: disable=missing-function-docstring
from services.family_settings import add_member, quit_family
from services.user_settings import add_money, add_user_csv, level_up
from tools.common import read_from_csv

def test_add_user_join_family(driver, csv_file_name, password, family_id):

    # 先改CSV檔名
    users_list = read_from_csv(f"{csv_file_name}.csv", "username")
    phone_num_list = read_from_csv(f"{csv_file_name}.csv", "phonenumber")
    # 記得改密碼
    add_user_csv(driver, users_list, phone_num_list, password)

    # 1. 要先自己成立家族
    # 2. add_member()記得改家族ID
    # 3. 添加成員需先回填csv檔的user id
    input(
        "請注意以下步驟：\n"
        "1. 要先自己成立家族\n"
        "2. 添加成員需先回填 csv 檔的 user id\n\n"
        "按 Enter 繼續..."
    )
    users_id_list = read_from_csv(f"{csv_file_name}.csv", "userid")
    quit_family(driver, users_id_list)
    add_member(driver, family_id, users_id_list)
    assert True

def test_add_money_and_level(driver, csv_file_name):

    user_id_list = read_from_csv(f"{csv_file_name}.csv", "userid")
    # 升等
    level_up(driver, user_id_list)
    # 塞錢
    add_money(driver, user_id_list)

    assert True
