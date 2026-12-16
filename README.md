# Data Analytics Portfolio

A collection of hands-on data analytics projects built with **SQL
Server, Python, Pandas, and Jupyter Notebook**. This repository
documents my practice in exploring real-world datasets, cleaning
inconsistent data, writing analytical queries, and finding patterns that
can support data-driven decisions.

The projects cover three different datasets and demonstrate two
important parts of the analytics workflow: **preparing data so it can be
trusted** and **analyzing it to answer meaningful questions**.

------------------------------------------------------------------------

## Projects

### 1. COVID-19 Data Exploration --- SQL

**Goal:** Explore the spread and impact of COVID-19 across countries and
continents, then examine vaccination progress over time.

Using the `CovidDeaths` and `CovidVaccinations` tables, I wrote SQL
queries to investigate:

-   Total cases compared with total deaths, including the death
    percentage for a selected country such as Uzbekistan.
-   Cases as a percentage of each country's population.
-   Countries with the highest infection counts and infection rates
    relative to population.
-   Countries and continents with the highest recorded death counts.
-   Global case totals, death totals, and the overall death percentage.
-   Vaccination progress over time, using a rolling cumulative total for
    each location.

**SQL techniques demonstrated:**

-   `SELECT`, filtering with `WHERE` and `LIKE`, sorting, and
    aggregation.
-   `GROUP BY`, `MAX()`, `SUM()`, and type conversion with `CAST()` /
    `CONVERT()`.
-   `JOIN` to combine death and vaccination datasets.
-   Window functions with `SUM() OVER (PARTITION BY ... ORDER BY ...)`.
-   Common Table Expressions (CTEs).
-   Temporary tables.
-   Views for storing a reusable vaccination-progress query.

**Main takeaway:** SQL can turn raw, date-based public-health records
into comparable indicators at country, continent, and global levels.

### 2. Nashville Housing Data Cleaning --- SQL

**Goal:** Clean and standardize a housing dataset to make it more
consistent and easier to analyze.

The SQL script works through several common data-quality problems:

-   Standardizing sale dates and creating a date-only column.
-   Filling missing property addresses by matching records with the same
    parcel ID.
-   Splitting property addresses into separate address and city fields.
-   Splitting owner addresses into address, city, and state fields.
-   Converting `Y` / `N` values in `SoldAsVacant` into `Yes` / `No`.
-   Identifying potential duplicate records with `ROW_NUMBER()` and a
    CTE.
-   Removing unused columns after the required fields have been
    extracted.
-   Checking differences between `TotalValue` and the sum of `LandValue`
    and `BuildingValue`.
-   Grouping properties into construction-era categories and comparing
    average sale prices.

The script also includes commented examples of importing data with
`BULK INSERT` and `OPENROWSET`. These approaches require the relevant
SQL Server configuration and provider support.

**SQL techniques demonstrated:**

-   `UPDATE`, `ALTER TABLE`, and `DROP COLUMN`.
-   `ISNULL()` and `CASE` expressions.
-   `SUBSTRING()`, `CHARINDEX()`, `LEN()`, `REPLACE()`, and
    `PARSENAME()`.
-   Self-joins for filling missing values.
-   `ROW_NUMBER()` with `PARTITION BY`.
-   CTEs, conditional categorization, and aggregate analysis.

**Main takeaway:** Data cleaning is not just about removing missing
values. It also means standardizing formats, restructuring fields,
checking consistency, and identifying records that may need further
review.

### 3. Movie Dataset --- Data Cleaning & Exploration with Python

**Goal:** Prepare a movie dataset for analysis and explore relationships
between movie characteristics, budgets, and gross earnings.

The Jupyter Notebook uses a movie dataset containing **7,668 records and
15 original columns**. The fields include movie title, rating, genre,
release information, score, votes, director, writer, cast, country,
budget, gross earnings, production company, and runtime.

The notebook covers:

