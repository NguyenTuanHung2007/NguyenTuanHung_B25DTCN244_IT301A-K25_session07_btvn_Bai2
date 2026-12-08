# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Ghi lượt tham gia** | Chọn menu `'1'` (`str`); `text` (`str`: chuỗi số nguyên từ `0` đến `999999`, có thể nhập đủ 6 chữ số như `'000999'` hoặc ít hơn như `'3'`) | Lưu số nguyên vào cuối `turns`, in `Đã ghi lượt của <mã 6 chữ số>. Tổng <n> lượt.` (ví dụ `Đã ghi lượt của 000999. Tổng 9 lượt.`). | **Bẫy 2 (biên):** `'0'` (`000000`) và `'999999'` đều hợp lệ; `'000003'` lưu thành `3` và in `000003`.<br>**Bẫy 5 (nhập sai):** `'1000000'`, `'12a'`, `'-5'`, `''` → giữ nguyên `turns`, in `Lỗi: Mã người dùng phải là số từ 0 đến 999999`. |
| **2. Danh sách người chơi** | Chọn menu `'2'` (`str`); chọn giải pháp `'1'` hoặc `'2'` (`str`) | In `<k> người chơi: <tối đa 10 mã đầu, mỗi mã 6 chữ số>` (ví dụ `5 người chơi: 100245, 532001, 777777, 000003, 888120`). | **Bẫy 1 (thứ tự lượt đầu):** giữ đúng thứ tự xuất hiện đầu tiên (`100245` đứng đầu).<br>**Bẫy 3 (rỗng):** trả `[]`, in `0 người chơi.`.<br>**Bẫy 4 (dữ liệu lớn):** `300.000` lượt với Giải pháp 2 chạy trong `< 1` giây.<br>**Bẫy 5 (menu phụ sai):** ngoài `'1'`, `'2'` (ví dụ `'3'`) → in `Lựa chọn không hợp lệ.` và quay lại menu chính. |
| **3. Số lượt của một người** | Chọn menu `'3'` (`str`); `text` (`str`: mã người dùng `0..999999`) | In `<mã 6 chữ số> đã lắc <số lượt> lượt.` (ví dụ `100245 đã lắc 3 lượt.`). Mã chưa lắc lần nào in `0 lượt`. | **Bẫy 5 (nhập sai):** `'x'`, `'-1'`, `'1000000'`, `''` → in `Lỗi: Mã người dùng phải là số từ 0 đến 999999`. |
| **4. Đo so sánh hai giải pháp** | Chọn menu `'4'` (`str`) | In bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 2000, 4000, 8000` đo bằng `timeit`. | Đo trên `make_big_turns(n)` độc lập với `turns` hiện tại, không làm thay đổi dữ liệu phiên. |
| **5. Thoát** | Chọn menu `'5'` (`str`) | In `Đã khóa minigame. Tạm biệt!` và thoát chương trình. | Không có lỗi. |
| **Chọn menu sai** | Chuỗi khác `'1'..'5'` (`str`, ví dụ `'x'`) | Không có | **Bẫy 5:** in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại. |

## 2. Luồng chương trình

```text
1. Khởi tạo turns = make_turns() (8 lượt mẫu).
2. Lặp vô hạn:
   a. Gọi show_menu() in 5 chức năng.
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip().
   c. Nếu choice == "1":
      - Đọc text = input("Mã người dùng: ").
      - Trong try...except ValueError: gọi add_turn(turns, text).
        * Hợp lệ: in "Đã ghi lượt của <user_id:06d>. Tổng <len(turns)> lượt."
        * Lỗi: in "Lỗi: <thông báo>"
   d. Nếu choice == "2":
      - In "1. Giải pháp 1  2. Giải pháp 2" và đọc sub_choice.
      - Nếu sub_choice not in ("1", "2"): in "Lựa chọn không hợp lệ.", quay lại menu.
      - Gọi unique_v1(turns) hoặc unique_v2(turns) tùy lựa chọn; không đổi turns.
      - In "<len(players)> người chơi: <10 mã đầu định dạng 6 chữ số>" (hoặc "0 người chơi." nếu rỗng).
   e. Nếu choice == "3":
      - Đọc text = input("Mã người dùng: "), kiểm tra bằng parse_user_id(text).
      - Nếu hợp lệ: gọi count_turns(turns, user_id), in "<user_id:06d> đã lắc <số_lượt> lượt."
      - Nếu lỗi ValueError: in "Lỗi: <thông báo>"
   f. Nếu choice == "4":
      - Gọi benchmark((2000, 4000, 8000)) và in bảng 3 dòng kết quả (ms).
   g. Nếu choice == "5":
      - In "Đã khóa minigame. Tạm biệt!" và break.
   h. Trường hợp khác:
      - In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Hai giải pháp

### Giải pháp 1
- **Ý tưởng:** Tạo list `players = []`, duyệt từng `user` trong `turns`; với mỗi `user`, dò tuyến tính trong `players` (`user not in players`). Nếu chưa có thì nối vào cuối `players`.
- **Minh họa trên 8 lượt mẫu** `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`:
  - `100245`: chưa có trong `[]` → `players = [100245]` (so sánh 0 phần tử)
  - `532001`: dò `[100245]` → thêm → `[100245, 532001]` (so sánh 1 phần tử)
  - `100245`: dò thấy ở vị trí 0 → bỏ qua (so sánh 1 phần tử)
  - `777777`: dò hết 2 phần tử → thêm → `[100245, 532001, 777777]` (so sánh 2 phần tử)
  - `532001`: dò thấy ở vị trí 1 → bỏ qua (so sánh 2 phần tử)
  - `100245`: dò thấy ở vị trí 0 → bỏ qua (so sánh 1 phần tử)
  - `3`: dò hết 3 phần tử → thêm → `[100245, 532001, 777777, 3]` (so sánh 3 phần tử)
  - `888120`: dò hết 4 phần tử → thêm → `[100245, 532001, 777777, 3, 888120]` (so sánh 4 phần tử)
