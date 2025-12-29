#PART A NUMPY

import numpy as np

def main(seed=42, one_based=False, save_files=False):
    np.random.seed(seed)
    arr = np.random.randint(1, 201, size=(6, 6))
    print("Original 6x6 array:\n", arr, "\n")

    arr_mod = arr.copy()
    arr_mod[arr_mod % 5 == 0] = -1
    print("Modified array:\n", arr_mod, "\n")

    if one_based:
        sub = arr_mod[1:5, 0:4]
        print("Submatrix (1-based):\n", sub, "\n")
    else:
        sub = arr_mod[2:6, 1:5]
        print("Submatrix (0-based):\n", sub, "\n")

    row_means = arr_mod.mean(axis=1)
    col_medians = np.median(arr_mod, axis=0)
    global_std = arr_mod.std()
    print("Row means:\n", row_means)
    print("Column medians:\n", col_medians)
    print("Global std:\n", global_std, "\n")

    flat = arr_mod.flatten()
    top10 = np.sort(flat)[-10:][::-1]
    print("Top 10 largest:\n", top10, "\n")

    a1 = np.arange(1, 21)
    reshaped = a1.reshape(4, 5)
    transposed = reshaped.T
    print("Reshaped 4x5:\n", reshaped)
    print("Transposed 5x4:\n", transposed, "\n")

    diag_vals = [10, 20, 30, 40, 50]
    diag_matrix = np.diag(diag_vals)
    print("Diagonal matrix:\n", diag_matrix, "\n")

    if save_files:
        np.save("original_array.npy", arr)
        np.save("modified_array.npy", arr_mod)
        np.save("submatrix.npy", sub)
        np.save("diag_matrix.npy", diag_matrix)
        np.savetxt("modified_array.csv", arr_mod, delimiter=",", fmt="%d")

    return {
        "original": arr,
        "modified": arr_mod,
        "submatrix": sub,
        "row_means": row_means,
        "col_medians": col_medians,
        "global_std": global_std,
        "top10": top10,
        "reshaped": reshaped,
        "transposed": transposed,
        "diag_matrix": diag_matrix
    }

if __name__ == "__main__":
    results = main(seed=42, one_based=False, save_files=False)



#PART B PANDAS

import pandas as pd
import numpy as np
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "netflix_filtered.csv"

netflix_df = pd.read_csv(file_path)

cols = ["title","type","release_year","duration","country"]
available_cols = [c for c in cols if c in netflix_df.columns]
netflix_filtered = netflix_df[available_cols].copy()
netflix_filtered.to_csv("netflix_filtered.csv", index=False)
netflix_filtered.to_excel("netflix_filtered.xlsx", index=False)

first_7 = netflix_df.head(7)
last_3 = netflix_df.tail(3)
shape = netflix_df.shape
info_df = pd.DataFrame({"column": netflix_df.columns, "dtype": [netflix_df[c].dtype for c in netflix_df.columns]})
if "duration" in netflix_df.columns:
    duration_num = netflix_df["duration"].astype(str).str.extract(r"(\d+)").astype(float)
    duration_num.columns = ["duration_num"]
else:
    duration_num = pd.DataFrame({"duration_num": []})
if "release_year" in netflix_df.columns:
    release_stats = netflix_df["release_year"].describe()
else:
    release_stats = pd.Series(dtype=float)
duration_stats = duration_num["duration_num"].describe()
missing_per_col = netflix_df.isna().sum()

first_10_titles = netflix_df["title"].head(10) if "title" in netflix_df.columns else pd.Series(dtype=str)
rows_100_110 = netflix_df.iloc[100:111][[c for c in ["title","type","country"] if c in netflix_df.columns]]
iloc_first5_first3 = netflix_df.iloc[:5, :3]
loc_50_55 = netflix_df.loc[50:55, ["title","release_year"]] if set(["title","release_year"]).issubset(netflix_df.columns) else pd.DataFrame()

