import pandas as pd

df = pd.read_csv("data/METABRIC_RNA_Mutation.csv")
def brca1_expression_by_er_status(df):
    # Keep the columns needed for this question
    data = df[["er_status", "brca1"]].copy()

    # Keep ER-positive and ER-negative patients
    data = data[data["er_status"].isin(["Positive", "Negative"])]

    # Remove missing expression values
    data = data.dropna()

    # Compare BRCA1 expression between groups
    result = data.groupby("er_status")["brca1"].agg(
        ["count", "mean", "median"]
    )

    return result
print(brca1_expression_by_er_status(df))