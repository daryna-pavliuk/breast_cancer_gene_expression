import pandas as pd

df = pd.read_csv("data/METABRIC_RNA_Mutation.csv")

# function that calculates Pearson r between specified column and every gene expression level
def find_gene_correlations(df, target, top_n=10):
    results = {}

    # select gene-expression columns
    gene_columns = [
        col for col in df.columns[31:]
        if not col.endswith("_mut")
        and pd.api.types.is_numeric_dtype(df[col])
        and col != target]

    for gene in gene_columns:
        r = df[target].corr(df[gene], method="spearman")
        results[gene] = r

    correlations = pd.Series(results).dropna()

    # sort by absolute correlation (from strongest)
    top_genes = correlations.reindex(
        correlations.abs().sort_values(ascending=False).index)

    print(f"\n==== Top 10 genes correlated with {target} =====\n{top_genes.head(10)}")
    return top_genes