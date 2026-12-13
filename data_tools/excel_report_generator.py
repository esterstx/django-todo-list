"""Generate an Excel performance report from campaign data."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from marketing_metrics import analyze, load_campaigns

METRICS = ('impressions', 'clicks', 'conversions', 'spend', 'revenue',
           'ctr_pct', 'cpc', 'cpa', 'conversion_rate_pct', 'roas')
HEADERS = ('Channel', 'Impressions', 'Clicks', 'Conversions', 'Spend', 'Revenue',
           'CTR', 'CPC', 'CPA', 'Conversion rate', 'ROAS')


def style_table(sheet):
    sheet.freeze_panes = 'B2'
    sheet.auto_filter.ref = sheet.dimensions
    for cell in sheet[1]:
        cell.fill = PatternFill('solid', fgColor='26354A')
        cell.font = Font(color='FFFFFF', bold=True)
        cell.alignment = Alignment(vertical='center')
    sheet.row_dimensions[1].height = 25
    for column in sheet.columns:
        width = min(36, max(14, max(len(str(c.value or '')) for c in column) + 2))
        sheet.column_dimensions[get_column_letter(column[0].column)].width = width


def generate(rows: list[dict], output: Path) -> None:
    if output.suffix.lower() != '.xlsx':
        raise ValueError('Output must have .xlsx extension.')
    result = analyze(rows)
    wb = Workbook()
    sheet = wb.active
    sheet.title = 'Channel performance'
    sheet.append(HEADERS)
    for name, stats in result['channels'].items():
        sheet.append([name, *[stats[key] / 100 if key.endswith('_pct') and stats[key] is not None else stats[key] for key in METRICS]])
        # Treat untrusted names as plain text, even if they start with '='.
        sheet.cell(sheet.max_row, 1).data_type = 's'
    sheet.append(['TOTAL', *[result['overall'][key] / 100 if key.endswith('_pct') and result['overall'][key] is not None else result['overall'][key] for key in METRICS]])
    style_table(sheet)
    for row in sheet.iter_rows(min_row=2):
        for cell in row:
            if cell.column in (7, 10):
                cell.number_format = '0.00%'
            elif cell.column in (5, 6, 8, 9, 11):
                cell.number_format = '#,##0.00'
    for cell in sheet[sheet.max_row]:
        cell.font = Font(bold=True)
        cell.fill = PatternFill('solid', fgColor='E1E8F0')
    if result['channels']:
        chart = BarChart()
        chart.title = 'Conversions by channel'
        chart.y_axis.title = 'Conversions'
        chart.add_data(Reference(sheet, min_col=4, min_row=1, max_row=sheet.max_row-1), titles_from_data=True)
        chart.set_categories(Reference(sheet, min_col=1, min_row=2, max_row=sheet.max_row-1))
        sheet.add_chart(chart, 'A' + str(sheet.max_row + 3))
    raw = wb.create_sheet('Source data')
    fields = ('channel', 'campaign', 'impressions', 'clicks', 'conversions', 'spend', 'revenue')
    raw.append(fields)
    for row in rows:
        raw.append([row[k] for k in fields])
        for index in (1, 2):
            raw.cell(raw.max_row, index).data_type = 's'
    style_table(raw)
    notes = wb.create_sheet('Notes')
    for note in ('All monetary values must share a currency and reporting period.',
                 'Blank ratio = undefined (zero denominator).',
                 'Total metrics are calculated from summed inputs, not averaged ratios.',
                 'ROAS = revenue / spend; it is not profit or ROI.'):
        notes.append([note])
    notes.column_dimensions['A'].width = 90
    # Exclusive create avoids overwriting an existing workbook.
    with output.open('xb') as handle:
        wb.save(handle)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--delimiter', default=',')
    args = parser.parse_args()
    try:
        if len(args.delimiter) != 1:
            raise ValueError('Delimiter must contain exactly one character.')
        generate(load_campaigns(args.csv_file, args.delimiter), args.output)
        print(f'Report created: {args.output}')
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(1, f'Error: {exc}\n')


if __name__ == '__main__':
    main()
