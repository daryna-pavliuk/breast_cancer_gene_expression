# breast_cancer_gene_expression
**Exam date 18.12.2026**

This is the final project for the cs501 course, made by Daryna Pavliuk. \
The goal of the project to explore gene expression in different patients diagnosed with breast cancer.

The dataset is freely availible on Kaggle: \
https://www.kaggle.com/datasets/raghadalharbi/breast-cancer-gene-expression-profiles-metabric

To run the project on MacOS or Linux:
```
git clone https://github.com/daryna-pavliuk/breast_cancer_gene_expression.git
cd breast_cancer_gene_expression
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 code/main.py
```
On Windows:
```
git clone https://github.com/daryna-pavliuk/breast_cancer_gene_expression.git
cd breast_cancer_gene_expression
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python code/main.py
```
---

## Questions about the dataset:
### Q1 · What are the min, max, mean and median of your numeric columns? → describe()
I was exploring the age when patients got their breast cancer diagnosis. 
```
===== AGE =====
count    1904.000000  
mean       61.087054 -> average age of getting the diagnosis
std        12.978711 
min        21.930000 -> age of the youngest patient
25%        51.375000 
50%        61.770000 -> median age
75%        70.592500 
max        96.290000 -> age of the oldest patient
```
The average age at breast cancer diagnosis was 61.09 years, while the median was 61.77 years. \
The youngest patient was 21.93 years old and the oldest was 96.29 years old. \
The mean and median are quite close, suggesting that the age distribution is not strongly skewed.

---
### Q2 · Which are the top 3 and bottom 3 rows by a numeric column? → sort_values()
```
===== YOUNGEST PATIENTS ===== 
      patient_id  age_at_diagnosis type_of_breast_surgery    cancer_type                       cancer_type_detailed
719        3467             21.93             MASTECTOMY  Breast Cancer  Breast Mixed Ductal and Lobular Carcinoma 
440         636             26.36      BREAST CONSERVING  Breast Cancer           Breast Invasive Ductal Carcinoma 
953        4732             26.72      BREAST CONSERVING  Breast Cancer           Breast Invasive Ductal Carcinoma 
```
```
===== OLDEST PATIENTS =====
      patient_id  age_at_diagnosis type_of_breast_surgery    cancer_type                       cancer_type_detailed
208         339             90.43             MASTECTOMY  Breast Cancer   Breast Invasive Mixed Mucinous Carcinoma 
200         319             92.14             MASTECTOMY  Breast Cancer  Breast Mixed Ductal and Lobular Carcinoma 
395         581             96.29             MASTECTOMY  Breast Cancer           Breast Invasive Ductal Carcinoma 
```

The three youngest patients were diagnosed between 21.93 and 26.72 years of age, while the three oldest were diagnosed between 90.43 and 96.29 years. \
This demonstrates the wide age range represented in the dataset.

---
### Q3 · How many rows per category, and the mean of a numeric column per category? → groupby()
Grouped data by cancer sybtypes (column "integrative_cluster"), and counted number of patients (column "patient_id")
```
===== CANCER SUBTYPE ===== 
                      patient_count   mean_age
integrative_cluster                          
1                              132  59.532045
10                             219  53.503562
2                               72  65.055139
3                              282  62.220709
4ER+                           244  61.930656
4ER-                            74  56.717027
5                              184  56.758478
6                               84  63.663452
7                              182  65.380714
8                              289  63.981315
9                              142  63.483873
```
The number of patients varied considerably between molecular subtypes, from 72 patients in cluster 2 to 289 in cluster 8. \
Mean age at diagnosis also differed, with cluster 10 having the youngest mean age (53.50 years) and cluster 7 the oldest (65.38 years).

---
### Q4 · How many rows meet a condition you choose? What % of all rows? → df[...]
396 patients in dataset had chemotherapy, 20.8% from total number of patients (so approximately 1 in 5 patients).

---
### Q5 · Are two numeric columns related? → corr() + scatter plot
Explored correlation between tumor size and number of positive lymph nodes. \
Pearson correlation coefficient was 0.26466450167679695, indicating a weak positive linear correlation, suggesting that patients with larger tumors tend to have slightly more positive lymph nodes. \
However, the scatter plot shows considerable variability, indicating that tumor size alone is not a strong predictor of lymph node involvement.

---
## Own research
### 1. Which genes show the strongest positive or negative correlations between their expression levels and tumor size in breast cancer patients?

I examined correlations between gene expression and histological grade using Spearman method, because histological grade takes ordinal values from 1 to 3. AURKA showed the strongest positive association (Spearman ρ = 0.524), while APH1B showed the strongest negative association among the top-ranked genes (ρ = −0.464). \
AURKA is related to cell-cycle regulation and mitosis, which is biologically consistent with its association with higher-grade tumors.

### 2. Does BRCA1 gene expression differ between ER-positive and ER-negative breast tumors?
I compared BRCA1 gene expression between ER-positive and ER-negative breast tumors in the METABRIC dataset. Both groups showed similar median expression levels and substantial overlap in their distributions. \
These results suggest no major difference in BRCA1 expression between the two groups from the dataset, although statistical significance was not assessed.
