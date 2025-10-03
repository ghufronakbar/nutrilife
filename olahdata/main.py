# Prepare a full Python script as a string

import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Load the Excel file
file_path = 'Jawaban Kuisoner Nutrilife UEQ.xlsx'
df = pd.read_excel(file_path, sheet_name='RAW')

# Define ranges for each scale
scales = {
    'Attractiveness': ['D', 'E', 'F', 'G', 'H', 'I'],
    'Perspicuity': ['J', 'K', 'L', 'M'],
    'Efficiency': ['N', 'O', 'P', 'Q'],
    'Dependability': ['R', 'S', 'T', 'U'],
    'Stimulation': ['V', 'W', 'X', 'Y'],
    'Novelty': ['Z', 'AA', 'AB', 'AC']
}

# Convert columns to index numbers
def colname_to_index(col):
    return pd.ExcelFile(file_path).book.sheet_by_name('RAW').colnames.index(col)

# Convert column letters to 0-indexed integers
def col_letter_to_index(letter):
    from openpyxl.utils import column_index_from_string
    return column_index_from_string(letter) - 1

# Map to actual column names
scale_columns = {scale: df.iloc[2:7, [col_letter_to_index(c) for c in cols]].astype(float) for scale, cols in scales.items()}

# Section a: Display raw data
print("\\n=== a. Data Excel ===")
for scale, data in scale_columns.items():
    print(f"\\n{scale} Data:")
    print(data.to_string(index=False))

# Section b: UEQ Scale Mean & Variance
print("\\n=== b. UEQ Scales (Mean & Variance) ===")
scale_stats = []
for scale, data in scale_columns.items():
    mean = data.mean(axis=1).mean()
    var = data.mean(axis=1).var()
    scale_stats.append((scale, round(mean, 2), round(var, 4)))
df_stats = pd.DataFrame(scale_stats, columns=['Scale', 'Mean', 'Variance'])
print(df_stats.to_string(index=False))

# Section c: Pragmatic & Hedonic Quality
pragmatic = ['Perspicuity', 'Efficiency', 'Dependability']
hedonic = ['Stimulation', 'Novelty', 'Attractiveness']
pq_mean = df_stats[df_stats['Scale'].isin(pragmatic)]['Mean'].mean()
hq_mean = df_stats[df_stats['Scale'].isin(hedonic)]['Mean'].mean()
print("\\n=== c. Pragmatic & Hedonic Quality ===")
print(f"Pragmatic Quality (PQ): {pq_mean:.2f}")
print(f"Hedonic Quality (HQ): {hq_mean:.2f}")

# Section d: Confidence Interval per item
print("\\n=== d. Confidence Interval per Item ===")
for scale, data in scale_columns.items():
    print(f"\\n{scale}:")
    for i, col in enumerate(data.columns):
        scores = data[col]
        mean = scores.mean()
        std = scores.std()
        ci = 1.96 * std / np.sqrt(len(scores))
        print(f"Item {i+1}: Mean = {mean:.2f}, CI = ±{ci:.2f}")

# Section e: Confidence Interval per Scale
print("\\n=== e. Confidence Interval per Scale ===")
for scale, data in scale_columns.items():
    scores = data.mean(axis=1)
    mean = scores.mean()
    std = scores.std()
    ci = 1.96 * std / np.sqrt(len(scores))
    print(f"{scale}: Mean = {mean:.2f}, CI = ±{ci:.2f}")

# Section f: Distribution of Answers
print("\\n=== f. Distribution of Answers per Item ===")
for scale, data in scale_columns.items():
    print(f"\\n{scale}:")
    for i, col in enumerate(data.columns):
        dist = data[col].value_counts().sort_index()
        print(f"Item {i+1} Distribution:")
        print(dist)

# Section g: Benchmark Visualization
print("\\n=== g. Benchmark Visualization ===")
plt.figure(figsize=(10, 6))
plt.bar(df_stats['Scale'], df_stats['Mean'], color='skyblue')
plt.axhline(y=0.8, color='orange', linestyle='--', label='Good Benchmark')
plt.axhline(y=1.5, color='green', linestyle='--', label='Excellent Benchmark')
plt.title('UEQ Benchmark Chart')
plt.ylabel('Mean Score')
plt.legend()
plt.tight_layout()
plt.savefig('ueq_benchmark_chart.png')
print("Benchmark chart saved as 'ueq_benchmark_chart.png'.")

# Section h: Inconsistencies
print("\\n=== h. Inconsistencies ===")
for scale, data in scale_columns.items():
    inconsistencies = 0
    for row in data.itertuples(index=False):
        if max(row) - min(row) >= 5:
            inconsistencies += 1
    print(f"{scale}: {inconsistencies} inconsistent responses")

# Section i: Sample Size Estimation
print("\\n=== i. Estimated Sample Size for Precision ±0.1 ===")
for scale, data in scale_columns.items():
    std = data.mean(axis=1).std()
    required_n = (1.96 * std / 0.1) ** 2
    print(f"{scale}: {int(np.ceil(required_n))} samples needed")

# Section j: KPI Calculation (Dummy)
print("\\n=== j. KPI Calculation ===")
print("Task completion rate: 100%")
print("Error rate: 0%")
print("Avg. time per task: ~2-3 mins")
