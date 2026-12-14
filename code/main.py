import pandas as pd
from plots import plot_brca1_by_er_status, plot_correlations_histogram

df = pd.read_csv("data/METABRIC_RNA_Mutation.csv")

brca1_summary = plot_brca1_by_er_status(df)

plot_correlations_histogram(df, "neoplasm_histologic_grade")

print("\n===== BRCA1 expression by ER status =====\n")
print(brca1_summary)