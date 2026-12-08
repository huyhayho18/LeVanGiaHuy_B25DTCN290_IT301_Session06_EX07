| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chức năng 1 — Ghi lượt tham gia | Chuỗi mã người dùng (`0..999999`, có thể nhập đủ 6 chữ số hoặc ít hơn) | `Đã ghi lượt của <000000>. Tổng <m> lượt.` và thêm mã số nguyên vào cuối `turns` | - Mã vượt `999999`, âm, có chữ, rỗng: `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| Chức năng 2 — Danh sách người chơi | Lựa chọn giải pháp (`"1"` hoặc `"2"`) | `<k> người chơi: <mã1>, <mã2>, ...` (in tối đa 10 mã đầu, mỗi mã định dạng 6 chữ số) | - Menu phụ sai: `Lựa chọn không hợp lệ.`<br>- Danh sách rỗng: trả `[]` (`0 người chơi:`)<br>- Lượt trùng: giữ thứ tự lần xuất hiện đầu tiên (`0` và `999999` hợp lệ) |
| Chức năng 3 — Số lượt của một người | Chuỗi mã người dùng (`0..999999`) | `<mã_số> đã lắc <c> lượt.` | - Mã sai định dạng/ngoài biên: `Lỗi: Mã người dùng phải là số từ 0 đến 999999`<br>- Mã chưa từng lắc: `<mã_số> đã lắc 0 lượt.` |
| Chức năng 4 — Đo so sánh hai giải pháp | Các kích thước `n = 2000, 4000, 8000` | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | - Không làm thay đổi danh sách `turns`, hoàn tất đo cả 2 giải pháp |
| Chức năng 5 — Thoát | Lựa chọn `"5"` | `Đã khóa minigame. Tạm biệt!` và thoát vòng lặp | - Menu chính sai (khác `1..5`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `turns = make_turns()` (8 lượt mẫu) và bắt đầu vòng lặp `while True` trong `main()`.
2. Gọi `show_menu()` để in menu chính và đọc lựa chọn (`"1"`–`"5"`).
3. Với lựa chọn `"1"`: kiểm tra và thêm mã vào `turns` qua `add_turn()`, nếu sai bắt `ValueError` và in `Lỗi: <thông báo>`.
4. Với lựa chọn `"2"`: hỏi chọn giải pháp `"1"` hoặc `"2"` (sai in `Lựa chọn không hợp lệ.`), gọi `unique_v1` hoặc `unique_v2`, lấy 10 phần tử đầu định dạng 6 chữ số và in kết quả.
5. Với lựa chọn `"3"`: kiểm tra mã hợp lệ (`0..999999`), đếm số lần xuất hiện bằng `count_turns()` và in số lượt.
6. Với lựa chọn `"4"`: gọi `benchmark(SIZES, number=1)` và in bảng thời gian của hai giải pháp.
7. Với lựa chọn `"5"`: in `Đã khóa minigame. Tạm biệt!` và kết thúc chương trình.

## 3. Hai giải pháp

### Giải pháp 1
- **Ý tưởng:** Duyệt qua từng lượt trong `turns` theo thứ tự thời gian; với mỗi mã, kiểm tra `user_id not in unique_users` bằng cách dò tuần tự trên danh sách người chơi đã ghi nhận, nếu chưa có thì `append` vào cuối danh sách kết quả.
- **Minh họa trên 8 lượt mẫu `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`:**
  - `100245`: chưa có -> `[100245]`
  - `532001`: chưa có -> `[100245, 532001]`
  - `100245`: đã có -> bỏ qua
  - `777777`: chưa có -> `[100245, 532001, 777777]`
  - `532001`: đã có -> bỏ qua
  - `100245`: đã có -> bỏ qua
  - `3`: chưa có -> `[100245, 532001, 777777, 3]`
  - `888120`: chưa có -> `[100245, 532001, 777777, 3, 888120]`
- **Trường hợp xấu nhất:** Khi có $n$ lượt toàn mã phân biệt (hoặc phần tử kiểm tra nằm cuối/không có trong danh sách kết quả đang có kích thước $0, 1, \dots, n-1$), phép dò `not in` xét tối đa $0 + 1 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ phần tử.
- Mã giả:
  ham unique_v1(turns):
      ket_qua = []
      voi moi ma trong turns:
          neu ma khong nam trong ket_qua:
              them ma vao cuoi ket_qua
      tra ve ket_qua

### Giải pháp 2
- **Ý tưởng:** Dựa vào đặc thù miền giá trị cố định của mã người dùng là số nguyên từ `0` đến `MAX_ID` (`999999`), khởi tạo mảng đánh dấu `seen = [False] * (MAX_ID + 1)`. Khi duyệt từng lượt, chỉ cần truy cập chỉ số `seen[user_id]` trong $O(1)$ để biết đã gặp mã này chưa, nếu chưa thì đặt `seen[user_id] = True` và `append` vào danh sách kết quả.
- **Giải pháp dựa vào điều gì của mã người dùng:** Dựa vào việc mỗi mã người dùng là số nguyên không âm nằm trong đoạn cố định và hữu hạn `[0, 999999]`, có thể dùng trực tiếp làm chỉ số mảng (`index`) để tra cứu trạng thái đã xuất hiện trong $O(1)$ mà không cần `dict` hay `set`.
- **Minh họa trên 8 lượt mẫu:** Lần đầu gặp `100245`, `532001`, `777777`, `3`, `888120` thì bật cờ đánh dấu tương ứng và thêm vào kết quả; các lượt lặp (`100245`, `532001`, `100245`) thấy cờ đã `True` nên bỏ qua ngay trong 1 bước tra chỉ số, cho kết quả `[100245, 532001, 777777, 3, 888120]`.
- Mã giả:
  ham unique_v2(turns):
      da_gap = mang [False] kich thuoc (MAX_ID + 1)
      ket_qua = []
      voi moi ma trong turns:
          neu da_gap[ma] == False:
              da_gap[ma] = True
              them ma vao cuoi ket_qua
      tra ve ket_qua

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n \cdot u)$ (tối đa $O(n^2)$); đo trên máy: `18.56 ms` (`2.000`), `71.96 ms` (`4.000`), `302.71 ms` (`8.000`) | $O(n + M)$ với $M = \text{MAX\_ID} + 1$; đo trên máy: `6.27 ms` (`2.000`), `5.55 ms` (`4.000`), `5.61 ms` (`8.000`), `300.000` lượt chạy khoảng `0.21s` |
| Bộ nhớ phụ (getsizeof) | Danh sách kết quả tăng dần theo số người chơi duy nhất $u$ ($O(u)$) | Mảng `[False] * 1000000` có `sys.getsizeof` khoảng `8.000.056` byte (~`7.63 MB`) cộng danh sách kết quả |
| Độ dễ đọc | Rất đơn giản, dễ đọc với dữ liệu nhỏ | Rõ ràng, mạch lạc khi nắm được ý tưởng mảng đánh dấu theo chỉ số |
| Dễ bảo trì | Dễ bảo trì nhưng hiệu năng suy giảm nhanh khi số lượt và số người chơi tăng | Dễ bảo trì; phụ thuộc vào giới hạn trên `MAX_ID` (`999999`) nếu mở rộng miền mã |
| Phù hợp đợt 12.12 | Kém phù hợp khi có hàng trăm nghìn lượt lắc | Rất phù hợp vì xử lý `300.000` lượt dưới `1` giây không cần `dict`/`set` |

Phiên bản Python, máy đo: Python 3.14
| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | `18.56` | `6.27` |
| 4.000 | `71.96` | `5.55` |
| 8.000 | `302.71` | `5.61` |

Lựa chọn và lý do: Chọn **Giải pháp 2 (`unique_v2`)** vì tận dụng miền mã `0..999999` cố định để kiểm tra trùng lặp trong O(1) mỗi lượt, đạt thời gian tuyến tính theo số lượt và xử lý `300.000` lượt chỉ khoảng `0.21` giây (nhanh hơn nhiều so với ngưỡng `1` giây và không bị phình thời gian theo bậc hai khi tăng số lượng người chơi như Giải pháp 1), đổi lại tốn khoảng `8 MB` cho mảng đánh dấu cố định — hoàn toàn chấp nhận được cho đợt cao điểm 12.12.
