from scraper import Scraper
from processor import DataProcessor
from analyzer import AnalyzerVisualizer
from db_handler import DatabaseHandler

# SCRAPING

scraper = Scraper()

scraper.scrape_books()

df = scraper.get_dataframe()

df.to_csv("raw_products.csv", index=False)

# PROCESSING

processor = DataProcessor(df)

processor.clean_data()

processor.add_computed_columns()

processed_df = processor.get_processed_data()

processed_df.to_csv(
    "clean_products.csv",
    index=False
)

# ANALYSIS

analyzer = AnalyzerVisualizer(processed_df)

analyzer.category_summary()

analyzer.top_products()

analyzer.statistics_report()

# DATABASE

db = DatabaseHandler()

db.create_table()

db.insert_products(processed_df)

db.close()

# REPORT

with open(
    "analysis_summary.txt",
    "w"
) as file:

    file.write("PRODUCT ANALYSIS SUMMARY\n")
    file.write("=" * 30 + "\n")

    file.write(
        f"Total Products: {len(processed_df)}\n"
    )

    file.write(
        f"Average Price: {round(processed_df['Price'].mean(),2)}\n"
    )

print("Project Completed Successfully")