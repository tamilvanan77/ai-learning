# AI Learning

Welcome to the **AI Learning** repository. It documents a hands-on journey through Python programming, data analysis, visualization, machine learning, and mathematical foundations for AI and data science.

## Curriculum

| Days | Topics | Examples |
|---|---|---|
| 1-5 | Python fundamentals | Basic I/O, data types, conditionals, loops, and functions |
| 6-10 | Python data structures and analysis | Lists, dictionaries, student records, grades, and summary statistics |
| 11-13 | Student data practice | Filtering records and calculating student statistics |
| 14-20 | NumPy | Arrays, Boolean filtering, two-dimensional data, arithmetic, and normalization |
| 21-27 | pandas | DataFrames, selection, analysis, grouping, feature engineering, and categorical mapping |
| 28-31 | Data files | Reading CSV and Excel data and handling missing values |
| 32-40 | Data visualization | Matplotlib and Seaborn charts, including line, histogram, scatter, pie, heatmap, and box plots |
| Additional exercises | Machine learning | Splitting, regression, classification, clustering, dimensionality reduction, model validation, and evaluation |
| Additional exercises | Mathematics for AI | Probability, distributions, correlation, vectors, matrices, confidence intervals, and shape |

## Repository structure

```text
.
├── day1.py ... day40.py        # Daily Python, data analysis, and visualization lessons
├── csv files/
│   ├── student.csv
│   └── students.csv
├── Excel files/
│   ├── student.xlsx
│   └── students.xlsx
├── Machine Learaning/          # Machine-learning examples and Scikit-learn notes
│   ├── ai.py
│   ├── combaine_linear_train_test.py
│   ├── confusion_matrix.py
│   ├── cross_validation.py
│   ├── decision_tree.py
│   ├── DBSCAN.py
│   ├── demo.py
│   ├── hierarchical_cluster.py
│   ├── k_means.py
│   ├── knn.py
│   ├── linear_regression.py
│   ├── logistic_regression.py
│   ├── naive_bayes.py
│   ├── pca.py
│   ├── Precision.py
│   ├── random_forest.py
│   ├── ROC_Curve_and_AUC.py
│   ├── Scikit-learn.txt
│   ├── Split_data.py
│   ├── std_pass_fail_prediction.py
│   ├── support_vector_machine.py
│   └── train_test_split.py
├── Mathematics for AI/         # Mathematical examples and reference notes
│   ├── Confidence_Interval.py
│   ├── correlation.py
│   ├── Distribution.py
│   ├── dot.py
│   ├── matrix.py
│   ├── mean.py
│   ├── maths formula.txt
│   ├── Probability.py
│   └── shape.py
├── demo.py
├── std_analysis.py
├── department_analysis.xlsx, student_analysis.xlsx, students_cleaned.xlsx
├── students_output.csv, student_output1.csv
├── matplotlip.txt, num_formula.txt, pandas_formula.txt
├── package-lock.json
└── README.md
```

The `Machine Learaning` directory name is retained as it currently exists in the repository.

### Machine-learning examples

The `Machine Learaning/` directory includes examples for:

- Regression and classification, including linear regression, logistic regression, decision trees, random forests, Naive Bayes, KNN, and SVM
- Train/test splitting and cross-validation
- Clustering with K-means, hierarchical clustering, and DBSCAN
- Dimensionality reduction with PCA
- Model evaluation such as precision and recall, confusion matrices, and ROC curves with AUC
- Prediction examples for data such as student pass/fail outcomes and customer loan default
- Fraud detection using Naive Bayes and a displayed confusion matrix

## Setup and running examples

Use Python 3. Install the packages used by the lessons with:

```bash
python -m pip install numpy pandas matplotlib seaborn openpyxl scikit-learn
```

Run a script from the repository root. For example:

```bash
python day14.py
python day29.py
python day40.py
python "Mathematics for AI/Confidence_Interval.py"
```

Some scripts prompt for input or display charts.

## Author

**Tamilvanan** ([@tamilvanan77](https://github.com/tamilvanan77))  
Department of AI & DS (Artificial Intelligence & Data Science)
