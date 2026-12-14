
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
from correlation import find_gene_correlations


def plot_correlations_histogram(df, target):
    # calculate correlations with all genes
    correlations = find_gene_correlations(
        df, target, top_n=len(df.columns))

    # create histogram
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(correlations, bins=50, edgecolor="black")

    ax.set_xlabel("Spearman correlation coefficient (ρ)")
    ax.set_ylabel("Number of genes")
    ax.set_title(f"Gene-expression correlations with {target}")

    # cave to output/
    Path("output").mkdir(exist_ok=True)

    plt.tight_layout()
    fig.savefig(f"output/{target}_correlations_histogram.png", dpi=300)
    plt.show()


def plot_brca1_by_er_status(df):
    # select the relevant columns and remove missing values
    data = df[["er_status", "pik3ca_mut"]].dropna()

    # separate patients by ER status
    positive = data[data["er_status"] == "Positive"]["pik3ca_mut"]
    negative = data[data["er_status"] == "Negative"]["pik3ca_mut"]

    # calculate summary statistics
    summary = data.groupby("er_status")["pik3ca_mut"].agg(
        ["count", "mean", "median"])

    # create box plot
    fig, ax = plt.subplots(figsize=(8, 5))

    ax.boxplot([positive, negative])

    ax.set_xticks([1, 2])
    ax.set_xticklabels(["ER-positive", "ER-negative"])

    ax.set_xlabel("Estrogen receptor status")
    ax.set_ylabel("BRCA1 gene expression")
    ax.set_title("BRCA1 expression by estrogen receptor status")

    # save the plot
    Path("output").mkdir(exist_ok=True)

    plt.tight_layout()
    fig.savefig("output/brca1_er_status.png", dpi=300)
    plt.show()

    return summary