- **Mã giả:**
  ```text
  players <- []
  for user in turns:
      if user not in players:
          append user to players
  return players
  ```
- **Trường hợp xấu nhất:** Khi cả $n$ lượt là $n$ người chơi hoàn toàn khác nhau, lần kiểm tra thứ $k$ ($0 \le k < n$) phải duyệt cả $k$ phần tử trong `players`. Tổng số phần tử phải xét là $0 + 1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$, độ phức tạp $O(n^2)$.

### Giải pháp 2
- **Ý tưởng:** Dựa vào đặc điểm **mã người dùng là số nguyên không âm nằm trong miền hữu hạn cố định `0..999999` (`MAX_ID + 1 = 1.000.000` giá trị)**, tạo mảng đánh dấu trực tiếp `seen = [False] * (MAX_ID + 1)`. Duyệt một lượt `turns`: nếu `not seen[user]` thì đặt `seen[user] = True` và thêm `user` vào `players`. Kiểm tra trùng chỉ mất $O(1)$ mà không dùng `dict` hay `set`.
- **Minh họa trên 8 lượt mẫu:**
  - Khởi tạo `seen[0..999999] = False`, `players = []`
  - `100245`: `seen[100245] == False` → đặt `True`, `players = [100245]`
  - `532001`: `seen[532001] == False` → đặt `True`, `players = [100245, 532001]`
  - `100245`: `seen[100245] == True` → bỏ qua ngay (1 phép truy cập chỉ số)
  - `777777`: `seen[777777] == False` → đặt `True`, `players = [100245, 532001, 777777]`
  - `532001`: `seen[532001] == True` → bỏ qua
  - `100245`: `seen[100245] == True` → bỏ qua
  - `3`: `seen[3] == False` → đặt `True`, `players = [100245, 532001, 777777, 3]`
  - `888120`: `seen[888120] == False` → đặt `True`, `players = [100245, 532001, 777777, 3, 888120]`
- **Mã giả:**
  ```text
  if turns is empty: return []
  seen <- [False] * (MAX_ID + 1)
  players <- []
  for user in turns:
      if not seen[user]:
          seen[user] <- True
          append user to players
  return players
  ```

## 4. So sánh

| Tiêu chí | Giải pháp 1 (`unique_v1`) | Giải pháp 2 (`unique_v2`) |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n^2)$ (xấu nhất); đo `8000` lượt mất `75.7 ms` và tăng gấp ~4 lần mỗi khi `n` gấp đôi (`6.4 → 20.5 → 75.7 ms`). | $O(n + M)$ với $M = \text{MAX\_ID} + 1 = 1.000.000$; đo `2000..8000` lượt gần như không đổi quanh `6.3–6.6 ms`, xử lý `300.000` lượt trong `< 1` giây. |
| Bộ nhớ phụ (`getsizeof`) | $O(k)$ với $k \le n$ chỉ cho list kết quả `players` (không dùng bảng phụ). | Ngoài `players`, dùng mảng `seen` dài `1.000.000` phần tử: `sys.getsizeof(seen) = 8.000.056 byte` (~`7,63 MB`), là hằng số $O(M)$ (vì `False` là singleton nên không tốn thêm bộ nhớ cho từng phần tử `bool`). |
| Độ dễ đọc | Rất ngắn (4 dòng), trực quan với người mới học. | Dễ đọc, chỉ thêm một mảng đánh dấu theo chỉ số `seen[user]`. |
| Dễ bảo trì | Không phụ thuộc giới hạn giá trị mã người dùng. | Phụ thuộc giả định mã là số nguyên không âm trong `[0, MAX_ID]`; nếu mở rộng `MAX_ID` lên hàng tỷ sẽ không khả thi nếu không có `set`/`dict`. |
| Phù hợp đợt 12.12 | Không phù hợp: vài trăm nghìn lượt sẽ mất hàng chục giây đến hàng phút. | Rất phù hợp: đáp ứng tốt lưu lượng lớn đợt 12.12 dưới 1 giây trong giới hạn chỉ dùng `list`. |

Phiên bản Python, máy đo: **Python 3.11.9**, Windows 10 (`Windows-10-10.0.19045-SP0`), đo trực tiếp qua Chức năng 4 (`main.py`, `timeit` với `number=1`):

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 6.4 | 6.5 |
| 4.000 | 20.5 | 6.6 |
| 8.000 | 75.7 | 6.3 |

Lựa chọn và lý do: **Chọn Giải pháp 2 (`unique_v2`)** cho hệ thống vận hành đợt 12.12. Dù tốn cố định khoảng `8 MB` (`8.000.056 byte` cho `seen`) và chậm hơn chút ít ở dữ liệu rất nhỏ do chi phí khởi tạo `1.000.000` ô `False`, thời gian thực thi tăng tuyến tính theo $n$ nên xử lý dễ dàng `300.000` lượt dưới 1 giây (trong khi Giải pháp 1 tăng theo bình phương $O(n^2)$ và nhanh chóng bị treo với dữ liệu lớn), đồng thời vẫn tuân thủ hoàn toàn ràng buộc chỉ dùng `list` và giữ nguyên thứ tự lượt đầu tiên.
