import unittest

from app import _parse_roster_csv, _parse_staffing_role_wage_csv


class StaffingRosterImportTests(unittest.TestCase):
    def test_day_roster_split_names_and_shift(self):
        csv_bytes = (
            'First Name,Last Name,Position,Shift\n'
            'Alex,Smith,Server,5:00 PM - 11:00 PM\n'
            'Jamie,Lee,Bartender,4:00 PM - 12:00 AM\n'
        ).encode('utf-8')

        parsed = _parse_roster_csv(csv_bytes)
        self.assertEqual(parsed['Server'][0]['name'], 'Alex Smith')
        self.assertEqual(parsed['Server'][0]['shift'], '5:00 PM - 11:00 PM')
        self.assertEqual(parsed['Bartender'][0]['name'], 'Jamie Lee')

    def test_split_names_repeated_rates_and_active_dates(self):
        csv_bytes = (
            '"First Name","Last Name","Level 3 - Job","Earning Amount","Earning Rate","End Date","Position"\n'
            '"Alex","Smith","Bartender","0.00","8.35","12/31/2099","Staff Hourly The Draft Room"\n'
            '"Alex","Smith","Bartender","0.00","12.53","12/31/2099","Staff Hourly The Draft Room"\n'
            '"Alex","Smith","Bartender","0.00","16.70","12/31/2099","Staff Hourly The Draft Room"\n'
            '"Alex","Smith","Bartender","0.00","20.00","01/24/2025","Staff Hourly The Draft Room"\n'
        ).encode('utf-8')

        parsed = _parse_staffing_role_wage_csv(csv_bytes)
        self.assertEqual(parsed, [{'name': 'Alex Smith', 'role': 'Bartender', 'wage': 8.35}])

    def test_ignores_rows_without_name_or_role(self):
        csv_bytes = (
            'First Name,Last Name,Level 3 - Job,Earning Amount,Earning Rate,End Date,Position\n'
            ',,Bartender,0.00,10.00,12/31/2099,Staff Hourly The Draft Room\n'
            'Jamie,,Cook,0.00,17.50,12/31/2099,Staff Hourly The Draft Room\n'
        ).encode('utf-8')

        parsed = _parse_staffing_role_wage_csv(csv_bytes)
        self.assertEqual(parsed, [{'name': 'Jamie', 'role': 'Cook', 'wage': 17.5}])


if __name__ == '__main__':
    unittest.main()
