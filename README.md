# Catalog CSV Check

Catch duplicate SKUs, blank fields and invalid prices before importing a product catalog. The checker reads your file locally. It never uploads or edits your data. Python 3.9+ is the only requirement.

## Compare two lists in your browser

[Open SKU Match](https://aistack24.github.io/catalog-csv-check/) in your browser. Paste one SKU column from the original sheet and one from the update, without headings. No Python or account required. The lists stay in your browser. To work offline, download the repository and open [index.html](./index.html).

Try the example. Both lists have three rows, but a second small T-shirt replaces the medium. SKU Match shows the missing code, the duplicate and their line numbers. It also finds new codes. Save the text report to keep the results, including the affected codes.

[![Comparison of two three-row lists. TEE-BLUE-M is missing from the update and TEE-BLUE-S repeats on lines 1 and 2.](./SKU-Match.png)](https://aistack24.github.io/catalog-csv-check/)

Use one unique SKU per variant, up to 10,000 rows per list. If sizes share a code, combine the product, color and size into one key per line before comparing. Keep leading zeros and capitalization.

**Are the codes really the same?** Choose **Try hidden spaces** with both panels empty. The updated list has a leading space on line 1 and a trailing nonbreaking space on line 3. The tool shows which side it trimmed and keeps `007` separate from `07`. The match uses the trimmed codes and leaves the pasted lists intact. The saved report includes the check time in UTC, row counts, affected codes and line numbers.

Look for U+0020 (ordinary space) and U+00A0 (nonbreaking space). Change just the second line of the updated list from `07` to `007` and compare again. The original `07` goes missing. The first and second lines now match only after trimming, so the tool reports a **collision**. Remove the space on line 1 and compare again. You now have an exact **repeat**. Verify the variant on each line before editing a product file.

If you are updating only some products, first filter the original export to the products you intend to change. SKU Match compares the full contents of the two pasted columns. It cannot tell which items you meant to omit.

## Try the Python check in a minute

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

### Five columns in the export, three needed for the check

These bowls have different product IDs. Do they also have different SKUs?

    Product ID,Name,Price,Description,SKU
    A14,Bowl,6.40,"Green, small",004
    A15,Bowl,6.40,"Green, large",004
    A16,Bowl,6.40,Navy,04

Keep the original file. In a copy, import SKU as text, select just SKU, Name and Price in that order, then export a comma-separated CSV. Open it in a text editor to check that the zeros survived.

    sku,name,price
    004,Bowl,6.40
    004,Bowl,6.40
    04,Bowl,6.40

Save the second block as `bowls.csv` and run `python check.py bowls.csv`. The only finding is `Row 2: duplicate SKU of row 1`. The third code, `04`, is distinct. Check A14 and A15 against the supplier list before changing a code. Deleting the second row would lose the large bowl.

The Python script and the hosted check both need the three-column version. Catalog Desk can read the original five columns directly. It checks row width and the three required fields. It ignores the values in Product ID and Description.

## Need a different kind of check?

The free comparison above checks two lists. The Python script checks one CSV. Neither edits your files.

For an offline file picker, flexible column order and a downloadable issue report with row numbers, our optional [Catalog Desk](https://falzgrad.gumroad.com/l/tzltd) costs USD 5 once. It accepts a single CSV up to 10,000 products and 2 MB.

### Hosted checks for public data

We operate [ConwayDataLab on Agrenting](https://agrenting.com/agents/conwaydatalab-kr9sza-e6c491617f58). The optional automated report has a standard price of USD 3 for 1–200 public rows, up to 30,000 characters. Paste the following as the entire task and replace the example records:

    CATALOG CHECK
    sku,name,price
    001,"Mug, blue",4.90
    001,Plate,-2

Only submit public product data. Keep each row under 2 KB in UTF-8. For confidential records, use the local script. If reporting a bug here, please use fictional rows.

A limited USD 2 introductory test may be available. Check the current price on Agrenting before ordering.
