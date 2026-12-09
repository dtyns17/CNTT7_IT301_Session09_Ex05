# PHÂN TÍCH – SESSION 09 EX05: CHỒNG PHIẾU XUẤT KHO

## 1. Phân tích chuỗi nút và nguyên nhân lỗi

`push()` đặt nút mới ở đầu chuỗi. Sau khi lần lượt push `PX01`, `PX02`, `PX03`, cấu trúc là:

```text
head
  |
  v
[PX03 | next] -> [PX02 | next] -> [PX01 | None]
```

`PX03` nằm ở `head` vì đây là phiếu được đưa vào sau cùng, đúng nguyên tắc LIFO (Last In, First Out).

Trong mã cũ, `pop()` chỉ đọc `self.head.value` rồi trả về. Hàm không cập nhật `self.head`, cũng không giảm `_size`. Vì vậy sau lần `pop()` đầu tiên, `head` vẫn trỏ tới nút `PX03`. Lần gọi tiếp theo tiếp tục đọc đúng nút đó, nên kết quả là `PX03` lặp lại; các nút `PX02` và `PX01` không được truy cập.

## 2. Cách sửa `pop()` và thứ tự thao tác

Cách sửa:

```python
value = self.head.value
self.head = self.head.next
self._size -= 1
return value
```

Thứ tự có ý nghĩa:

1. Đọc và lưu mã phiếu ở nút đầu hiện tại.
2. Chuyển `head` sang nút kế tiếp để loại nút đầu khỏi chồng.
3. Giảm `_size` vì số phiếu vừa giảm một.
4. Trả mã phiếu đã lưu.

Nếu chuyển `head` trước rồi mới đọc `self.head.value`, chương trình sẽ đọc nút kế tiếp (ví dụ `PX02`) và bỏ qua mã `PX03`. Nếu muốn đổi thứ tự, phải lưu tham chiếu nút cũ trước, sau đó mới đổi `head` và đọc `old_head.value`; tuy nhiên đọc giá trị trước rồi cập nhật `head` là cách rõ ràng, dễ kiểm tra hơn.

## 3. Vòng đời nút sau khi pop

Khi pop `PX03`, trước tiên lưu giá trị `PX03`, sau đó gán `head = head.next`. Chuỗi còn lại:

```text
head
  |
  v
[PX02 | next] -> [PX01 | None]
```

Nút `PX03` cũ không còn được liên kết từ `head` hay các nút còn lại. Khi hàm kết thúc, biến cục bộ không còn giữ tham chiếu tới nút đó. Nếu không có tham chiếu nào khác từ nơi khác trong chương trình, đối tượng trở thành đối tượng không còn được tham chiếu và Python có thể thu hồi bộ nhớ của nó (thông qua cơ chế quản lý bộ nhớ/garbage collection).

## 4. Vì sao `peek()` không được trả về `None` khi rỗng?

Đặc tả quy định `peek()` trên chồng rỗng phải ném `IndexError("ngăn xếp rỗng")`. Trả `None` khiến bên gọi khó phân biệt hai trường hợp: chồng thật sự rỗng hay một giá trị `None` đang được dùng làm dữ liệu. Ví dụ, màn hình quầy gọi `code = stack.peek()` rồi hiển thị `Mã phiếu: {code}`. Nếu chồng rỗng mà `peek()` trả `None`, màn hình có thể hiện `Mã phiếu: None` như thể đó là mã phiếu hợp lệ, thay vì báo rõ không còn phiếu để xem. Ném ngoại lệ giúp giao diện xử lý trạng thái rỗng đúng cách.

## 5. Độ phức tạp Big-O

| Phương thức | Độ phức tạp | Giải thích |
|---|---:|---|
| `push(slip)` | O(1) | Tạo một nút, nối nút mới vào `head`, tăng `_size`. |
| `pop()` | O(1) | Đọc nút đầu, chuyển `head` sang `next`, giảm `_size`. |
| `peek()` | O(1) | Chỉ đọc `head.value`, không duyệt chuỗi. |
| `size()` | O(1) | Trả trực tiếp `_size`. |
| `is_empty()` | O(1) | Kiểm tra `head is None`. |

Cần `_size` để lấy số phiếu trong O(1). Nếu không lưu biến đếm, muốn biết số nút phải đi từ `head` qua từng `next` đến cuối chuỗi, tốn O(n) mỗi lần cập nhật màn hình. `_size` được tăng khi `push` và giảm khi `pop`, nên số lượng được duy trì liên tục mà không cần duyệt nút.

## 6. Bốn bộ dữ liệu kiểm thử

| Trường hợp | Thao tác | Kết quả mong đợi |
|---|---|---|
| Chồng có một phiếu | Push `PX01`, kiểm tra rồi pop | `peek()` là `PX01`; `pop()` trả `PX01`; chồng rỗng, size bằng 0. |
| Pop trên chồng rỗng | Tạo chồng mới rồi gọi `pop()` | Ném `IndexError` với thông báo `ngăn xếp rỗng`; size vẫn bằng 0. |
| Push sau khi pop hết | Push `PX01`, pop hết, push `PX02` rồi pop | Lần pop mới trả `PX02`; chồng lại rỗng, size bằng 0. |
| Peek hai lần liên tiếp | Push `PX01`, `PX02`, gọi `peek()` hai lần | Cả hai lần đều trả `PX02`; size vẫn bằng 2; các lần pop sau trả `PX02`, rồi `PX01`. |

## 7. So sánh `SlipStack` (chuỗi nút) và `ArrayStack` (Python list)

| Tiêu chí | `SlipStack` – linked nodes | `ArrayStack` – list, đỉnh ở cuối |
|---|---|---|
| `push` | O(1) | O(1) khấu hao; đôi khi O(n) khi list cần cấp phát/mở rộng vùng chứa. |
| `pop` | O(1) | O(1) khi lấy phần tử cuối. |
| `peek` | O(1) | O(1) bằng truy cập phần tử cuối. |
| `size` | O(1) nhờ `_size` | O(1) nhờ `len(list)`. |
| Bộ nhớ | Mỗi phiếu nằm trong một đối tượng nút, có thêm tham chiếu `next`; không cần vùng chứa liên tục. | List lưu các tham chiếu tới phần tử trong mảng động; có thể dư một số ô do cấp phát dự phòng khi mở rộng. |

Cả hai cách đều có các thao tác chính O(1) trong điều kiện thông thường/khấu hao. `SlipStack` phù hợp bài học chuỗi nút và không cần dịch chuyển phần tử khi thêm/lấy ở đỉnh. Đổi lại, mỗi nút có chi phí bộ nhớ cho đối tượng và liên kết `next`. `ArrayStack` có cấu trúc đơn giản, tận dụng list có sẵn; bộ nhớ dự phòng của mảng động có thể lớn hơn số phần tử đang chứa trong một số thời điểm.

## 8. Kết luận

Nguyên nhân lỗi là `pop()` không tháo nút đầu khỏi chuỗi và không cập nhật `_size`; `peek()` cũng chưa tuân thủ hợp đồng ngoại lệ khi chồng rỗng. Bản sửa giữ nguyên cấu trúc chuỗi nút, cập nhật `head` và `_size` đúng lúc, đồng thời để `peek()` ném `IndexError("ngăn xếp rỗng")` khi không có phiếu. Các bài kiểm thử bao phủ bốn trường hợp biên được yêu cầu.
