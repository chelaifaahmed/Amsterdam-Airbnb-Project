"""Cleaning functions for the Inside Airbnb Amsterdam project.

Every function returns a new object and never modifies its input.
"""

import pandas as pd

# The raw listings file has 90 columns, many of them URLs or free text.
# These are the ones useful for this analysis.
LISTING_COLUMNS = [
    "id",
    "host_id",
    "last_scraped",
    "host_is_superhost",
    "neighbourhood_cleansed",
    "latitude",
    "longitude",
    "property_type",
    "room_type",
    "accommodates",
    "bathrooms_text",
    "bedrooms",
    "beds",
    "price",
    "minimum_nights",
    "availability_30",
    "availability_90",
    "availability_365",
    "number_of_reviews",
    "number_of_reviews_ltm",
    "first_review",
    "last_review",
    "review_scores_rating",
    "review_scores_cleanliness",
    "review_scores_location",
    "review_scores_value",
    "license",
    "calculated_host_listings_count",
    "estimated_occupancy_l365d",
    "estimated_revenue_l365d",
    "reviews_per_month",
]


def standardise_columns(df):
    """Return a copy with clean column names: no spaces around, lower case, '_' instead of spaces."""
    result = df.copy()
    result.columns = result.columns.str.strip().str.lower().str.replace(" ", "_")
    return result


def find_empty_columns(df):
    """Return the names of the columns that contain only missing values."""
    return df.columns[df.isna().all()].tolist()


def drop_empty_columns(df):
    """Return a copy without the columns that contain only missing values."""
    return df.drop(columns=find_empty_columns(df))


def select_columns(df, columns):
    """Return a copy with only the wanted columns (the ones that exist in df)."""
    wanted = [column for column in columns if column in df.columns]
    return df[wanted].copy()


def strip_text(df):
    """Return a copy where text columns have no leading or trailing spaces."""
    result = df.copy()
    for column in result.columns:
        if pd.api.types.is_string_dtype(result[column]) or result[column].dtype == "object":
            result[column] = result[column].str.strip()
    return result


def price_to_float(prices):
    """Convert prices written like '$1,250.00' into numbers (1250.0)."""
    return pd.to_numeric(prices.str.replace(r"[$,]", "", regex=True), errors="coerce")


def bathrooms_from_text(text):
    """Extract the number of bathrooms from text such as '1.5 shared baths'.

    'Half-bath' has no digit, so it is set to 0.5.
    """
    number = pd.to_numeric(text.str.extract(r"(\d+\.?\d*)")[0], errors="coerce")
    is_half_bath = text.str.contains("half", case=False, na=False)
    return number.mask(is_half_bath, 0.5)


def letters_to_bool(series):
    """Convert 't' / 'f' into True / False (missing values stay missing)."""
    return series.map({"t": True, "f": False}).astype("boolean")


def parse_dates(df, columns):
    """Return a copy where the given columns are converted to datetime."""
    result = df.copy()
    for column in columns:
        result[column] = pd.to_datetime(result[column], errors="coerce")
    return result