movies_us_after2015 = netflix_df[
    (netflix_df.get("type") == "Movie") &
    (netflix_df.get("release_year") > 2015) &
    (netflix_df.get("country").fillna("").str.contains("United States", na=False))
][["title","type","release_year","duration","country"]]

countries_list = ["India","Japan","United States"]
mask_countries = netflix_df["country"].fillna("").apply(lambda x: any(c in x for c in countries_list))
shows_from_selected = netflix_df[mask_countries]

count_by_type = netflix_df["type"].value_counts() if "type" in netflix_df.columns else pd.Series(dtype=int)
if "country" in netflix_df.columns:
    exploded_countries = netflix_df["country"].dropna().str.split(r",\s*").explode()
    top5_countries = exploded_countries.value_counts().head(5)
else:
    top5_countries = pd.Series(dtype=int)
oldest_year = int(netflix_df["release_year"].min()) if "release_year" in netflix_df.columns else None
newest_year = int(netflix_df["release_year"].max()) if "release_year" in netflix_df.columns else None
titles_with_love = netflix_df[netflix_df["title"].fillna("").str.contains(r"\bLove\b", case=False, na=False)]["title"] if "title" in netflix_df.columns else pd.Series(dtype=str)
random_5_tv = netflix_df[netflix_df.get("type") == "TV Show"].sample(n=5, random_state=42)[["title","country","release_year"]] if "type" in netflix_df.columns else pd.DataFrame()

own1_top_directors = netflix_df["director"].dropna().str.split(r",\s*").explode().value_counts().head(10) if "director" in netflix_df.columns else pd.Series(dtype=int)
own2_top_genres = netflix_df["listed_in"].dropna().str.split(r",\s*").explode().value_counts().head(10) if "listed_in" in netflix_df.columns else pd.Series(dtype=int)
if "duration" in netflix_df.columns:
    netflix_df["duration_num"] = netflix_df["duration"].astype(str).str.extract(r"(\d+)").astype(float)
else:
    netflix_df["duration_num"] = np.nan
own3_avg_duration_by_type = netflix_df.groupby("type")["duration_num"].mean().sort_values(ascending=False) if "type" in netflix_df.columns else pd.Series(dtype=float)
own4_titles_per_year = netflix_df["release_year"].value_counts().sort_index() if "release_year" in netflix_df.columns else pd.Series(dtype=int)
if set(["type","release_year"]).issubset(netflix_df.columns):
    netflix_df["decade"] = (netflix_df["release_year"] // 10) * 10
    own5_counts_by_decade_and_type = netflix_df.groupby(["decade","type"]).size().unstack(fill_value=0)
else:
    own5_counts_by_decade_and_type = pd.DataFrame()

print("first_7")
print(first_7)
print("\nlast_3")
print(last_3)
print("\nshape")
print(shape)
print("\ninfo_df")
print(info_df)
print("\nrelease_year stats")
print(release_stats)
print("\nduration stats")
print(duration_stats)
print("\nmissing_per_col")
print(missing_per_col)
print("\nfirst_10_titles")
print(first_10_titles)
print("\nrows_100_110")
print(rows_100_110)
print("\niloc_first5_first3")
print(iloc_first5_first3)
print("\nloc_50_55")
print(loc_50_55)
print("\nmovies_us_after2015 (head 20)")
print(movies_us_after2015.head(20))
print("\nshows_from_selected (head 20)")
print(shows_from_selected[["title","country","type"]].head(20))
print("\ncount_by_type")
print(count_by_type)
print("\ntop5_countries")
print(top5_countries)
print("\noldest_year", oldest_year, "newest_year", newest_year)
print("\ntitles_with_love (head 50)")
print(titles_with_love.head(50))
print("\nrandom_5_tv")
print(random_5_tv)
print("\nown1_top_directors")
print(own1_top_directors)
print("\nown2_top_genres")
print(own2_top_genres)
print("\nown3_avg_duration_by_type")
print(own3_avg_duration_by_type)
print("\nown4_titles_per_year (tail 10)")
print(own4_titles_per_year.tail(10))
print("\nown5_counts_by_decade_and_type")
print(own5_counts_by_decade_and_type)
