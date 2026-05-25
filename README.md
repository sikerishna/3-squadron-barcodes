# 3-squadron-barcodes
Script to create barcodes for new personnel
Done — created the README here:

README.md
# 3 Squadron Barcode Generator

This script generates printable barcode labels for new personnel from a CSV file.

This script reads details from a CSV file and creates an A4 PDF containing Code 39 barcode labels. The layout is designed for 3 columns by 7 rows per page, producing up to 21 labels per sheet.

## Requirements

- Python 3
- `reportlab`

Install the required Python package:

```bash
pip install reportlab
```

## CSV Input Format

The script expects a CSV file with a header row.

### Column Headers

| Column | Description |
| --- | --- |
| `cadet_id` | The cadet ID to encode into the barcode |
| `first_name` | First name |
| `last_name` | Last name |
| `unit` | Unit name to print on the label |


## Example CSV

```csv
cadet_id,first_name,last_name
ATC001,John,Smith
ATC002,Jane,Doe
```

You can also use a `name` column instead:

## Usage

Run the script from the command line:

```bash
python 3sqnbarcodes.py <barcodes.csv> <barcodes.pdf>
```

Example:

```bash
python 3sqnbarcodes.py cadets.csv 3sqn-barcodes.pdf
```

When successful, the script will print:

```text
Created: 3sqn-barcodes.pdf
```

## Output

The generated PDF contains barcode labels with:

- Cadet ID
- Cadet name
- Code 39 barcode
- Human-readable cadet ID below the barcode
- Unit name

The page layout is:

- Paper size: A4
- Columns: 3
- Rows: 7
- Labels per page: 21
- Label size: 64 mm x 38 mm

## Notes

- Rows without a `cadet_id` are skipped.
- Cadet IDs are converted to uppercase for barcode generation and display below the barcode.
- The barcode uses Code 39 format.
- The PDF is designed for printing, so check printer scaling settings before printing. Use actual size / 100% scale where possible.

## Troubleshooting

### `ModuleNotFoundError: No module named 'reportlab'`

Install ReportLab:

```bash
pip install reportlab
```

### `CSV has no header row.`

Make sure the CSV file includes column names on the first line.

### `No cadets found in CSV (check headers and data).`

Make sure your CSV contains at least one row with a valid `cadet_id`.

## File

Main script:

```text
3sqnbarcodes.py
```
