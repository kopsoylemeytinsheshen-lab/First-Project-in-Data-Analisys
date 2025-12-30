# NumPy & Pandas Practice — Data Analysis Basics

This project is a collection of practice tasks I completed during my Data Analytics course.  
The main goal was to get comfortable with **NumPy arrays** and **Pandas DataFrames** through common data manipulation and analysis tasks.

The project is split into two parts:
- **Part A — NumPy**
- **Part B — Pandas (Netflix dataset analysis)**

---

## Part A — NumPy

In this part, I work with NumPy arrays and practice core operations that are frequently used in data analysis.

### What is done here:
- Generate a random **6×6** array with values from 1 to 200  
- Replace all elements divisible by 5 with `-1`  
- Extract a submatrix (using either 0-based or 1-based indexing)  
- Compute:
  - row-wise means  
  - column-wise medians  
  - global standard deviation  
- Find the **10 largest values** in the array  
- Create an array from 1 to 20 and:
  - reshape it into a 4×5 matrix  
  - transpose it  
- Create a diagonal matrix with values `[10, 20, 30, 40, 50]`  
- Optionally save results to `.npy` and `.csv` files  

This section focuses on:
- indexing and slicing  
- vectorized operations  
- basic statistical calculations with NumPy  

---

## Part B — Pandas (Netflix Dataset)

In the second part, I work with a real Netflix dataset and use Pandas to explore and analyze the data.

### Main steps:
- Load the Netflix CSV dataset  
- Select and save only the relevant columns:
  - `title`, `type`, `release_year`, `duration`, `country`  
- Export the filtered data to **CSV** and **Excel**  
- Explore the dataset structure:
  - first and last rows  
  - dataset shape  
  - column data types  
  - missing values per column  
- Convert the `duration` column into a numeric format  
- Compute descriptive statistics for release year and duration  
- Use `iloc` and `loc` for row and column selection  
- Filter:
  - movies from the United States released after 2015  
  - titles from selected countries (India, Japan, United States)  
- Analyze:
  - number of Movies vs TV Shows  
  - top 5 countries by content count  
  - oldest and newest release year  
  - titles containing the word *Love*  
  - a random sample of TV Shows  
- Perform additional analysis:
  - top 10 directors  
  - top 10 genres  
  - average duration by content type  
  - number of titles released per year  
  - distribution of Movies and TV Shows by decade  

This part demonstrates practical work with:
- filtering and conditional selection  
- string operations  
- grouping and aggregation  
- real-world, imperfect datasets  

---

## Purpose of the Project

This is a learning-focused project, but it clearly shows:
- understanding of NumPy and Pandas fundamentals  
- ability to work with tabular data  
- confidence with indexing, filtering, and aggregations  

I use this project as part of my Data Analytics portfolio.

---

## Author
Niyazbek Zharylkassynov
