"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, parse_user_id, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            text = input("Mã người dùng: ")
            try:
                user_id = add_turn(turns, text)
                print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            sub_choice = input("Chọn giải pháp: ").strip()
            if sub_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            players = unique_v1(turns) if sub_choice == "1" else unique_v2(turns)
            if not players:
                print("0 người chơi.")
            else:
                preview = ", ".join(f"{user:06d}" for user in players[:10])
                print(f"{len(players)} người chơi: {preview}")
        elif choice == "3":
            text = input("Mã người dùng: ")
            try:
                user_id = parse_user_id(text)
                total = count_turns(turns, user_id)
                print(f"{user_id:06d} đã lắc {total} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_v1, ms_v2 in benchmark(SIZES):
                print(f"{n} | {ms_v1:.1f} | {ms_v2:.1f}")
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()