# SMS Spam Detection Using Machine Learning and DVC

An end-to-end Machine Learning project that classifies SMS messages as **Spam** or **Ham (Legitimate)** using Python, Scikit-learn, Git, and DVC (Data Version Control).

## Project Objectives

- Build an end-to-end Machine Learning pipeline.
- Learn data version control using DVC.
- Track datasets and model artifacts.
- Automate ML workflows using DVC pipelines.
- Reproduce experiments using `dvc repro`.
- Track model evaluation metrics.
- Integrate Git and GitHub with DVC.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Classification |
| Logistic Regression | Classification |
| DVC | Data and pipeline version control |
| Git | Source code version control |
| GitHub | Code hosting |
| Joblib | Model serialization |
| YAML | Pipeline configuration |

## Dataset

This project uses the SMS Spam Collection dataset from the UCI Machine Learning Repository.

Dataset: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

Download: https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip

### Dataset Information

| Description | Count |
|---|---:|
| Original messages in working dataset | 5,572 |
| Duplicate messages removed | 403 |
| Final messages | 5,169 |
| Ham messages | 4,516 |
| Spam messages | 653 |

Note: These counts are based on the dataset file used in this project.

## Project Architecture

```text
SMS Spam Collection Dataset
          |
          v
    Data Ingestion
          |
          v
    Raw Data (CSV)
          |
          v
  Data Preprocessing
          |
          v
   Cleaned Data
          |
          v
  Feature Engineering
          |
          v
       TF-IDF
          |
          v
    Train / Test Split
          |
          v
    Model Building
          |
          +-------------------+
          |                   |
          v                   v
    Naive Bayes        Logistic Regression
          |                   |
          +-------------------+
                  |
                  v
           Model Evaluation
                  |
                  v
           Evaluation Metrics
```

## Project Structure

```text
SMS-Spam-Detection-Using-DVC/
│
├── data/
│   ├── download/
│   │   └── extracted/
│   │       └── SMSSpamCollection
│   ├── raw/
│   ├── processed/
│   └── features/
│
├── models/
├── reports/
│   └── evaluation.json
│
├── src/
│   ├── data_ingestion.py
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_building.py
│   └── model_evaluation.py
│
├── .dvc/
├── dvc.yaml
├── dvc.lock
├── .gitignore
├── README.md
└── DVC_GUIDE.md
```

## Machine Learning Workflow

### 1. Data Ingestion
- Load the original SMS dataset.
- Read SMS messages and labels.
- Save the raw dataset as CSV.

### 2. Data Preprocessing
- Convert labels to lowercase.
- Remove duplicate messages.
- Clean message text.
- Normalize URLs and email addresses.
- Remove empty messages.

### 3. Feature Engineering
- Perform stratified train-test splitting.
- Use an 80/20 split.
- Apply TF-IDF vectorization.
- Use a maximum of 5,000 features.
- Use unigrams and bigrams.

The TF-IDF vectorizer is fitted on training data only to avoid data leakage.

### 4. Model Building
Two Machine Learning algorithms are trained:
- Multinomial Naive Bayes
- Logistic Regression

### 5. Model Evaluation
Models are evaluated using:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion Matrix

## Model Performance

Results from the current project run:

| Metric | Naive Bayes | Logistic Regression |
|---|---:|---:|
| Accuracy | 96.81% | 96.71% |
| Precision | 100.00% | 100.00% |
| Recall | 74.81% | 74.05% |
| F1-score | 85.59% | 85.09% |
| ROC-AUC | 98.45% | 98.77% |

### Confusion Matrices

Naive Bayes:

```text
[[903,  0],
 [ 33, 98]]
```

Logistic Regression:

```text
[[903,  0],
 [ 34, 97]]
```

Naive Bayes achieved slightly higher accuracy, recall, and F1-score in this experiment. Logistic Regression achieved a slightly higher ROC-AUC.

Neither model is universally better. Both models missed some spam messages, so accuracy alone should not be used to evaluate performance.

## What is DVC?

DVC stands for **Data Version Control**.

DVC is an open-source tool used to manage:
- Machine Learning datasets
- Model files
- Pipeline stages
- Experiment results
- Evaluation metrics

Git manages source code, while DVC manages large datasets and Machine Learning artifacts.

### Why use DVC?

DVC helps us:
- Track dataset changes.
- Track model artifacts.
- Reproduce Machine Learning pipelines.
- Share datasets through remote storage.
- Compare experiment results.
- Maintain reproducibility.

## Important DVC Commands

| Command | Description |
|---|---|
| `dvc init` | Initialize DVC |
| `dvc add data.csv` | Track a file using DVC |
| `dvc status` | Check DVC status |
| `dvc remote list` | Display configured remotes |
| `dvc push` | Upload DVC files to remote storage |
| `dvc pull` | Download DVC files from remote storage |
| `dvc fetch` | Download files into the DVC cache |
| `dvc repro` | Reproduce the ML pipeline |
| `dvc dag` | Display pipeline architecture |
| `dvc metrics show` | Display evaluation metrics |
| `dvc metrics diff` | Compare metrics |
| `dvc exp run` | Run an experiment |
| `dvc exp show` | Display experiment results |

For detailed explanations and practical examples, see [DVC_GUIDE.md](DVC_GUIDE.md).

## Installation and Setup

### 1. Clone the repository

```powershell
git clone https://github.com/MohamedNajahi/SMS-Spam-Detection-Using-DVC.git
cd SMS-Spam-Detection-Using-DVC
```

### 2. Create a virtual environment

```powershell
py -m venv .venv
```

### 3. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install pandas numpy scikit-learn dvc joblib pyyaml matplotlib
```

If a requirements.txt file is provided:

```powershell
python -m pip install -r requirements.txt
```

### 5. Download the dataset

Download and extract the UCI SMS Spam Collection dataset.

Place the extracted file here:

```text
data/download/extracted/SMSSpamCollection
```

### 6. Download DVC-tracked files

After configuring access to the project's shared DVC remote:

```powershell
dvc pull
```

**Important:** The current project uses a local DVC remote at `C:\dvc-storage\sms-spam`. This location is only accessible on the author's computer. Other developers need a shared DVC remote to retrieve tracked artifacts.

### 7. Run the pipeline

```powershell
dvc repro
```

### 8. Check pipeline status

```powershell
dvc status
```

### 9. Display pipeline architecture

```powershell
dvc dag
```

### 10. Display evaluation metrics

```powershell
dvc metrics show
```

## Git and DVC Workflow

Git tracks:
- Python source files
- README documentation
- `dvc.yaml`
- `dvc.lock`
- `.dvc` pointer files

DVC tracks:
- Datasets
- Processed data
- Feature files
- Trained models
- Large ML artifacts

Example workflow:

```powershell
git status
dvc status
dvc repro
dvc metrics show

git add src/ dvc.yaml dvc.lock reports/
git commit -m "Update ML pipeline"
git push
dvc push
```

Remember:
- `git push` uploads Git commits to GitHub.
- `dvc push` uploads DVC-tracked content to the configured DVC remote.

## Learning Resources

- DVC Documentation: https://dvc.org/doc
- DVC Data Management: https://dvc.org/doc/user-guide/data-management
- DVC Pipelines: https://dvc.org/doc/user-guide/pipelines
- DVC Experiments: https://dvc.org/doc/user-guide/experiment-management

## Author

**Mohamed Najahi**

GitHub: https://github.com/MohamedNajahi

Project Repository:

https://github.com/MohamedNajahi/SMS-Spam-Detection-Using-DVC

---

If you find this project useful for learning Machine Learning and MLOps, feel free to explore the repository.