import pandas as pd
import numpy as np
from scipy import stats

# Load Excel data
file_path = "Jawaban Kuisoner Nutrilife UEQ.xlsx"
df = pd.read_excel(file_path)

# Define the columns for each scale
scale_columns = {
    "Attractiveness": ['D', 'E', 'F', 'G', 'H', 'I'],
    "Perspicuity": ['J', 'K', 'L', 'M'],
    "Efficiency": ['N', 'O', 'P', 'Q'],
    "Dependability": ['R', 'S', 'T', 'U'],
    "Stimulation": ['V', 'W', 'X', 'Y'],
    "Novelty": ['Z', 'AA', 'AB', 'AC']
}

# Convert Excel column letters to indices (0-based)
def col_letter_to_index(letter):
    col = 0
    for l in letter:
        col = col * 26 + (ord(l.upper()) - ord('A')) + 1
    return col - 1

# Map scale to actual column names in df
scale_data = {}
for scale, cols in scale_columns.items():
    indices = [col_letter_to_index(col) for col in cols]
    scale_data[scale] = df.iloc[2:7, indices].reset_index(drop=True)

# d. Confidence Interval per Item
print("=== d. Confidence Interval (p=0.05) per Item ===\n")
for scale, data in scale_data.items():
    print(f"{scale}:")
    for i in range(data.shape[1]):
        item_data = data.iloc[:, i]
        mean = item_data.mean()
        sem = stats.sem(item_data)
        ci = sem * stats.t.ppf((1 + 0.95) / 2., len(item_data) - 1)
        print(f"  Item {i+1}: Mean = {mean:.2f}, CI = ±{ci:.2f}")
    print()

# f. Distribution of Answers per Item
print("=== f. Distribution of Answers per Item ===\n")
for scale, data in scale_data.items():
    print(f"{scale}:")
    for i in range(data.shape[1]):
        print(f"  Item {i+1} Distribution:")
        dist = data.iloc[:, i].value_counts().sort_index()
        for val, count in dist.items():
            print(f"    {val:.1f}: {count} response(s)")
    print()
