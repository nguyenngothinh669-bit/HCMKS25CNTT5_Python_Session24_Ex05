"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE

1. Class Attributes (Thuộc tính Lớp):
   - Tên biến: _vat_rate | Ý nghĩa: Tỷ lệ thuế VAT áp dụng chung cho toàn nhà hàng (mặc định 0.08).

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public: capacity | Ý nghĩa: Sức chứa của bàn (số người).
   - Quyền Private (Có dấu __): __table_id | Ý nghĩa: Mã bàn (ví dụ TB01).
   - Quyền Private (Có dấu __): __current_bill | Ý nghĩa: Số tiền tạm tính của các món đã gọi.

3. Methods (Các Phương thức):
   - Hàm khởi tạo __init__(self, table_id, capacity): Khởi tạo mã bàn và sức chứa. __current_bill mặc định = 0.
   - Getters (Các @property): Khai báo table_id, current_bill, status, final_bill. status được tính động dựa vào __current_bill.
   - Instance Methods: 
        + order_dish(amount) | Tăng tiền hóa đơn.
        + cancel_dish(amount) | Giảm trừ tiền, chặn lỗi trừ quá số dư.
        + checkout() | Trả về tổng tiền có VAT, sau đó reset bill về 0.
   - Class Methods: update_vat_rate(cls, new_rate) | Cập nhật thuế suất toàn hệ thống.
   - Static Methods: validate_table_id(t_id) | Chuẩn hóa in hoa và kiểm tra định dạng "TB...".
