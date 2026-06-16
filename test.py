import unittest
from main import calculate_energy_financials

class TestEnergyFinancials(unittest.TestCase):
    def test_empty_devices_list(self):
        """1. Kiểm thử danh sách rỗng bảo đảm trả về tuple các số 0"""
        empty_list = []
        result = calculate_energy_financials(empty_list)
        self.assertEqual(result, (0.0, 0.0, 0.0))

    def test_financials_with_discount(self):
        """2. Kiểm thử mốc đạt chiết khấu 3% khi tổng thụ năng lượng >= 50,000 kWh"""
        devices = [
            {"id": "M01", "location": "Test Location", "old_index": 0.0, "new_index": 50000.0, "status": "Normal"}
        ]
        total_kwh, discount, final_cost = calculate_energy_financials(devices)
        
        self.assertEqual(total_kwh, 50000.0)
        self.assertEqual(discount, 3.0)
        # 50,000 kWh * 3000 VND * 97% = 145,500,000 VND
        self.assertEqual(final_cost, 145500000.0)

    def test_financials_no_discount(self):
        """3. Kiểm thử mốc không đạt chiết khấu (0%) khi tổng thụ năng < 50,000 kWh"""
        devices = [
            {"id": "M02", "location": "Test Location", "old_index": 100.0, "new_index": 200.0, "status": "Normal"}
        ]
        total_kwh, discount, final_cost = calculate_energy_financials(devices)
        
        self.assertEqual(total_kwh, 100.0)
        self.assertEqual(discount, 0.0)
        # 100 kWh * 3000 VND = 300,000 VND
        self.assertEqual(final_cost, 300000.0)

if __name__ == '__main__':
    unittest.main()