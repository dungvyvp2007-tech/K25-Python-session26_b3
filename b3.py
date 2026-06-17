from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = self.validate_stat(base_hp)
        self.base_atk = self.validate_stat(base_atk)

    def validate_stat(self, value):
        if value <= 0:
            return 100
        return value

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        if isinstance(other, (int, float)):
            return other + self.get_combat_power()

        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()

        return NotImplemented


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus

    def get_role(self):
        return "Warrior"

    def get_special_stat(self):
        return f"Armor: {self.shield_bonus}"


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

    def get_role(self):
        return "Mage"

    def get_special_stat(self):
        return f"Mana: {self.ability_power}"


def format_power(power):
    if power == int(power):
        return int(power)
    return round(power, 2)


def find_champion_by_id(champion_pool, champion_id):
    for champion in champion_pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion
    return None


def display_champion_pool(champion_pool):
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
    print(f"{'Mã':<7}| {'Tên tướng':<20}| {'Hệ':<9}| {'HP':<6}| {'ATK':<6}| {'Chỉ số riêng':<18}| Chiến lực")
    print("-" * 100)

    for champion in champion_pool:
        print(
            f"{champion.champion_id:<7}| "
            f"{champion.name:<20}| "
            f"{champion.get_role():<9}| "
            f"{champion.base_hp:<6}| "
            f"{champion.base_atk:<6}| "
            f"{champion.get_special_stat():<18}| "
            f"{format_power(champion.get_combat_power())}"
        )

    print("-" * 100)


def input_positive_number(prompt, number_type=int):
    while True:
        try:
            value = number_type(input(prompt))
            return value
        except ValueError:
            print("Dữ liệu không hợp lệ! Vui lòng nhập số.")


def add_new_champion(champion_pool):
    print("\n--- THÊM QUÂN CỜ MỚI ---")
    print("1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ tướng: ")

    if choice not in ["1", "2"]:
        print("Lựa chọn không hợp lệ!")
        return

    if choice == "1":
        print("\n--- TẠO TƯỚNG WARRIOR ---")
    else:
        print("\n--- TẠO TƯỚNG MAGE ---")

    champion_id = input("Nhập mã tướng: ").strip().upper()

    if find_champion_by_id(champion_pool, champion_id):
        print(f"Mã tướng {champion_id} đã tồn tại! Không thể thêm mới.")
        return

    name = input("Nhập tên tướng: ").strip()
    base_hp = input_positive_number("Nhập HP: ", int)
    base_atk = input_positive_number("Nhập ATK: ", int)

    if choice == "1":
        shield_bonus = input_positive_number("Nhập Armor: ", int)
        new_champion = Warrior(champion_id, name, base_hp, base_atk, shield_bonus)
        champion_type = "Warrior"
    else:
        ability_power = input_positive_number("Nhập Ability Power: ", float)
        new_champion = Mage(champion_id, name, base_hp, base_atk, ability_power)
        champion_type = "Mage"

    champion_pool.append(new_champion)

    print(f"\nThêm tướng {champion_type} thành công!")
    print(
        f"Mã: {new_champion.champion_id} | "
        f"Tên: {new_champion.name} | "
        f"Chiến lực: {format_power(new_champion.get_combat_power())}"
    )


def compare_champions(champion_pool):
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    first_id = input("Nhập mã tướng thứ nhất: ").strip().upper()
    second_id = input("Nhập mã tướng thứ hai: ").strip().upper()

    champion1 = find_champion_by_id(champion_pool, first_id)
    champion2 = find_champion_by_id(champion_pool, second_id)

    if champion1 is None:
        print(f"Mã tướng {first_id} không hợp lệ, bỏ qua!")
        return

    if champion2 is None:
        print(f"Mã tướng {second_id} không hợp lệ, bỏ qua!")
        return

    print("Thông tin so sánh:")
    print(
        f"{champion1.champion_id} - {champion1.name} | "
        f"Hệ: {champion1.get_role():<8}| "
        f"Chiến lực: {format_power(champion1.get_combat_power())}"
    )
    print(
        f"{champion2.champion_id} - {champion2.name} | "
        f"Hệ: {champion2.get_role():<8}| "
        f"Chiến lực: {format_power(champion2.get_combat_power())}"
    )

    if champion1 > champion2:
        print(
            f"Kết quả: {champion1.champion_id} - {champion1.name} "
            f"mạnh hơn {champion2.champion_id} - {champion2.name}."
        )
    elif champion2 > champion1:
        print(
            f"Kết quả: {champion2.champion_id} - {champion2.name} "
            f"mạnh hơn {champion1.champion_id} - {champion1.name}."
        )
    else:
        print("Kết quả: Hai quân cờ có chiến lực bằng nhau.")


def calculate_team_power(champion_pool):
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")

    input_ids = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ")
    champion_ids = [champion_id.strip().upper() for champion_id in input_ids.split(",")]

    selected_champions = []

    for champion_id in champion_ids:
        champion = find_champion_by_id(champion_pool, champion_id)

        if champion is None:
            print(f"Mã tướng {champion_id} không hợp lệ, bỏ qua!")
        else:
            selected_champions.append(champion)

    if not selected_champions:
        print("Không có tướng hợp lệ trong đội hình.")
        return

    print("Danh sách đội hình:")

    for index, champion in enumerate(selected_champions, start=1):
        print(
            f"{index}. {champion.champion_id} - {champion.name} | "
            f"Chiến lực: {format_power(champion.get_combat_power())}"
        )

    total_power = sum(selected_champions)

    print(f"Tổng chiến lực đội hình: {format_power(total_power)}")


def show_menu():
    print("\n========== RIKKEI RPG - AUTO-BATTLER MANAGER ==========")
    print("1. Hiển thị bể tướng hiện có")
    print("2. Thêm quân cờ mới")
    print("3. So sánh 2 quân cờ")
    print("4. Tính tổng chiến lực đội hình ra sân")
    print("5. Thoát chương trình")


def main():
    champion_pool = [
        Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        Mage("MAG01", "Rikkei Wizard", 800, 500, 1.3333333333),
    ]

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_champion_pool(champion_pool)
        elif choice == "2":
            add_new_champion(champion_pool)
        elif choice == "3":
            compare_champions(champion_pool)
        elif choice == "4":
            calculate_team_power(champion_pool)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
            break
        else:
            print("Chức năng không hợp lệ! Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()