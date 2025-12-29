"""A small Python project with two parts:

Part A (NumPy) — generates a 6×6 random array, modifies some values, computes simple statistics and reshapes arrays.

Part B (Pandas) — loads a Netflix CSV and shows common exploratory steps: filtering, simple transformations, and summary statistics.

This repo is meant to be easy-to-read and useful as a quick demo for learning NumPy and Pandas.

What this code does (in plain words)

Part A — NumPy

Creates a 6×6 grid of random integers (1 to 200).

Replaces numbers divisible by 5 with -1.

Extracts a submatrix (two options: 0-based or 1-based indexing).

Computes:

mean of each row,

median of each column,

global standard deviation,

the top 10 largest values (flattened).

Shows how to reshape and transpose arrays and how to build a diagonal matrix.

Optionally saves several results to files (.npy and .csv) when save_files=True.

Part B — Pandas

Reads netflix_filtered.csv (the script expects the CSV file next to the script).

Keeps a reduced set of columns if they exist (title, type, release_year, duration, country).

Exports this reduced table to netflix_filtered.csv and netflix_filtered.xlsx.

Prints:

first and last rows,

dataset shape and column types,

basic statistics for release_year and numeric duration,

missing values per column,

some slices (rows 100–110, first 5×3, rows 50–55 if available),

a selection of movies (Movies from the United States after 2015),

entries for a few countries (India, Japan, United States),

counts by type, top countries, top directors and genres,

average duration by type,

counts per decade and type (if release_year exists)."""
