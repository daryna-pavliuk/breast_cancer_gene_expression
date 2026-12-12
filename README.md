# breast_cancer_gene_expression
**Exam date 18.12.2026**

This is the final project for the cs501 course. \
The goal of the project to explore gene expression in different patients diagnosed with breast cancer. \

The dataset is freely availible on Kaggle: \
https://www.kaggle.com/datasets/raghadalharbi/breast-cancer-gene-expression-profiles-metabric

---

## Questions about the dataset:

### Q1 · What are the min, max, mean and median of your numeric columns? → describe()
I was exploring the age when patients got their breast cancer diagnosis. \
===== AGE ===== \
count    1904.000000  \
mean       61.087054 -> average age of getting the diagnosis \
std        12.978711 \
min        21.930000 -> age of the youngest patient \
25%        51.375000 \
50%        61.770000 -> median age \
75%        70.592500 \
max        96.290000 -> age of the oldest patient \ 

### Q2 · Which are the top 3 and bottom 3 rows by a numeric column? → sort_values()
Three youngest patients: \
0    21.93 \
1    26.36 \
2    26.72 \
Three oldest patients: \
0    96.29 \
1    92.14 \
2    90.43 \

### Q3 · How many rows per category, and the mean of a numeric column per category? → groupby()
Grouped data by cancer sybtypes (column "integrative_cluster"), and counted number of patients (col "patient_id") \
===== CANCER SUBTYPE ===== \
 integrative_cluster \
1       132 \
10      219 \
2        72 \
3       282 \
4ER+    244 \
4ER-     74 \
5       184 \
6        84 \
7       182 \
8       289 \
9       142 \
Name: patient_id, dtype: int64 \

### Q4 · How many rows meet a condition you choose? What % of all rows? → df[...]
396 patients had chemo, 20.8% from total

### Q5 · Are two numeric columns related? → corr() + scatter plot
Explored  correlation between cancer cell agresiveness and Nottingham prognostic index, Pearson correlation coefficient = 0.7205310224015096