import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# exploring the data before the main analysis
df = pd.read_csv("data/METABRIC_RNA_Mutation.csv")
def explore_dataset(df):
    print("\n===== HEAD =====\n", df.head())
    print("\n===== SHAPE =====\n", df.shape)
    print("\n===== COLUMNS =====\n", df.columns)
    print("\n===== DESCRIPTION =====\n", df.describe())
    
    # age when women got the diagnosis (Q1)
    print("\n===== AGE =====\n", df["age_at_diagnosis"].describe())
    
    # three oldest and youngest patients (Q2)
    print("\n===== YOUNGEST PATIENTS =====\n",
        df.sort_values("age_at_diagnosis").iloc[:, 0:5].head(3))
    
    print("\n===== OLDEST PATIENTS =====\n",
        df.sort_values("age_at_diagnosis").iloc[:, 0:5].tail(3))
    
    # how many patients had each cancer subtype based on gene expression, 
    # mean age for getting a diagnosis for each subtype(Q3)
    print("\n===== CANCER SUBTYPE =====\n", 
        df.groupby("integrative_cluster").agg(
        patient_count=("patient_id", "size"),
        mean_age=("age_at_diagnosis", "mean")
    ))
    
    
    # how many patients had chemotherapy (Q4)
    chemo_number = df[df["chemotherapy"] == 1].shape[0]        #rows with chemo = 1
    total_number = df.shape[0]                                 # rows total
    chemo_percent = round(chemo_number/total_number*100, 2)
    print(f"\n===== CHEMOTHERAPY =====")
    print(f"{chemo_number} patients in dataset had chemo, {chemo_percent}% from total number of patients.\n")
    
    # is there correlation between cancer cell agresiveness and nottingham_prognostic_index (Q5)
    print("\n===== Pearson correlation between Tumor size vs. Positive lymph nodes?: =====\n", 
        df["tumor_size"].corr(df["lymph_nodes_examined_positive"]))
    
    fig, ax = plt.subplots()
    ax.scatter(df["tumor_size"], df["lymph_nodes_examined_positive"])
    ax.set_xlabel("Tumor size, mm")
    ax.set_ylabel("Number of positive lymph nodes")
    ax.set_title("Correlation between Tumor size vs. Positive lymph nodes")
    fig.savefig("output/correlation_tumor_size_vs_positive_lymph_nodes.png", dpi=150, bbox_inches="tight")
    plt.show()