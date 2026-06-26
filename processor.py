print("NEW PROCESSOR FILE LOADED")

import pandas as pd
import numpy as np

class DataProcessor:

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    def __init__(self, df):
        self.df = df

    def clean_data(self):

        # Remove weird symbols from price
        self.df["Price"] = (
            self.df["Price"]
            .astype(str)
            .str.replace("Â", "", regex=False)
            .str.replace("£", "", regex=False)
            .str.strip()
        )

        # Convert to numeric
        self.df["Price"] = pd.to_numeric(
            self.df["Price"],
            errors="coerce"
        )

        # Convert ratings to numbers
        self.df["Rating"] = self.df["Rating"].map(
            self.rating_map
        )

        # Remove duplicates
        self.df.drop_duplicates(inplace=True)

        # Fill missing values
        self.df.fillna(0, inplace=True)

    def add_computed_columns(self):

        # Final Price
        self.df["Final_Price"] = (
            self.df["Price"]
            - (
                self.df["Price"]
                * self.df["Discount"]
                / 100
            )
        )

        # Estimated Revenue
        self.df["Estimated_Revenue"] = (
            self.df["Final_Price"]
            * self.df["NumberOfReviews"]
        )

        # Average Score
        self.df["Average_Score"] = (
            self.df["Rating"]
            * self.df["NumberOfReviews"]
        )

    def get_processed_data(self):
        return self.df