import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# exploring the data before the main analysis
df = pd.read_csv("data/METABRIC_RNA_Mutation.csv")

print("\n===== HEAD =====\n", df.head())
print("\n===== SHAPE =====\n", df.shape)
print("\n===== COLUMNS =====\n", df.columns)
print("\n===== DESCRIPTION =====\n", df.describe())

# age when women got the diagnosis (Q1)
print("\n===== AGE =====\n", df["age_at_diagnosis"].describe())

# three oldest and youngest patients (Q2)
print("\n===== YOUNGEST PATIENTS =====\n", df["age_at_diagnosis"].sort_values(ignore_index=True).head(3))
print("\n===== OLDEST PATIENTS =====\n", df["age_at_diagnosis"].sort_values(ascending=False, ignore_index=True).head(3))

# how many patients had each cancer subtype based on gene expression (Q3)
print("\n===== CANCER SUBTYPE =====\n", df.groupby("integrative_cluster")["patient_id"].count())

# how many patients had chemotherapy (Q4)
chemo_number = df[df["chemotherapy"] == 1].shape[0]
total_number = df.shape[0]
chemo_percent = round(chemo_number/total_number*100, 2)
print(f"\n===== CHEMOTHERAPY =====")
print(f"{chemo_number} patients had chemo, {chemo_percent}% from total")

# is there correlation between cancer cell agresiveness and nottingham_prognostic_index (Q5)
print(df["nottingham_prognostic_index"].corr(df["neoplasm_histologic_grade"]))

fig, ax = plt.subplots()
ax.scatter(df["nottingham_prognostic_index"], df["neoplasm_histologic_grade"])
ax.set_xlabel("Nottingham prognostic index")
ax.set_ylabel("neoplasm histologic grade")
ax.set_title("Correlation between cancer agressiveness and prognosis")
fig.savefig("output/correlation_prognosis_vs_cancer_agressivness.png", dpi=150, bbox_inches="tight")
plt.show()
#genes_start_from = df.columns.get_loc("brca1")
#genes_end_at = df.columns.get_loc("siah1_mut")
#df_genes = df.iloc[:, genes_start_from:genes_end_at]
#print(df_genes.describe())
