def menu():
    print("1. Hiển thị danh sách tài sản")
    print("2. Khai báo tài sản mới")
    print("3. Cập nhật thời gian khấu hao")
    print("4. Xóa tài sản khỏi danh mục")
    print("5. Tìm kiếm tài sản")
    print("6. Thống kê tài sản")
    print("7. Thoát chương trình")

def validate_input(prompt: str, input_type: str = "string"):
    user_input = input(prompt)
    while True:
        if not user_input:
            print("Dữ liệu không được để trống")
            break
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ")
                continue
    return user_input
    
def show_asset(assets):
    if not assets:
        print("Danh sách rỗng")
        return
    print(f"{"Mã định danh tài sản":<25} | {"Tên tài sản":<25} | {"Phòng ban sử dụng":<20} | {"Giá mua ban đầu":<15} | {"Số năm sử dụng":<15} | {"Số năm thực tế đã khấu hao":<25} | {"Giá trị còn lại":<15} | {"Trạng thái khấu hao tài sản":<20}")
    for asset in assets:
        print(f"{asset.get('id'):<25} | {asset.get('name'):<25} | {asset.get('room'):<20} | {asset.get('price_old'):<15} | {asset.get('year'):<15} | {asset.get('year_depreciation'):<25} | {asset.get('price_new'):<15} | {asset.get('status','Chưa tính toán'):<20}")

def status_asset(status_assets):
    if status_assets == 0:
        return("Mới mua")
    elif status_assets <= 0.3:
        return("Ổn định")
    elif status_assets < 1:
        return("Khấu hao nhanh")
    else:
        return("Hết khấu hao(Chờ thanh lý)")

def add_asset(assets: list[dict]):
    while True:
        id_asset = validate_input("Nhập mã định danh tài sản: ")
        for asset in assets:
            if id_asset.lower() == asset.get("id").lower():
                print("Mã định danh tài sản đã có")
                return
            else:
                name_asset = validate_input("Nhập tên tài sản: ")
                room_asset = validate_input("Nhập phòng ban sử dụng: ")
                price_old_asset = validate_input("Nhập nguyên giá: ", "int")
                year_asset = validate_input("Nhập số năm sử dụng hữu ích: ", "int")
                year_depreciation_asset = validate_input("Nhập số năm đã khấu hao: ", "int")
                avg_year_asset = price_old_asset // year_asset
                price_new_asset = price_old_asset - (avg_year_asset * year_depreciation_asset)
                status_assets = year_depreciation_asset // year_asset
                new_asset = {
                    "id": id_asset,
                    "name": name_asset,
                    "room": room_asset,
                    "price_old": price_old_asset,
                    "year": year_asset,
                    "year_depreciation": year_depreciation_asset,
                    "price_new": price_new_asset,
                    "status": status_asset(status_assets)
                }
                assets.append(new_asset)
                break
        return

def update_asset(assets):
    if not assets:
        print("Danh sách rỗng")
        return
    id_asset = validate_input("Nhập mã định danh tài sản: ")
    for asset in assets:
        if id_asset.lower() == asset.get("id").lower():
            name_asset = validate_input("Nhập tên tài sản: ")
            room_asset = validate_input("Nhập phòng ban sử dụng: ")
            price_old_asset = validate_input("Nhập nguyên giá: ", "int")
            year_asset = validate_input("Nhập số năm sử dụng hữu ích: ", "int")
            year_depreciation_asset = validate_input("Nhập số năm đã khấu hao: ", "int")
            avg_year_asset = price_old_asset // year_asset
            price_new_asset = price_old_asset - (avg_year_asset * year_depreciation_asset)
            status_assets = year_depreciation_asset // year_asset
            asset["id"] = id_asset
            asset["name"] = name_asset
            asset["room"] = room_asset
            asset["price_old"] = price_old_asset
            asset["year"] = year_asset
            asset["year_depreciation"] = year_depreciation_asset
            asset["pice_new"] = price_new_asset
            asset["status"] = status_asset(status_assets)
            print("Đã cập nhật thành công")
            break
    else:
        print("Không tìm thấy tài sản")

def remove_asset(assets):
    if not assets:
        print("Danh sách rỗng")
        return
    id_asset = validate_input("Nhập mã định danh tài sản: ")
    for asset in assets:
        if id_asset.lower() == asset.get("id").lower():
            while True:
                confirm = validate_input("Xác nhận xóa tài sản Y/N")
                try:
                    if confirm.upper() == "Y":
                        assets.remove(asset)
                        print("Đã xóa tài sản thành công")
                        break
                    elif confirm.upper() == "N":
                        print("Không xóa tài sản nữa")
                        break
                except ValueError:
                    print("Chỉ được chọn Y or N")
                    continue
                return
        else:
            print("Không tìm thấy tài sản")

def seach_asset(assets):
    if not assets:
        print("Danh sách rỗng")
        return
    input_asset = validate_input("Nhập mã định danh tài sản: ")
    find_asset = []
    for asset in assets:
        if input_asset.lower() == asset.get("id").lower() or input_asset.lower() in asset.get("name"):
            find_asset.append(asset)
    if not find_asset:
        print("Không tìm thấy sản phẩm")
        return
    else:
        show_asset(find_asset)

def chart_asset(assets):
    asset_new = 0
    asset_stable = 0
    asset_fast = 0
    asset_end = 0
    for asset in assets:
        if asset.get("status") == "Mới mua":
            asset_new +=1
        elif asset.get("status") == "Ổn định":
            asset_stable +=1
        elif asset.get("status") == "Khấu hao nhanh":
            asset_fast +=1
        elif asset.get("status") == "Hết khấu hao(Chờ thanh lý)":
            asset_end +=1
    print(f"Số tài sản mới mua: {asset_new}")
    print(f"Số tài sản ổn định: {asset_stable}")
    print(f"Số tài sản khấu hao nhanh: {asset_fast}")
    print(f"Số tài sản Hết khấu hao: {asset_end}")

def main():
    assets = [
        {"id": "TS001", "name":"Máy tính Dell XPS 15", "room":"Phòng công nghệ","price_old":35000000,"year":5,"year_depreciation":2,"price_new":21000000}
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                show_asset(assets)
            case "2":
                add_asset(assets)
            case "3":
                update_asset(assets)
            case "4":
                remove_asset(assets)
            case "5":
                seach_asset(assets)
            case "6":
                chart_asset(assets)
            case "7":
                print("Đã thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()
            
    