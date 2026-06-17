# TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================
1. Class Attributes (Thuộc tính Lớp):
   - Tên biến: `_vat_rate` | Ý nghĩa: Tỷ lệ thuế VAT áp dụng chung cho toàn bộ hóa đơn của nhà hàng (Mặc định 0.08 tương đương 8%).

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public: `capacity` | Ý nghĩa: Sức chứa tối đa của bàn ăn (số người).
   - Quyền Private (Có dấu __): 
        + `__table_id` | Ý nghĩa: Mã định danh duy nhất của bàn (VD: TB01).
        + `__current_bill` | Ý nghĩa: Tổng tiền tạm tính của các món ăn hiện tại khách đã gọi.

3. Methods (Các Phương thức):
   - Hàm khởi tạo `__init__(self, table_id, capacity)`: Khởi tạo mã bàn, sức chứa. Trạng thái mặc định của `__current_bill` là 0.
   - Getters (Các @property): 
        + `@property table_id`: Lấy mã bàn.
        + `@property current_bill`: Lấy số tiền tạm tính hiện tại.
        + `@property status`: Xử lý logic động -> Trả về "Đang trống" nếu `__current_bill == 0`, ngược lại trả về "Có khách".
        + `@property final_bill`: Tính toán hóa đơn cuối cùng = `__current_bill * (1 + BistroTable._vat_rate)`.
   - Instance Methods: 
        + `order_dish(self, amount)` | Tham số: amount (số tiền món) | Cộng tiền món ăn vào hóa đơn tạm tính.
        + `cancel_dish(self, amount)` | Tham số: amount (số tiền hủy) | Trừ tiền khỏi hóa đơn. Kiểm tra bẫy không được trừ quá số tiền hiện có.
        + `checkout(self)` | Không tham số | Trả về tổng tiền phải thanh toán và reset hóa đơn về 0.
   - Class Methods: 
        + `update_vat(cls, new_rate)` | Tham số: new_rate (tỷ lệ mới) | Thay đổi thuộc tính lớp `_vat_rate` (ràng buộc từ 0.0 đến 0.2).
   - Static Methods: 
        + `format_and_validate_id(table_id)` | Tham số: table_id | Loại bỏ khoảng trắng, in hoa và kiểm tra xem mã có bắt đầu bằng "TB" và độ dài >= 3 hay không.
===================================================================
