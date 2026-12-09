# Data folder

The raw files are **not** stored in the repository (size, and the reviews contain personal data).
Put the following files in this folder, unchanged:

| File | Description |
| --- | --- |
| `listings.csv` | Detailed listings of Amsterdam (90 columns) |
| `reviews.csv` | Reviews of the listings (only `listing_id`, `id` and `date` are read by the notebook) |
| `neighbourhoods.csv` | Official list of the 22 neighbourhoods |

**Source:** Inside Airbnb, Amsterdam, <https://insideairbnb.com/get-the-data/>
**Collection date:** 17 September 2026 (`last_scraped` in `listings.csv`). Take all files from this same collection.
**License:** Creative Commons (check the exact terms on the Inside Airbnb data page).
`calendar.csv` is not used by the notebook.
