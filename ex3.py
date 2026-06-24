"""
Câu 1
point_value_vnd nên được khai báo là Class Attribute vì đây là quy định chung áp dụng cho toàn bộ hệ thống thẻ thành viên. Khi ban giám đốc thay đổi tỷ giá quy đổi điểm, 
chỉ cần cập nhật một lần là tất cả các thẻ đều sử dụng tỷ giá mới. Nếu khai báo trong __init__ dưới dạng Instance Attribute (self.point_value_vnd), 
mỗi thẻ sẽ có một bản sao riêng và phải cập nhật từng đối tượng, gây khó khăn cho chức năng cập nhật tỷ giá toàn hệ thống.
Câu 2
is_valid_card_id() nên sử dụng @staticmethod vì hàm này chỉ kiểm tra định dạng chuỗi mã thẻ và không sử dụng bất kỳ thuộc tính hay phương thức nào của đối tượng hoặc lớp. 
Do đó có thể gọi trực tiếp bằng MemberCard.is_valid_card_id("RC01") mà không cần tạo đối tượng trước.
Câu 3
Việc sử dụng Name Mangling thông qua thuộc tính __points giúp bảo vệ dữ liệu điểm thưởng khỏi việc bị thay đổi trực tiếp từ bên ngoài chương trình. 
Nhờ đó nhân viên hoặc người dùng không thể tự ý gán điểm để gian lận, 
mọi thay đổi điểm đều phải thực hiện thông qua các phương thức nghiệp vụ như earn_points() và redeem_points()
"""
import re
class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"
    @property
    def points(self):
        return self.__points
    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill_amount):
        earned = bill_amount // 10000
        old_tier = self.__tier

        self.__points += earned

        if self.__points >= 100:
            self.__tier = "VIP"

        return earned, old_tier != self.__tier

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False, 0
        if points_to_use > self.__points:
            return False, 0
        self.__points -= points_to_use

        discount = points_to_use * MemberCard.point_value_vnd

        return True, discount
    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    @staticmethod
    def is_valid_card_id(card_id):
        return bool(re.fullmatch(r"RC\d{2}", card_id))

cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

cards_database[0]._MemberCard__points = 150
cards_database[0]._MemberCard__tier = "VIP"

cards_database[1]._MemberCard__points = 20

def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None

while True:
    print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm")
    print("6. Thoát chương trình")
    print("================================================")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        if not cards_database:
            print("Chưa có dữ liệu.")
            continue

        for index, card in enumerate(cards_database, start=1):
            print(
                f"{index}. Mã: {card.card_id} | "
                f"Tên: {card.name:<20} | "
                f"Điểm: {card.points:<3} | "
                f"Hạng: {card.tier}"
            )
    elif choice == "2":
        print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
        card_id = input("Nhập mã thẻ: ").strip()
        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            continue

        if find_card(card_id):
            print("\nMã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
            continue

        name = input("Nhập tên khách hàng: ").strip()

        new_card = MemberCard(card_id, name)
        cards_database.append(new_card)

        print("\nĐăng ký thẻ thành viên thành công!")
        print(f"Mã thẻ: {new_card.card_id}")
        print(f"Tên khách hàng: {new_card.name}")
        print(f"Điểm ban đầu: {new_card.points}")
        print(f"Hạng thẻ: {new_card.tier}")
    elif choice == "3":
        print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
        card_id = input("Nhập mã thẻ: ").strip()
        card = find_card(card_id)

        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            bill_amount = int(input("Nhập tổng tiền hóa đơn: "))

            if bill_amount <= 0:
                print("Hóa đơn phải lớn hơn 0!")
                continue

        except ValueError:
            print("Dữ liệu không hợp lệ!")
            continue
        earned, upgraded = card.earn_points(bill_amount)
        print(f"\nKhách hàng: {card.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {earned}")
        print(f"Tổng điểm hiện tại: {card.points}")

        if upgraded:
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
        print(f"Hạng thẻ hiện tại: {card.tier}")

    elif choice == "4":
        print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

        card_id = input("Nhập mã thẻ: ").strip()

        card = find_card(card_id)
        if not card:
            print("Không tìm thấy thẻ!")
            continue

        try:
            points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
        except ValueError:
            print("Dữ liệu không hợp lệ!")
            continue

        success, discount = card.redeem_points(points_to_use)

        if success:
            print(f"\nĐã trừ {points_to_use} điểm.")
            print(
                f"Khách hàng được giảm giá "
                f"{discount:,} VNĐ vào hóa đơn!"
            )
            print(f"Số điểm còn lại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")
        else:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {card.points}")
            print("Điểm cũ được giữ nguyên.")
            print(f"Số điểm sau giao dịch: {card.points}")
    elif choice == "5":
        print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(
            f"Tỷ giá hiện tại: "
            f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

        try:
            new_value = int(
                input("Nhập tỷ giá mới cho 1 điểm: ")
            )

            if new_value <= 0:
                print("Tỷ giá phải lớn hơn 0!")
                continue

        except ValueError:
            print("Dữ liệu không hợp lệ!")
            continue

        MemberCard.update_point_value(new_value)

        print("\nCập nhật tỷ giá thành công!")
        print(
            f"Tỷ giá mới: "
            f"1 điểm = {MemberCard.point_value_vnd:,} VNĐ"
        )

    elif choice == "6":
        print(
            "\nCảm ơn bạn đã sử dụng hệ thống "
            "thẻ thành viên Rikkei Coffee!"
        )
        break

    else:
        print("Vui lòng chọn từ 1 đến 6.")