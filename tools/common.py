"""通用工具。"""
# pylint: disable=missing-function-docstring
import csv
import os

def save_to_csv(my_data, filename):  # 存csv
    # 確保 data 資料夾存在
    if not os.path.exists("data"):
        os.makedirs("data")  
    with open(f"data/{filename}", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerows(my_data)
    print(f"save_to_csv: {filename}")

def read_from_csv(filename, target_header=None):
    """
    優化後的 CSV 讀取函式
    """
    my_data = []
    
    # 邏輯 1: 自動檢查檔案路徑，如果 filename 已經包含路徑就不再補 data/
    if os.path.exists(filename):
        path = filename
    else:
        path = f"data/{filename}"

    try:
        # 加上 errors='replace' 防止因特殊字元導致的解析錯誤
        with open(path, "r", encoding="utf-8-sig", errors='replace') as f:
            # 使用 DictReader 處理標頭
            reader = csv.DictReader(f)

            for row in reader:
                # 邏輯 2: 徹底檢查空行，DictReader 產生的 row 至少會包含 keys
                if not row or not any(row.values()):
                    continue

                if target_header:
                    # 邏輯 3: 確保標頭存在且該行對應的值不是 None
                    if target_header in row:
                        val = row[target_header]
                        if val is not None:
                            my_data.append(val.strip()) # 自動去掉前後空白
                    else:
                        print(f"錯誤：在檔案 {filename} 中找不到標頭 '{target_header}'")
                        return []
                else:
                    # 情況 B: 回傳完整的字典清單
                    my_data.append(row)

        if my_data:
            print(f"成功讀取: {path} (共 {len(my_data)} 筆資料)")
        else:
            print(f"警告：檔案 {path} 已讀取，但內容為空。")

    except FileNotFoundError:
        print(f"錯誤：找不到檔案，請確認路徑正確: {path}")
    except Exception as e:
        print(f"讀取 CSV 時發生預期外錯誤: {e}")

    return my_data

