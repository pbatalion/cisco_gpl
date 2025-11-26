# Cisco GPL Price Extraction

This repository contains Cisco product data extracted from Cisco Commerce (CCW) for price list management.

## Summary

- **Total Products Extracted:** 2,154
- **Products with Prices:** 100%
- **Source:** Cisco Commerce Build & Price pages

## Folder Structure

```
cisco_gpl/
├── scripts/              # Python extraction scripts
├── templates/            # Original template files
├── source_html/          # HTML files saved from Cisco Commerce
├── extracted_csvs/       # Extracted product data (CSV & XLS)
├── split_csvs/           # Split CSV files (max 450 lines each)
└── upload_xls/           # XLS files formatted for upload
```

## Key Files

### Extracted Data
| File | Description |
|------|-------------|
| `extracted_csvs/cisco_all_products.xls` | All extracted products with Part Number, Description, Price |
| `extracted_csvs/cisco_products_joined.xls` | Joined data with template (includes Internal Reference, Sales Description) |

### Upload Templates
| File | Description |
|------|-------------|
| `upload_xls/cisco_upload_part_1-5.xls` | Original product template split into upload batches |
| `upload_xls/missing_products_upload.xls` | Products that were missing from initial extraction |
| `upload_xls/still_missing_products_upload.xls` | Second batch of missing products |

## Data Columns

### Extracted CSVs
- `Part Number` - Cisco product SKU
- `Product Description` - Product name/description from CCW
- `Unit List Price` - List price in USD (decimal format)

### Joined XLS
- All extracted columns plus:
- `Name` - Original name from template
- `Internal Reference` - Internal reference code
- `Sales Description` - Detailed sales description

## How to Extract More Products

1. Log into Cisco Commerce (CCW)
2. Add products to Build & Price
3. Save the page as HTML: `Cmd+S` (Mac) or `Ctrl+S` (Windows)
4. Save to `source_html/` folder
5. Run the extraction script:

```bash
cd cisco_gpl
python3 scripts/extract_cisco_products.py
```

## Extraction Process

1. HTML pages saved from Cisco Commerce Build & Price
2. BeautifulSoup parses the HTML for product data
3. Extracts: Part Number, Description, Unit List Price
4. Outputs to CSV and XLS formats
5. Joined with original template for complete data

## Notes

- Some part numbers have case differences between template and CCW (e.g., "Faceplate" vs "FACEPLATE")
- All 2,070 template products have been matched and extracted
- 84 additional products were found in CCW that weren't in the original template