-   Loading the dataset with Pandas.
-   Inspecting the dataset structure and column data types.
-   Measuring missing values in each column.
-   Filling missing budget and gross values with `0` and converting
    those columns to integer types.
-   Extracting the release year from the `released` field into a
    separate `year_correct` column.
-   Converting categorical text columns into numeric category codes for
    correlation analysis.
-   Exploring correlations between numeric features.
-   Visualizing the relationship between movie budget and gross earnings
    with a scatter plot.
-   Creating a correlation heatmap with Seaborn.

**Python libraries demonstrated:**

-   **Pandas** --- loading, inspecting, and transforming tabular data.
-   **NumPy** --- handling missing-value calculations and numerical
    operations.
-   **Matplotlib** --- plotting and visualizing data.
-   **Seaborn** --- creating a correlation heatmap.

**Main takeaway:** Python provides a flexible workflow for inspecting,
cleaning, transforming, and visualizing datasets before drawing
conclusions from them.

------------------------------------------------------------------------

## Tools & Technologies

  -----------------------------------------------------------------------
  Tool / Technology                   How it is used
  ----------------------------------- -----------------------------------
  Microsoft SQL Server                Querying and cleaning relational
                                      datasets

  SQL                                 Data exploration, aggregation,
                                      joins, window functions, and
                                      transformations

  Python                              Data preparation and analysis

  Jupyter Notebook                    Writing and documenting the
                                      analysis workflow

  Pandas                              DataFrame operations and data
                                      cleaning

  NumPy                               Numerical operations and
                                      missing-value checks

  Matplotlib                          Data visualization

  Seaborn                             Statistical visualization and
                                      correlation heatmaps

  Git & GitHub                        Version control and project
                                      documentation
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## Repository Structure

The exact folder and file names may differ depending on how the
repository is organized. A suggested structure is:

``` text
data-analytics-portfolio/
│
├── SQL/
│   ├── COVID-19-Data-Exploration.sql
│   └── Nashville-Housing-Data-Cleaning.sql
│
├── Python/
│   └── Movie-Dataset-Cleaning-and-Exploration.ipynb
│
└── README.md
```

------------------------------------------------------------------------

## Getting Started

### SQL projects

1.  Install or open **Microsoft SQL Server** and SQL Server Management
    Studio (SSMS).
2.  Create or select a database for the projects.
3.  Import the required datasets and make sure the table names match
    those used in the scripts.
4.  Open the relevant `.sql` file in SSMS.
5.  Review the queries and execute them against your database.

The SQL scripts currently reference tables such as `CovidDeaths`,
`CovidVaccinations`, and `NashvilleHousing`. Update database and table
names if your local setup uses different names.

### Python project

1.  Install Python and Jupyter Notebook, or use an environment such as
    Anaconda.

2.  Install the required libraries:

    ``` bash
    pip install pandas numpy matplotlib seaborn jupyter
    ```

3.  Open the movie analysis notebook.

4.  Update the CSV file path in the notebook to point to your local copy
    of the movie dataset.

5.  Run the notebook cells in order.

> **Note:** The datasets are separate from the analysis code unless they
> are included in the repository. You will need the corresponding source
> files or database tables to reproduce the results.

------------------------------------------------------------------------

## What I Practiced

Across these projects, I worked on:

-   Exploring unfamiliar datasets and understanding their structure.
-   Identifying missing, inconsistent, and potentially duplicated data.
-   Cleaning and transforming data with SQL and Python.
-   Combining datasets and calculating useful metrics.
-   Using SQL window functions, CTEs, temporary tables, and views.
-   Applying Pandas transformations and categorical encoding.
-   Visualizing relationships and interpreting correlation results.
-   Organizing analytical work into reproducible scripts and notebooks.

## Project Status

These are learning and portfolio projects. They demonstrate practical
exercises in data exploration, data cleaning, and introductory analysis.
The results should be interpreted in the context of each dataset and its
data-quality limitations.

------------------------------------------------------------------------

*Thanks for visiting this repository. Feel free to explore the SQL
scripts and Jupyter Notebook.*