===================================================================
"""

class BistroTable:
    _vat_rate = 0.08

    def __init__(self, table_id, capacity):
        self.__table_id = BistroTable.validate_table_id(table_id)
        if not self.__table_id:
            raise ValueError(f"Khởi tạo lỗi: Mã bàn '{table_id}' không hợp lệ!")
            
        self.capacity = capacity
        self.__current_bill = 0

    # --- STATIC METHOD ---
    @staticmethod
    def validate_table_id(t_id):
        """Chuẩn hóa và validate mã bàn. Trả về mã chuẩn hoặc None nếu sai định dạng."""
        t_id = str(t_id).strip().upper()
        if t_id.startswith("TB") and len(t_id) >= 3:
            return t_id
        return None

    # --- CLASS METHOD ---
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0.0 <= new_rate <= 0.2:
            cls._vat_rate = new_rate
        else:
            raise ValueError("Tỷ lệ thuế không hợp lệ! (Phải từ 0.0 đến 0.2)")

    @classmethod
    def get_vat_rate(cls):
        return cls._vat_rate

    # --- GETTERS ---
    @property
    def table_id(self):
        return self.__table_id

    @property
    def current_bill(self):
        return self.__current_bill

    @property
    def status(self):
        """Tính toán trạng thái động dựa trên hóa đơn"""
        return "Đang trống" if self.__current_bill == 0 else "Có khách"

    @property
    def final_bill(self):
        """Tính toán tổng tiền bao gồm VAT"""
        return self.__current_bill * (1 + BistroTable._vat_rate)

    # --- INSTANCE METHODS ---
    def order_dish(self, amount):
        if amount <= 0:
            raise ValueError("Vui lòng nhập số tiền là một số nguyên dương!")
        self.__current_bill += amount

    def cancel_dish(self, amount):
        if amount <= 0:
            raise ValueError("Vui lòng nhập số tiền là một số nguyên dương!")
        if amount > self.__current_bill:
            raise ValueError("Lỗi: Số tiền giảm trừ vượt quá giá trị hóa đơn hiện tại!")
        self.__current_bill -= amount

    def checkout(self):
        if self.__current_bill == 0:
            raise ValueError("Lỗi: Bàn này hiện đang trống, không có hóa đơn để thanh toán!")
        
        # Lưu lại tổng tiền để in bill trước khi reset
        total_payment = self.final_bill
        self.__current_bill = 0 # Reset trạng thái bàn
        return total_payment


# ================= MAIN FLOW =================
def find_table(table_records, t_id):
    formatted_id = BistroTable.validate_table_id(t_id)
    if not formatted_id:
        return None
    for table in table_records:
        if table.table_id == formatted_id:
            return table
    return None

def main():
    # Khởi tạo dữ liệu ban đầu
    table_records = [
        BistroTable("TB01", 4),
        BistroTable("TB02", 2),
        BistroTable("TB03", 8)
    ]

    while True:
        print("\n===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - RIKKEI BISTRO =====")
        print("1. Hiển thị sơ đồ & Trạng thái bàn ăn")
        print("2. Gọi món mới (Tăng tiền hóa đơn)")
        print("3. Hủy món / Giảm trừ hóa đơn (Sự cố nhà bếp)")
        print("4. Cập nhật thuế suất VAT toàn nhà hàng")
        print("5. Thanh toán hóa đơn & Trả bàn trống")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == '1':
            print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")
            for idx, table in enumerate(table_records, 1):
                print(f"{idx}. Mã bàn: {table.table_id} | Sức chứa: {table.capacity} người | Tạm tính: {table.current_bill:,.0f}đ \t| Trạng thái: {table.status}")
            print("-" * 34)

        elif choice == '2':
            print("\n--- GỌI MÓN MỚI ---")
            t_id = input("Nhập mã bàn gọi món: ")
            table = find_table(table_records, t_id)
            
            if not table:
                print("Mã bàn không hợp lệ hoặc không tồn tại!")
                continue
                
            try:
                amount = float(input("Nhập giá tiền món ăn mới: "))
                table.order_dish(amount)
                print(f">> Thành công: Đã ghi nhận món ăn {amount:,.0f}đ vào Bàn '{table.table_id}'.")
                print(f">> Số tiền tạm tính hiện tại của bàn: {table.current_bill:,.0f}đ.")
            except ValueError as e:
                if "could not convert" in str(e):
                    print("Vui lòng nhập số tiền là một số nguyên dương!")
                else:
                    print(e)

        elif choice == '3':
            print("\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---")
            t_id = input("Nhập mã bàn cần hủy món: ")
            table = find_table(table_records, t_id)
            
            if not table:
                print("Mã bàn không hợp lệ hoặc không tồn tại!")
                continue
                
            try:
                amount = float(input("Nhập giá trị món muốn giảm trừ: "))
                table.cancel_dish(amount)
                print(f">> Thành công: Đã giảm trừ {amount:,.0f}đ khỏi Bàn '{table.table_id}' do sự cố bếp.")
                print(f">> Số tiền tạm tính còn lại: {table.current_bill:,.0f}đ.")
                if table.current_bill == 0:
                    print(f">> Bàn '{table.table_id}' hiện đã chuyển về trạng thái Đang trống.")
            except ValueError as e:
                if "could not convert" in str(e):
                    print("Vui lòng nhập số tiền là một số nguyên dương!")
                else:
                    print(e)

        elif choice == '4':
            print("\n--- CẬP NHẬT THUẾ SUẤT VAT TOÀN NHÀ HÀNG ---")
            current_vat = BistroTable.get_vat_rate()
            print(f"[HỆ THỐNG] Thuế suất VAT hiện tại là: {current_vat * 100:.0f}% ({current_vat})")
            try:
                new_vat = float(input("Nhập thuế suất VAT mới (ví dụ: 0.1 cho 10%): "))
                BistroTable.update_vat_rate(new_vat)
                print(f">> Thông báo: Rikkei Bistro cập nhật thuế suất VAT mới ở mức {BistroTable.get_vat_rate() * 100:.0f}% thành công!")
            except ValueError as e:
                if "could not convert" in str(e):
                    print("Tỷ lệ thuế không hợp lệ!")
                else:
                    print(e)

        elif choice == '5':
            print("\n--- THANH TOÁN HÓA ĐƠN ---")
            t_id = input("Nhập mã bàn thanh toán: ")
            table = find_table(table_records, t_id)
            
            if not table:
                print("Mã bàn không hợp lệ hoặc không tồn tại!")
                continue
                
            try:
                bill = table.current_bill
                vat = BistroTable.get_vat_rate()
                
                total = table.checkout()
                
                print(f"\n--- HÓA ĐƠN THANH TOÁN BÀN {table.table_id} ---")
                print(f"Số tiền món ăn: {bill:,.0f}đ")
                print(f"Thuế suất VAT áp dụng: {vat * 100:.0f}%")
                print(f"Tổng tiền cần thanh toán (gồm thuế): {total:,.0f}đ")
                print("-" * 35)
                print(f">> Thanh toán thành công! Bàn '{table.table_id}' đã được dọn sạch và chuyển sang trạng thái Đang trống.")
            except ValueError as e:
                print(e)

        elif choice == '6':
            print("\nCảm ơn bạn đã sử dụng hệ thống điều phối bàn ăn Rikkei Bistro!")
            break

        else:
            print("Chức năng không hợp lệ, vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()