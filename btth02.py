# PHÂN TÍCH VÀ THIẾT KẾ
# Phân tích sort(key=...)
# key dùng để xác định tiêu chí sắp xếp
# trong bài này trả về (-rating, price)
# dùng -rating để sản phẩm có rating cao đứng trước
# nếu rating bằng nhau thì xét tiếp price
# giá thấp hơn sẽ đứng trước

# Phân tích reduce()
# reduce() thực hiện cộng dồn các giá trị trong danh sác
# kết quả của lần cộng trước sẽ được dùng cho lần cộng tiếp theo
# cho đến khi hết danh sách và trả về tổng cuối cùng

# TRIỂN KHAI CODE
import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels(product_list):
    print("\n--- DANH SÁCH TEM NHÃN ---")

    for product in product_list:
        try:
            data = product.split("-")

            code = data[0]
            name = data[1]
            price = int(data[2])
            rating = data[3]

            info = {
                "code": f"{code:<10}",
                "name": f"{name:<20}",
                "price": f"{price:,}",
                "rating": rating
            }

            template = (
                "Mã: {code} | "
                "Tên: {name} | "
                "Giá: {price} VND | "
                "Rating: {rating}*"
            )

            print(template.format_map(info))

        except IndexError:
            print(f"Bỏ qua sản phẩm {product.split('-')[0]} do sai cấu trúc dữ liệu")

        except ValueError:
            print(f"Bỏ qua sản phẩm {product.split('-')[0]} do dữ liệu không hợp lệ")


def get_sort_key(product):
    data = product.split("-")

    rating = float(data[3])
    price = int(data[2])

    return (-rating, price)


def sort_products(product_list):
    try:
        product_list.sort(key=get_sort_key)

        print("\n--- SẮP XẾP SẢN PHẨM ---")
        print("Đã sắp xếp thành công! Cập nhật danh sách:")

        for index, product in enumerate(product_list, start=1):
            print(f"{index}. {product}")

    except (IndexError, ValueError):
        print("Không thể sắp xếp do dữ liệu bị lỗi!")


def calculate_total_inventory(product_list):
    prices = []

    for product in product_list:
        try:
            data = product.split("-")

            if data[2].isdigit():
                prices.append(int(data[2]))

        except IndexError:
            continue

    if not prices:
        return 0

    total = functools.reduce(
        lambda acc, x: acc + x,
        prices
    )

    return total


def show_total(product_list):
    total = calculate_total_inventory(product_list)

    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")


def main():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            display_labels(product_list)

        elif choice == "2":
            sort_products(product_list)

        elif choice == "3":
            show_total(product_list)

        elif choice == "4":
            print("Đóng hệ thống thành công!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()