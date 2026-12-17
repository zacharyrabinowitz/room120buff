import unittest
from types import SimpleNamespace

from app import _brief_shift_sort_key, _brief_staff_sort_key


class DailyBriefShiftSortTests(unittest.TestCase):
    def test_orders_by_start_then_position_then_end(self):
        staff = [
            SimpleNamespace(role='server', shift_time='5pm - 11pm'),
            SimpleNamespace(role='Cook', shift_time='5pm - 10pm'),
            SimpleNamespace(role=' SERVER ', shift_time='5pm - 9pm'),
            SimpleNamespace(role='cook', shift_time='4pm - 11pm'),
            SimpleNamespace(role=None, shift_time='3pm - 9pm'),
            SimpleNamespace(role='Cook', shift_time='5pm - 8pm'),
            SimpleNamespace(role='Server', shift_time='unknown'),
        ]
        self.assertEqual(
            [(entry.role, entry.shift_time) for entry in sorted(staff, key=_brief_staff_sort_key)],
            [(None, '3pm - 9pm'), ('cook', '4pm - 11pm'),
             ('Cook', '5pm - 8pm'), ('Cook', '5pm - 10pm'),
             (' SERVER ', '5pm - 9pm'), ('server', '5pm - 11pm'),
             ('Server', 'unknown')],
        )

    def test_orders_by_start_then_end_and_keeps_unknown_last(self):
        shifts = ['5–11pm', '4:00 PM - 10:00 PM', '5:00 PM - 9:00 PM', '', '5pm - 1am']
        staff = [SimpleNamespace(shift_time=shift) for shift in shifts]
        self.assertEqual(
            [entry.shift_time for entry in sorted(staff, key=_brief_shift_sort_key)],
            ['4:00 PM - 10:00 PM', '5:00 PM - 9:00 PM', '5–11pm', '5pm - 1am', ''],
        )

    def test_midnight_and_invalid_times(self):
        shifts = ['11pm - 2am', '11pm - 12am', '11pm - 1am', '25:30 - 26:00']
        staff = [SimpleNamespace(shift_time=shift) for shift in shifts]
        self.assertEqual(
            [entry.shift_time for entry in sorted(staff, key=_brief_shift_sort_key)],
            ['11pm - 12am', '11pm - 1am', '11pm - 2am', '25:30 - 26:00'],
        )


if __name__ == '__main__':
    unittest.main()