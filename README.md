# Brazilian E-Commerce Analysis (Olist Dataset)

A Python data analysis project exploring customer behavior, product trends, and regional spending patterns on the Brazilian e-commerce platform Olist.

This is one of my early Python projects, built while learning data analysis fundamentals.

---

## What this project does

- Loads and merges 7 relational CSV tables from the official Olist dataset
- Cleans and preprocesses data: removes unused columns, translates product categories from Portuguese to English, converts date strings to datetime format
- Analyzes the top 10 most popular product categories by order volume
- Explores shopping seasonality across months (2016–2018)
- Creates a geographic choropleth map of Brazil showing total customer spending per state

---

## Key findings

- **Bed, bath & table** was the most ordered category, followed by health & beauty and sports & leisure
- Sales peak in **May and August**, with a visible drop in Q4 — partly explained by the dataset ending in October 2018
- **São Paulo** generates by far the highest spending of any Brazilian state, with a clear concentration of e-commerce activity in the southeast

---

## Charts

### Most Popular Product Categories
![Most Popular Categories](charts/most_popular_categories.png)

### Shopping Seasonality (2016–2018)
![Shopping Seasonality](charts/shopping_season.png)

### E-commerce Expenses per Region
![Expenses Map](charts/expenses_map.png)

---

## Data quality notes

- The first dataset tested had unrealistic category distribution — I switched to the official Olist dataset after identifying the problem
- 278 customers (0.3%) had no matching zip code in the geolocation table and were excluded from the geographic analysis
- The dataset covers September 2016 – October 2018, so Q4 seasonality dips should be interpreted with caution

---

## Technologies used

- Python 3.13
- pandas
- matplotlib
- geobr
- geopandas

---

## How to run

1. Clone the repository
2. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle and place the CSV files in a folder called `archive (1)`
3. Install dependencies:
pip install -r requirements.txt
4. Run the analysis:
python main.py
---

## Output files

- `charts/most_popular_categories.png` — bar chart of top 10 product categories
- `charts/shopping_season.png` — line chart of monthly order distribution
- `charts/expenses_map.png` — choropleth map of total spending per Brazilian state

---

## What I learned

This was my most complex project so far in terms of data structure. Working with 7 relational tables required thinking about data at multiple levels — which tables to join, in what order, and through which keys.

For the first time I did extensive data cleaning on a real-world dataset: identifying duplicate rows, handling missing values with context rather than just dropping them, translating category names programmatically using a dictionary built from a separate CSV, and converting date strings to datetime.

Choosing what to analyze was itself a challenge — the Olist dataset has many possible directions including reviews, sellers, and delivery times. I narrowed it down to three analyses that tell a coherent story about customer behavior, and I'm aware there's more to explore in future iterations.

The bar and line charts built on skills from my previous projects, but creating a geographic choropleth map was completely new territory. It required research into geobr and geopandas, aggregating GPS coordinates by zip code, and merging data across four tables before a single line of visualization code.

I also learned to validate my data choices — like switching datasets when the first one showed unrealistic distributions, and consciously deciding to keep 0.3% of unmatched customers out of scope rather than treating it as an error.

---

## Author

LSiLing | [GitHub](https://github.com/LSiLing)