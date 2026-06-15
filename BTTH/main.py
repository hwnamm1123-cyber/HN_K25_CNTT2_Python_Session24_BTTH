class Drink:
    def __init__(self, code: str, name: str, price: float):
        self.code = code.strip().upper()
        self.name = name.strip().title()
        
        self.__price = price
        self.is_available = True

    @property
    def price(self) -> float:
        return self.__price

    def toggle_available(self) -> None:
        self.is_available = not self.is_available


def find_drink_by_code(code: str, menu_list: list[Drink]) -> Drink:
    cleaned_code = code.strip().upper()
    for drink in menu_list:
        if drink.code == cleaned_code:
            return drink
    return None


def run_menu_system():
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:
        print("=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("--- DANH SÁCH ĐỒ UỐNG ---\n")
            print(f"{'Mã món':<8} | {'Tên món':<18} | {'Giá bán':<8} | Trạng thái")
            
            for drink in menu:
                status_str = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"{drink.code:<8} | {drink.name:<18} | {drink.price:<8,.0f} | {status_str}")

        elif choice == "2":
            print("--- THÊM ĐỒ UỐNG MỚI ---")
            code_input = input("Nhập mã món: ").strip().upper()
            
            if not code_input:
                print(" Mã món không được để trống!")
                continue
                
            if find_drink_by_code(code_input, menu) is not None:
                print("Mã món đã tồn tại trong hệ thống!")
                continue

            name_input = input("Nhập tên món: ").strip()
            if not name_input:
                print("Tên món không được để trống!")
                continue

            try:
                price_input = float(input("Nhập giá bán: ").strip())
                if price_input <= 0:
                    print("Giá bán không hợp lệ! ")
                    continue
            except ValueError:
                print("Giá bán không hợp lệ")
                continue

            new_drink = Drink(code_input, name_input, price_input)
            menu.append(new_drink)
            print(f" Đã thêm món {new_drink.name} vào thực đơn")

        elif choice == "3":
            print("--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
            code_input = input("Nhập mã món cần cập nhật: ").strip()
            
            drink = find_drink_by_code(code_input, menu)
            
            if drink is None:
                print("Không tìm thấy món có mã này!")
            else:
                drink.toggle_available()
                status_str = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"Đã cập nhật trạng thái món {drink.code}")
                print(f"Trạng thái hiện tại: {status_str}")

        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng hệ thống")
            break
            
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ số 1 đến số 4")

if __name__ == "__main__":
    run_menu_system()