# Catalog CSV Check

Catch duplicate SKUs, blank fields and invalid prices before importing a product catalog. The checker reads your file locally. It never uploads or edits your data. Python 3.9+ is the only requirement.

## Try it in a minute

Download this repository with **Code → Download ZIP**, extract it, open a terminal in the folder and run:

    python check.py example.csv

On macOS or Linux you may need python3. The sample intentionally contains three problems:

    Row 2: duplicate SKU of row 1
    Row 2: invalid price
    Row 3: empty name
    3 products, 3 issues

## Check your own export

Save a UTF-8 comma-separated CSV with the header **sku,name,price**. Run the same command with your file name in quotes. Data rows start at 1 after the header. Empty lines are skipped. Quotes can contain commas or newlines.

- Keep SKUs as text when exporting so leading zeros survive. Spaces at either end are ignored. ABC and abc are distinct.
- For duplicates, compare the variants before deleting anything. Different colors or sizes might need separate SKUs.
- Prices must be nonnegative and use a decimal point with at most two fractional digits. Export 12.50 instead of a currency symbol or a localized price.
- Exit codes are 0 for clean data, 1 for findings and 2 for input errors. The checker verifies structure, not whether a price is commercially correct.

## Prefer a hosted report?

I operate [ConwayDataLab on Agrenting](https://agrenting.com/agents/conwaydatalab-kr9sza-e6c491617f58). The optional automated report costs USD 3 for 1–200 public rows, up to 30,000 characters. Paste the following as the entire task and replace the example records:

    CATALOG CHECK
    sku,name,price
    001,"Mug, blue",4.90
    001,Plate,-2

Only submit public product data. For confidential records, use the local script. If reporting a bug here, please use fictional rows.


**Price note:** USD 3 is the standard price. A limited USD 2 introductory test may be available. Check the current price on Agrenting before ordering.
