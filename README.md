# Amsterdam Airbnb: what drives nightly prices and guest activity?

Exploratory data analysis (cleaning, indicators, comparisons, charts) of the Inside Airbnb data of Amsterdam,
with a small machine learning extension. Final project of *Python for Data Science*, M1, Paris Dauphine - Campus de Tunis.

## Team
- Ahmed Chelaifa
- <teammate name>

## Questions
- **Main question:** what explains the differences in nightly price between Amsterdam Airbnb listings: location, type of place, or type of host?
- Q1: price by neighbourhood and room type.
- Q2: single-listing hosts versus multi-listing hosts.
- Q3: ratings, superhosts, price and estimated occupancy.
- Q4: seasonality of review activity.
- Extension: predict whether a listing is expensive (above the median price) and measure the accuracy of simple models.

## Data
- **Source:** Inside Airbnb, Amsterdam, <https://insideairbnb.com/get-the-data/>
- **Version:** collection of 17 September 2026
- **License:** Creative Commons (see the Inside Airbnb page for the exact terms)
- **Files used:** `listings.csv`, `reviews.csv`, `neighbourhoods.csv`. The calendar is not used.
- The data are not in this repository. See `data/README.md` for the download and placement instructions.

## Setup
Python 3.13 is recommended.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to run
1. Place the three CSV files in `data/` (see `data/README.md`).
2. Open `project.ipynb` (VS Code or Jupyter), select the `.venv` kernel.
3. Restart the kernel and **Run All**. The notebook runs from top to bottom without manual changes and saves its charts in `figures/`.

## Project structure
```
README.md
project.ipynb          main notebook (story, results, charts)
requirements.txt
src/
    cleaning.py        cleaning functions (names, empty columns, price, bathrooms, dates, booleans)
    transformation.py  derived variables, summaries, reviews integration, machine learning pipeline
data/                  raw files (not versioned)
figures/               charts produced by the notebook
```

## Main findings
- The type and size of the place matter most: an entire home costs about twice a private room.
- Among entire homes, the centre and the south are about 1.5 times more expensive than the cheapest neighbourhoods.
- Multi-listing hosts are cheaper, mostly because they rent more private rooms. Superhosts show no clear price premium.
- Review activity grows every year and peaks from April to October.
- A logistic regression predicts whether a listing is expensive with about 78% accuracy (baseline: 50%).

## Limitations
43% of the listings have no price (mostly inactive listings), prices are quotes for upcoming stays, reviews are not bookings,
occupancy is an estimate, and all links are associations, not causes. See the conclusion of the notebook.

## AI usage
See the AI Usage Statement at the end of the notebook.
