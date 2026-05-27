while True:
    print("Hệ Thống Quản Lý Nội Dung Sản Phẩm Shoppee")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")
    choice = int(input("Mời bạn chọn chức năng: "))

    match choice:
        case 1:
            shop = input("Nhập tên shop: ")
            product = input("Nhập tên sản phẩm: ")
            describe = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục sản phẩm")
            keyword = input("Nhập danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy: ")
            keyword_vip = keyword.strip().split(",")


            print(f"Tên shop :{shop.strip()}")
            print(f"Tên sản phẩm: {product.strip().title()}")
            print(f"Mô tả sản phẩm : {describe.strip()}")
            print(f"Độ dài mô tả sản phẩm : {len(describe)}")
            print(f"Danh mục sản phẩm : {category.strip().lower()}")
            print(f"Danh sách từ khóa : {keyword.strip()}")
            print(f"Số lượng từ khóa tìm kiếm : {len(keyword_vip)}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ thường : {describe.lower()}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa : {describe.upper()}")
        
        case 2:
            print(f"Tên shop ban đầu : {shop}")
            shop_vip = "shop" + shop.strip().lower().replace("","-")
            print(f"Tên shop sau khi được chuyển hóa : {shop_vip}")
        
        case 3:
            discount_code = input("Nhập mã giảm giá: ")
            if discount_code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif not (6 <= len(discount_code) <= 12):
                print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif not discount_code.isupper():
                print("Mã giảm giá phải được viết hoa toàn bộ")
            elif not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("Mã giảm giá hợp lệ")
            
        case 4:
            keyword = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ thay thế: ")

            if "describe" not in locals():
                print("Vui lòng nhập thông tin video trước")
            else:
                new_describe = describe.replace(keyword, replace_word)

                print("Mô tả sau khi thay thế:")
                print(new_describe)

        case 5:
            print("Đang thoát")
            break

        case _:
            print("Lỗi, nhập lại ( 1- 5)")