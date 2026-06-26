import statistics

class AnalyzerVisualizer:

    def __init__(self, df):
        self.df = df

    def category_summary(self):

        summary = self.df.groupby(
            "Category"
        ).agg({
            "ProductID": "count",
            "Price": "mean",
            "Rating": "median",
            "Estimated_Revenue": "sum"
        })

        print(summary)

    def top_products(self):

        top_products = self.df[
            (self.df["Price"] > 40)
            |
            (self.df["Rating"] > 4)
        ]

        print(
            top_products[
                ["ProductName", "Price", "Rating"]
            ].head()
        )

    def statistics_report(self):

        mean_price = statistics.mean(
            self.df["Price"]
        )

        std_price = statistics.stdev(
            self.df["Price"]
        )

        print("Average Price:", round(mean_price, 2))
        print("Standard Deviation:", round(std_price, 2))