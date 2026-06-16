import logging


logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


devices_list = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1200.0,
        "new_index": 1200.0,
        "status": "Normal",
    },
    {
        "id": "M02",
        "location": "Electrical Shop B",
        "old_index": 2000.0,
        "new_index": 60000.0,
        "status": "Overload",
    },
]


def show_devices(devices_list):
    """Chức năng 1: Truy vấn và hiển thị danh sách thiết bị"""
    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

   
    print(
        f"{'MÃ THIẾT BỊ':<15} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':>15} | {'CHỈ SỐ MỚI':>15} | {'TRẠNG THÁI':<15}"
    )
    print("-" * 95)
    for d in devices_list:
        print(
            f"{d['id']:<15} | {d['location']:<25} | {d['old_index']:>15.2f} | {d['new_index']:>15.2f} | {d['status']:<15}"
        )


def update_indices(devices_list):
    """Chức năng 2: Cập nhật chỉ số điện năng tiêu thụ"""
    logger.debug(
        f"Đang tiến hành cập nhật chỉ số cho hệ thống gồm {len(devices_list)} thiết bị"
    )
    id_input = input("Nhập mã thiết bị cần cập nhật chỉ số: ")

   
    device = next((d for d in devices_list if d["id"] == id_input), None)
    if not device:
        print(
            "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!"
        )
        return


    while True:
        try:
            old_index = float(input("Nhập chỉ số cũ: "))
            new_index = float(input("Nhập chỉ số mới: "))

            if old_index < 0 or new_index < 0:
                logger.error("[Lỗi]: Người dùng nhập chỉ số âm")
                print(
                    "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!"
                )
                continue

            if new_index < old_index:
                logger.error("[Lỗi]: Chỉ số mới nhỏ hơn chỉ số cũ")
                print(
                    "[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!"
                )
                continue

            
            device["old_index"] = old_index
            device["new_index"] = new_index
            logger.info(f"[Thành công]: Đã check-in số liệu cho thiết bị {id_input}")
            print(f"[Thành công]: Đã cập nhật chỉ số cho thiết bị {id_input}")
            break
        except ValueError:
            logger.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng số tại ô chỉ số điện")
            print(
                "[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!"
            )


def trigger_overload_alert(devices_list):
    """Chức năng 3: Kích hoạt cảnh báo quá tải"""
    id_input = input("Nhập mã thiết bị cần cập nhật: ")

    device = next((d for d in devices_list if d["id"] == id_input), None)
    if not device:
        print(
            "[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!"
        )
        return

    consumption = device["new_index"] - device["old_index"]
    if consumption > 5000:
        if device["status"] == "Normal":
            device["status"] = "Overload"
            logger.warning(
                f"[Cảnh báo]: Thiết bị {id_input} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!"
            )
            print(
                f"[Thành công]: Thiết bị {id_input} đã được chuyển sang trạng thái OVERLOAD"
            )
        elif device["status"] == "Overload":
            print(
                "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!"
            )
    else:
        print(
            f"[Thông báo]: Lượng điện tiêu thụ ({consumption} kWh) chưa vượt ngưỡng an toàn."
        )


def calculate_energy_financials(devices_list):
    """Chức năng 4: Tính tổng lượng điện & Chi phí năng lượng (Lõi xử lý tài chính)"""
    if not devices_list:
        return (0.0, 0.0, 0.0)

    logger.debug(f"Đang tính toán chi phí năng lượng cho {len(devices_list)} thiết bị")
    total_kwh = sum(d["new_index"] - d["old_index"] for d in devices_list)

    base_price = 3000
    discount_percent = 0.0

    if total_kwh >= 50000:
        discount_percent = 3.0

    total_cost = total_kwh * base_price
    discount_amount = total_cost * (discount_percent / 100)
    final_cost = total_cost - discount_amount

    return (float(total_kwh), float(discount_percent), float(final_cost))


def main():
    """Hàm điều phối Menu chính"""
    while True:
        print("\nSMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Mời chọn chức năng (1-5): "))

            if choice < 1 or choice > 5:
                raise ValueError

            if choice == 1:
                show_devices(devices_list)
            elif choice == 2:
                update_indices(devices_list)
            elif choice == 3:
                trigger_overload_alert(devices_list)
            elif choice == 4:
                # Kiểm tra danh sách rỗng trước khi hiển thị kết quả
                if not devices_list:
                    print("Hệ thống hiện chưa có thiết bị giám sát nào!")
                else:
                    total_kwh, discount, final_cost = calculate_energy_financials(
                        devices_list
                    )
                    print(f"Tổng kWh tiêu thụ thực tế: {total_kwh:,.2f} kWh")
                    print(f"Mức chiết khấu áp dụng: {discount}%")
                    print(
                        f"Tổng tiền thanh toán (sau chiết khấu): {final_cost:,.2f} VND"
                    )
            elif choice == 5:
                print("Đã thoát chương trình.")
                break
        except ValueError:
            logger.error("[Lỗi]: Kỹ thuật viên nhập sai định dạng tại Menu")
            print(
                "[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!"
            )


if __name__ == "__main__":
    main()
