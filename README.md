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
| Additional exercises | Machine learning | Train/test splits, linear, logistic, and decision-tree classification, and prediction examples |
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
│   ├── demo.py
│   ├── decision_tree.py
│   ├── linear_regression.py
│   ├── logistic_regression.py
│   ├── Scikit-learn.txt
│   ├── Split_data.py
│   ├── std_pass_fail_prediction.py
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
python "Machine Learaning/decision_tree.py"
```

Some scripts prompt for input or display charts.

## Author

**Tamilvanan** ([@tamilvanan77](https://github.com/tamilvanan77))  
Department of AI & DS (Artificial Intelligence & Data Science)
