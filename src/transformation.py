"""Transformation functions for the Inside Airbnb Amsterdam project.

Every function returns a new object and never modifies its input.
"""

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

# Columns used by the machine learning part (price-based columns are excluded on purpose)
NUMBER_COLUMNS = [
    "accommodates",
    "bedrooms",
    "beds",
    "bathrooms",
    "review_scores_rating",
    "number_of_reviews",
    "calculated_host_listings_count",
    "is_superhost",
]
CATEGORY_COLUMNS = ["room_type", "neighbourhood_cleansed", "license_status"]


def count_by(df, column):
    """Count the rows of each category of `column`, with the percentage of all rows."""
    counts = df[column].value_counts(dropna=False)
    return pd.DataFrame({"count": counts, "percent": (counts / len(df) * 100).round(1)})


def price_summary(df, by):
    """Summary of price, rating and activity for each group of the column `by`."""
    summary = df.groupby(by, observed=True).agg(
        listings=("price", "size"),
        median_price=("price", "median"),
        median_price_per_person=("price_per_person", "median"),
        median_rating=("review_scores_rating", "median"),
        median_occupancy_days=("estimated_occupancy_l365d", "median"),
    )
    return summary.round(1)



def add_price_per_person(df):
    """Add the price per night divided by the number of guests the listing accommodates."""
    result = df.copy()
    result["price_per_person"] = result["price"] / result["accommodates"]
    return result


def add_host_type(df):
    """Add the size of the host: single listing, 2 to 4 listings, or 5 and more."""
    result = df.copy()
    result["host_type"] = pd.cut(
        result["calculated_host_listings_count"],
        bins=[0, 1, 4, np.inf],
        labels=["Single listing", "2 to 4 listings", "5+ listings"],
    )
    return result


def add_license_status(df):
    """Add the license status: 'Exempt', 'License number given' or 'No license listed'."""
    result = df.copy()
    is_exempt = result["license"].str.lower() == "exempt"
    status = np.where(result["license"].isna(), "No license listed",
                      np.where(is_exempt, "Exempt", "License number given"))
    result["license_status"] = status
    return result


def add_rating_band(df):
    """Add a rating band: below 4.5, 4.5 to 4.79, 4.8 and above, or 'No rating'."""
    result = df.copy()
    band = pd.cut(
        result["review_scores_rating"],
        bins=[0, 4.5, 4.8, 5.01],
        labels=["Below 4.5", "4.5 to 4.79", "4.8 and above"],
        right=False,
    )
    result["rating_band"] = band.cat.add_categories("No rating").fillna("No rating")
    return result


def reviews_with_listing_info(reviews, listings):
    """Attach the neighbourhood and room type of each listing to its reviews.

    validate="many_to_one" makes pandas raise an error if a listing id appears twice.
    """
    info = listings[["id", "neighbourhood_cleansed", "room_type"]]
    info = info.rename(columns={"id": "listing_id"})
    return reviews.merge(info, on="listing_id", how="left", validate="many_to_one")


def reviews_in_last_months(reviews, scrape_date, months=12):
    """Number of reviews per listing during the `months` months before `scrape_date`."""
    start = scrape_date - pd.DateOffset(months=months)
    recent = reviews[reviews["date"] >= start]
    return recent.groupby("listing_id").size().rename(f"reviews_last_{months}m")


def monthly_review_counts(reviews, years):
    """Table with calendar months (1 to 12) as rows and the chosen years as columns."""
    selected = reviews[reviews["date"].dt.year.isin(years)]
    month = selected["date"].dt.month.rename("month")
    year = selected["date"].dt.year.rename("year")
    return pd.crosstab(month, year)


def make_ml_table(priced_listings):
    """Build the table for the model: features + target `is_expensive`.

    The target is 1 when the price is above the median price of the table, else 0.
    """
    table = priced_listings[
        [c for c in NUMBER_COLUMNS if c != "is_superhost"] + CATEGORY_COLUMNS
    ].copy()
    table["is_superhost"] = priced_listings["host_is_superhost"].astype(int)
    median_price = priced_listings["price"].median()
    table["is_expensive"] = (priced_listings["price"] > median_price).astype(int)
    return table


def build_pipeline(model):
    """Preprocessing + model in one object, so that every step is learned on training data only.

    Numbers: missing values replaced by the median, then scaled.
    Categories: one column of 0/1 per category.
    """
    numbers = Pipeline([
        ("fill_missing", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    preprocessing = ColumnTransformer([
        ("numbers", numbers, NUMBER_COLUMNS),
        ("categories", OneHotEncoder(handle_unknown="ignore"), CATEGORY_COLUMNS),
    ])
    return Pipeline([("prep", preprocessing), ("model", model)])
