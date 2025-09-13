#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=======================================
     Tool Novelah Auto Xu
=======================================
Youtube : dangmoithu1
Bản quyền: Gia Huy
Zalo    : 0374941475
---------------------------------------
"""

import os
import json
import time
import random
import requests
from cryptography.fernet import Fernet

DATA_FILE = "novelah_data.json"
KEY_FILE = "novelah.key"

# ==============================
# Tạo / load key mã hóa
# ==============================
def load_key():
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
    else:
        with open(KEY_FILE, "rb") as f:
            key = f.read()
    return key

fernet = Fernet(load_key())
# ==============================

# Lưu dữ liệu (ID, url, API) vào file
def save_data(data):
    enc = fernet.encrypt(json.dumps(data).encode())
    with open(DATA_FILE, "wb") as f:
        f.write(enc)

# Load dữ liệu đã lưu
def load_data():
    if not os.path.exists(DATA_FILE):
        return None
    with open(DATA_FILE, "rb") as f:
        enc = f.read()
    try:
        return json.loads(fernet.decrypt(enc).decode())
    except:
        return None

# Fake request cày xu (demo)
def cay_xu(user_id, url, api):
    while True:
        xu = random.randint(1, 5)  # Giả lập số xu
        print(f"Cày xu cho ID {user_id}... +{xu} xu")
        time.sleep(random.randint(2, 5))

def menu():
    print("________________________")
    print("|      Tool Novelah     |")
    print("|_______________________|")
    print("Youtube: dangmoithu1")
    print("Bản quyền: Gia Huy")
    print("Zalo: 0374941475")
    print("---------------------------------------")

def main():
    menu()
    data = load_data()

    if data:
        print("Đã tìm thấy tài khoản lưu trước đó!")
        print(f"ID: {data['id']}")
        print(f"URL: {data['url']}")
        print(f"API: {data['api']}")
        use_old = input("Dùng lại (Y/N)? ").strip().upper()
        if use_old == "Y":
            user_id = data["id"]
            url = data["url"]
            api = data["api"]
        else:
            user_id = input("Nhập ID: ").strip()
            url = input("Nhập URL: ").strip()
            api = input("Nhập API: ").strip()
            save_data({"id": user_id, "url": url, "api": api})
    else:
        user_id = input("Nhập ID: ").strip()
        url = input("Nhập URL: ").strip()
        api = input("Nhập API: ").strip()
        save_data({"id": user_id, "url": url, "api": api})

    choice = input("Chọn Y để cày xu, N để thoát: ").strip().upper()
    if choice == "Y":
        cay_xu(user_id, url, api)  # ✅ sửa lỗi url bị tách dòng
    else:
        print("Thoát tool!")

if __name__ == "__main__":
    main()
