saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active",
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active",
    },
]

while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
Nhập lựa chọn từ (1-7): """)
    print()

    match choice:
        case "1":
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
                continue

            print("Danh sách sổ tiết kiệm:")
            for index, item in enumerate(saving_accounts, start=1):
                print(
                    f"{index}. Mã sổ: {item['account_id']} | Khách hàng: {item['customer_name']} | Số tiền gửi: {item['balance']} | Kỳ hạn: {item['term_months']} tháng | Lãi suất: {item['interest_rate']}%/năm | Trạng thái: {item['status']}"
                )
        case "2":
            new_account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            for item in saving_accounts:
                if item["account_id"] == new_account_id:
                    print("Đã có mã sổ tiết kiệm này vui lòng nhập mã khác")
                    continue

            new_customer_name = input("Nhập tên khách hàng: ").strip()
            if new_customer_name == "" or new_account_id.isspace():
                print("Tên người dùng không được để trống")
                continue

            new_balance = input("Nhập số tiền gửi: ")
            if not new_balance.isdigit() or int(new_balance) <= 0:
                print("Số tiền gửi phải là số nguyên dương")
                continue
            new_balance = int(new_balance)

            new_term_months = input("Nhập kỳ hạn gửi theo tháng: ")
            if not new_term_months.isdigit() or int(new_term_months) <= 0:
                print("Kỳ hạn phải là số nguyên dương")
                continue
            new_term_months = int(new_term_months)

            new_interest_rate = input("Nhập lãi suất năm: ")
            if float(new_interest_rate) <= 0:
                print("Lãi suất theo năm phải lớn hơn 0")
                continue
            new_interest_rate = float(new_interest_rate)

            saving_accounts.append(
                {
                    "account_id": new_account_id,
                    "customer_name": new_customer_name,
                    "balance": new_balance,
                    "term_months": new_term_months,
                    "interest_rate": new_interest_rate,
                    "status": "active",
                }
            )
        case "3":
            update_account_id = (
                input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            )
            found = False
            for item in saving_accounts:
                if (
                    item["account_id"] == update_account_id
                    and item["status"] == "active"
                ):
                    found = True
                    update_customer_name = input("Nhập tên khách hàng mới: ").strip()
                    if update_customer_name == "" or update_customer_name.isspace():
                        print("Tên người dùng không được để trống")
                        continue

                    update_balance = input("Nhập số tiền gửi mới: ")
                    if not update_balance.isdigit() or int(update_balance) <= 0:
                        print("Số tiền gửi phải là số nguyên dương")
                        continue

                    update_term_months = input("Nhập kỳ hạn gửi mới theo tháng: ")
                    if not update_term_months.isdigit() or int(update_term_months) <= 0:
                        print("Kỳ hạn phải là số nguyên dương")
                        continue

                    update_interest_rate = input("Nhập lãi suất mới: ")
                    if float(update_interest_rate) <= 0:
                        print("Lãi suất theo năm phải lớn hơn 0")
                        continue
                    item["customer_name"] = update_customer_name
                    item["balance"] = int(update_balance)
                    item["term_months"] = int(update_term_months)
                    item["interest_rate"] = float(update_interest_rate)
                    print("Cập nhật sổ tiết kiệm thành công!")
                    break
            if not found:
                print(
                    "Không tìm thấy sổ tiết kiệm với mã đã nhập hoặc sổ đã bị tất toán"
                )
                continue
        case "4":
            delete_account_id = (
                input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            )
            found = False
            for item in saving_accounts:
                if item["account_id"] == delete_account_id:
                    found = True
                    item["status"] = "closed"
                    print("Tất toán sổ tiết kiệm thành công!")
                    break
            if not found:
                print("Không tìm thấy sổ tiết kiệm với mã đã nhập")
                continue
        case "5":
            total_account_id = (
                input("Nhập mã số tiết kiệm cần tính lãi: ").strip().upper()
            )
            total_interest = 0
            total_amount_due = 0
            found = False
            for item in saving_accounts:
                if (
                    item["account_id"] == total_account_id
                    and item["status"] == "active"
                ):
                    found = True
                    total_interest = (
                        item["balance"]
                        * (item["interest_rate"] / 100)
                        * (item["term_months"] / 12)
                    )
                    total_amount_due = item["balance"] + total_interest
                    print(f"Số tiền lãi dự kiến: {total_interest:,.0f}")
                    print(f"Tổng tiền gốc và lãi: {total_amount_due:,.0f}")
                    break
            if not found:
                print("Không tìm thấy sổ tiết kiệm với mã đã nhập")
                continue

        case "6":
            check_account_id = (
                input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            )
            actual_interest = 0
            actual_amount_due = 0
            found = False
            for item in saving_accounts:
                if (
                    item["account_id"] == check_account_id
                    and item["status"] == "active"
                ):
                    found = True
                    actual_months = input("Nhập số tháng thực gửi: ")
                    if not actual_months.isdigit() or int(actual_months) <= 0:
                        print("Số tháng thực gửi không hợp lệ")
                        continue
                    elif int(actual_months) < item["term_months"]:
                        actual_interest = (
                            item["balance"] * (0.5 / 100) * (actual_months / 12)
                        )
                        actual_amount_due = item["balance"] + actual_interest
                        print(f"Số tiền lãi thực nhận: {actual_interest:,.0f}")
                        print(f"Tổng tiền thực nhận: {actual_amount_due:,.0f}")
                        break
                    else:
                        print("Quý khách đủ điều kiện hưởng lãi đúng hạn")
                        actual_interest = (
                            item["balance"]
                            * (item["interest_rate"] / 100)
                            * (actual_months / 12)
                        )
                        actual_amount_due = item["balance"] + actual_interest
                        print(f"Số tiền lãi thực nhận: {actual_interest:,.0f}")
                        print(f"Tổng tiền thực nhận: {actual_amount_due:,.0f}")
                        break

            if not found:
                print("Không tìm thấy sổ tiết kiệm với mã đã nhập")
                continue

        case "7":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")
