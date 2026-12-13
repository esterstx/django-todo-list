import sys
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'data_tools'))
sys.path.insert(0, str(ROOT / 'automation'))
from marketing_metrics import analyze, load_campaigns, summarize
from excel_report_generator import generate
from duplicate_file_detector import find_duplicates


class MarketingTests(unittest.TestCase):
    def test_weighted_kpis(self):
        rows = load_campaigns(ROOT / 'data_tools/examples/campaigns.csv')
        overall = analyze(rows)['overall']
        self.assertEqual(overall['conversions'], 417)
        self.assertAlmostEqual(overall['cpa'], 8700 / 417)
        self.assertIsNone(analyze(rows)['channels']['Organic']['roas'])

    def test_empty(self):
        self.assertIsNone(summarize([])['ctr_pct'])

    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'invalid.csv'
            path.write_text('channel,campaign,impressions,clicks,conversions,spend,revenue\na,b,10,1,1,-5,0\n')
            with self.assertRaises(ValueError):
                load_campaigns(path)

    def test_excel_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'report.xlsx'
            rows = load_campaigns(ROOT / 'data_tools/examples/campaigns.csv')
            rows[0]['campaign'] = '=1+1'
            generate(rows, path)
            wb = load_workbook(path)
            self.assertEqual(wb['Source data']['B2'].data_type, 's')
            self.assertEqual(wb['Channel performance']['D5'].value, 417)
            wb.close()
            with self.assertRaises(FileExistsError):
                generate(rows, path)


class DuplicateTests(unittest.TestCase):
    def test_same_size_different_content(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'a.txt').write_bytes(b'abc')
            (root / 'b.txt').write_bytes(b'abc')
            (root / 'c.txt').write_bytes(b'xyz')
            result = find_duplicates(root)
            self.assertEqual(len(result['groups']), 1)
            self.assertEqual(result['groups'][0]['files'], ['a.txt', 'b.txt'])
            self.assertEqual(result['redundant_logical_bytes'], 3)
            self.assertEqual(len(list(root.iterdir())), 3)


if __name__ == '__main__':
    unittest.main()
