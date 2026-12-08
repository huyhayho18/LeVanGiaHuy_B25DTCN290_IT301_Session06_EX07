"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import MAX_ID, make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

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


def _parse_valid_id(raw_text):
    """Chuyển chuỗi nhập thành mã hợp lệ 0..MAX_ID hoặc báo ValueError đúng thông báo đề."""
    cleaned = raw_text.strip()
    if not cleaned or not cleaned.isdigit():
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    user_id = int(cleaned)
    if user_id < 0 or user_id > MAX_ID:
        raise ValueError("Mã người dùng phải là số từ 0 đến 999999")
    return user_id


def _record_turn(turns):
    """Chức năng 1: Ghi thêm một lượt lắc xu hợp lệ."""
    raw_id = input("Mã người dùng: ")
    try:
        user_id = add_turn(turns, raw_id)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")


def _list_players(turns):
    """Chức năng 2: Chọn giải pháp (1 hoặc 2) và in tối đa 10 mã người chơi đầu tiên (đủ 6 chữ số)."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    solver_choice = input("Chọn giải pháp: ").strip()
    if solver_choice == "1":
        players = unique_v1(turns)
    elif solver_choice == "2":
        players = unique_v2(turns)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    preview = players[:10]
    formatted = ", ".join(f"{uid:06d}" for uid in preview)
    if formatted:
        print(f"{len(players)} người chơi: {formatted}")
    else:
        print(f"{len(players)} người chơi:")


def _count_player_turns(turns):
    """Chức năng 3: Đếm số lượt của một mã người dùng."""
    raw_id = input("Mã người dùng: ")
    try:
        user_id = _parse_valid_id(raw_id)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    total = count_turns(turns, user_id)
    print(f"{user_id} đã lắc {total} lượt.")


def _run_benchmark():
    """Chức năng 4: Đo thời gian chạy hai giải pháp với các kích thước trong SIZES."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms_1, ms_2 in benchmark(SIZES, number=1):
        print(f"{n} | {ms_1:.2f} | {ms_2:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            _record_turn(turns)
        elif choice == "2":
            _list_players(turns)
        elif choice == "3":
            _count_player_turns(turns)
        elif choice == "4":
            _run_benchmark()
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()