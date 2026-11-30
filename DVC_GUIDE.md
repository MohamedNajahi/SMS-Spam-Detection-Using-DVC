# DVC Guide: Complete Beginner to Practical Learning

This guide explains Data Version Control (DVC), its important commands, and how to use DVC in a real Machine Learning project.

Commands are written for Windows PowerShell.

## 1. Introduction to DVC

DVC stands for **Data Version Control**.

DVC is an open-source tool designed for Machine Learning and Data Science projects.

It helps us manage:
- Datasets
- Machine Learning models
- Data pipelines
- Experiments
- Evaluation metrics

### Why do we need DVC?

Imagine you are developing a Machine Learning project.

You have:
- Dataset version 1
- Dataset version 2
- Model version 1
- Model version 2
- Different evaluation results

If you only use Git, managing large datasets and model files can become difficult.

DVC helps solve this problem.

### Simple Example

Without DVC:

```text
project/
├── dataset.csv
├── dataset_final.csv
├── dataset_final_new.csv
├── model.pkl
├── model_final.pkl
└── model_final_new.pkl
```

With DVC, Git can track small metadata files while DVC manages the contents:

```text
project/
├── data.csv.dvc
├── model.pkl.dvc
├── dvc.yaml
├── dvc.lock
└── src/
```

## 2. Git vs DVC

| Git | DVC |
|---|---|
| Source code version control | Data version control |
| Tracks Python files | Tracks datasets |
| Tracks small configuration files | Tracks model artifacts |
| Uses GitHub or another Git remote | Uses DVC remote storage |
| git push | dvc push |
| git pull | dvc pull |

**Remember:** Git manages code. DVC manages data and ML artifacts. They work together.

## 3. Install DVC

Activate your virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install DVC:

```powershell
python -m pip install dvc
```

Check the version:

```powershell
dvc --version
```

## 4. Initialize DVC

From your Git repository root:

```powershell
dvc init
```

This initializes DVC in your project.

Then commit the configuration:

```powershell
git add .dvc .gitignore
git commit -m "Initialize DVC"
```

Note: DVC has already been initialized in the SMS Spam Detection project. Do not initialize it again in the existing repository.

## 5. DVC Add Command

The dvc add command tracks a file or directory using DVC.

Example:

```powershell
dvc add instruction.md
```

### What happens internally?

1. DVC reads the file.
2. DVC calculates a content hash.
3. DVC stores the content in its local cache.
4. DVC creates a pointer file named instruction.md.dvc.
5. DVC updates .gitignore to prevent Git from tracking the original file.

### Result

```text
project/
├── instruction.md
├── instruction.md.dvc
└── .gitignore
```

### What should we commit?

```powershell
git add instruction.md.dvc .gitignore
git commit -m "Track instruction file using DVC"
```

The pointer file is stored in Git. The actual content is stored by DVC.

### Important

Normally, documentation files such as README.md should be tracked directly with Git.

Use DVC mainly for datasets, large files, model weights, and generated artifacts.

Here, instruction.md is a teaching example.

## 6. Track a Dataset Using DVC

Track a file:

```powershell
dvc add data.csv
```

Or track a folder:

```powershell
dvc add data/
```

Check changes:

```powershell
git status
```

Commit the generated DVC metadata and .gitignore changes. For example:

```powershell
git add data.csv.dvc .gitignore
git commit -m "Track dataset using DVC"
```

The pointer filename depends on the path passed to dvc add.

## 7. What is DVC Cache?

DVC cache is local storage used by DVC to keep the contents of tracked files.

When DVC tracks a file, it calculates a hash.

```text
dataset.csv
    |
    v
Calculate Hash
    |
    v
Store Content in DVC Cache
    |
    v
Create dataset.csv.dvc
```

The hash helps DVC identify whether file contents have changed.

You normally do not need to edit the cache manually.

## 8. What is a DVC Remote?

A DVC remote is storage used to share or back up DVC-tracked files.

Examples:
- Local storage
- Amazon S3
- Google Cloud Storage
- Azure Blob Storage
- SSH-accessible storage

### 8.1 Configure a Local Remote

This project uses:

```text
C:\dvc-storage\sms-spam
```

Create the directory:

```powershell
New-Item -ItemType Directory -Force -Path "C:\dvc-storage\sms-spam"
```

Configure the remote:

```powershell
dvc remote add --local -d localstorage "C:\dvc-storage\sms-spam"
```

Check configured remotes:

```powershell
dvc remote list
```

### What does --local mean?

The --local option stores configuration in:

```text
.dvc/config.local
```

This is machine-specific configuration. It is not shared through Git.

### Important Difference

Local remote:

```text
C:\dvc-storage\sms-spam
```

Only accessible on your computer.

Shared remote:

```text
Cloud or shared server storage
```

Can be accessed by authorized team members.

For collaboration, configure a shared remote.

Official documentation:

https://dvc.org/doc/user-guide/data-management/remote-storage

Do not commit passwords, access keys, or tokens to GitHub.

## 9. DVC Push

The dvc push command uploads locally cached DVC objects to the configured remote.

Example:

```powershell
dvc push
```

Workflow:

```text
Local DVC Cache
       |
       v
    dvc push
       |
       v
 DVC Remote Storage
```

In this project, the command successfully pushed 10 files to the local remote.

## 10. DVC Pull

The dvc pull command downloads DVC objects from the configured remote and makes tracked files available in your working directory.

Example:

```powershell
dvc pull
```

Workflow:

```text
DVC Remote Storage
       |
       v
    dvc pull
       |
       v
 Local Project Files
```

Other developers can use this command after cloning the Git repository and configuring access to the shared DVC remote.

## 11. DVC Fetch

The dvc fetch command downloads DVC objects into the local cache.

It does not check those files out into the working directory.

Example:

```powershell
dvc fetch
```

### Difference between Push, Pull and Fetch

| Command | Function |
|---|---|
| dvc push | Upload data to remote |
| dvc pull | Download data and check it out |
| dvc fetch | Download data into cache only |

## 12. What is dvc.yaml?

The dvc.yaml file defines the Machine Learning pipeline.

It tells DVC:
- What commands to execute.
- Which files each stage depends on.
- Which files each stage produces.

### Example

```yaml
stages:
  prepare:
    cmd: python src/data_preprocessing.py
    deps:
      - src/data_preprocessing.py
      - data/raw/sms.csv
    outs:
      - data/processed/sms_cleaned.csv
```

### Explanation

- stages: Contains the pipeline stages.
- prepare: The name of the stage.
- cmd: The command DVC runs.
- deps: The input files required by the stage.
- outs: The output files generated by the stage.

### Why is dvc.yaml important?

Without a pipeline definition, you may need to execute every Python script manually.

With DVC, you can run:

```powershell
dvc repro
```

DVC checks dependencies and runs the stages that need to be reproduced.

This is a simplified example. Your project's actual dvc.yaml contains five stages.

## 13. What is dvc.lock?

When you run:

```powershell
dvc repro
```

DVC creates or updates:

```text
dvc.lock
```

This file records information about the resolved dependencies and outputs of the pipeline.

It helps DVC determine whether the current pipeline matches the previously recorded state.

Normally, do not edit dvc.lock manually.

Commit it when it changes:

```powershell
git add dvc.yaml dvc.lock
git commit -m "Update DVC pipeline"
```

## 14. What is dvc repro?

The dvc repro command reproduces the Machine Learning pipeline.

Example:

```powershell
dvc repro
```

DVC checks whether:
- Input data changed.
- Python scripts changed.
- Pipeline dependencies changed.
- Parameters changed.

If a stage needs to run again, DVC executes it.

If nothing changed, DVC can skip the stage.

### Why use dvc repro?

It helps make the ML workflow reproducible and reduces unnecessary execution.

## 15. What is dvc dag?

The dvc dag command displays the pipeline architecture.

Run:

```powershell
dvc dag
```

For this project, the pipeline has five stages:

```text
Data Ingestion
      |
      v
Data Preprocessing
      |
      v
Feature Engineering
      |
      v
Model Building
      |
      v
Model Evaluation
```

## 16. What is dvc status?

The command:

```powershell
dvc status
```

Checks whether tracked data or pipeline dependencies have changed.

Example output:

```text
Data and pipelines are up to date.
```

This means DVC has not detected a change requiring pipeline reproduction.

## 17. DVC Metrics

Metrics are numerical values used to evaluate Machine Learning models.

Examples:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

This project stores evaluation results in:

```text
reports/evaluation.json
```

Display metrics:

```powershell
dvc metrics show
```

Compare metrics:

```powershell
dvc metrics diff
```

For meaningful comparisons, commit the earlier and newer metric versions to Git. The metric file must also be declared in the pipeline as a DVC metric or otherwise configured for DVC to recognise it.

## 18. DVC Experiments

DVC experiments allow you to test different configurations and compare results.

Run:

```powershell
dvc exp run
```

Display experiments:

```powershell
dvc exp show
```

Example experiments:
- Change TF-IDF maximum features.
- Change Naive Bayes settings.
- Change Logistic Regression regularization.
- Compare evaluation metrics.

An experiment that skips all stages because nothing changed is not a new model comparison. Change a controlled parameter before running another experiment.

Do not use the held-out test set repeatedly for model tuning.

## 19. DVC Workflow in This Project

The SMS Spam Detection project contains five stages.

| Stage | Python File | Purpose |
|---|---|---|
| Data Ingestion | data_ingestion.py | Load original SMS data |
| Data Preprocessing | data_preprocessing.py | Clean SMS messages |
| Feature Engineering | feature_engineering.py | Create TF-IDF features |
| Model Building | model_building.py | Train ML models |
| Model Evaluation | model_evaluation.py | Evaluate model performance |

The actual dependencies and outputs are defined in the project's dvc.yaml.

## 20. Complete DVC Workflow

A typical workflow after changing code or data:

### Step 1: Check Git status

```powershell
git status
```

### Step 2: Check DVC status

```powershell
dvc status
```

### Step 3: Reproduce the pipeline

```powershell
dvc repro
```

### Step 4: Display metrics

```powershell
dvc metrics show
```

### Step 5: Display pipeline

```powershell
dvc dag
```

### Step 6: Add Git-tracked changes

```powershell
git add src/ dvc.yaml dvc.lock reports/
```

### Step 7: Commit changes

```powershell
git commit -m "Update ML pipeline"
```

### Step 8: Push code to GitHub

```powershell
git push
```

### Step 9: Push DVC artifacts

```powershell
dvc push
```

Remember:
- git push uploads Git commits.
- dvc push uploads DVC objects.

They are different operations.

## 21. How Other Developers Can Use This Project

Clone the repository:

```powershell
git clone https://github.com/MohamedNajahi/SMS-Spam-Detection-Using-DVC.git
```

Enter the project:

```powershell
cd SMS-Spam-Detection-Using-DVC
```

Create a virtual environment:

```powershell
py -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install pandas numpy scikit-learn dvc joblib pyyaml matplotlib
```

Download the UCI dataset and place it in:

```text
data/download/extracted/SMSSpamCollection
```

Configure access to the shared DVC remote, then run:

```powershell
dvc pull
```

Reproduce the pipeline:

```powershell
dvc repro
```

Important: The current local remote at C:\dvc-storage\sms-spam is not accessible to other computers. A shared DVC remote must be configured before collaborators can download the author's DVC artifacts.

## 22. Common Errors

### Error 1: DVC command not recognised

Solution:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install dvc
dvc --version
```

### Error 2: Git remote origin already exists

Check:

```powershell
git remote -v
```

If the existing URL is correct, do not add it again.

If the URL is wrong:

```powershell
git remote set-url origin https://github.com/MohamedNajahi/SMS-Spam-Detection-Using-DVC.git
```

### Error 3: DVC cannot download files

Check:

```powershell
dvc remote list
dvc status -c
```

Check that:
- The remote is configured.
- You have permission to access it.
- The artifacts were uploaded using dvc push.
- The Git repository contains the correct DVC metadata.

### Error 4: dvc repro skips stages

This is usually normal if dependencies and outputs have not changed.

Check:

```powershell
dvc status
dvc dag
```

## 23. Important Best Practices

1. Use Git for source code and documentation.
2. Use DVC for large datasets and model artifacts.
3. Commit dvc.yaml and dvc.lock.
4. Do not commit secrets or credentials.
5. Use a shared DVC remote for collaboration.
6. Use dvc repro to reproduce pipelines.
7. Track evaluation metrics.
8. Use experiments to compare model configurations.
9. Keep test data separate from model tuning.
10. Document dependencies and setup instructions.

## 24. Quick DVC Command Revision

| Command | Meaning |
|---|---|
| dvc init | Initialize DVC |
| dvc add file.csv | Track a file |
| dvc status | Check DVC status |
| dvc remote add | Configure remote storage |
| dvc remote list | List remote storage |
| dvc push | Upload DVC objects |
| dvc pull | Download and check out DVC objects |
| dvc fetch | Download DVC objects to cache |
| dvc repro | Reproduce pipeline |
| dvc dag | Display pipeline |
| dvc metrics show | Display metrics |
| dvc metrics diff | Compare metrics |
| dvc exp run | Run an experiment |
| dvc exp show | Display experiments |

## 25. Official DVC Documentation

- DVC Documentation: https://dvc.org/doc
- DVC Data Management: https://dvc.org/doc/user-guide/data-management
- DVC Pipelines: https://dvc.org/doc/user-guide/pipelines
- DVC Metrics: https://dvc.org/doc/user-guide/metrics
- DVC Experiments: https://dvc.org/doc/user-guide/experiment-management

---

**Project:** SMS Spam Detection Using Machine Learning and DVC

**Author:** Mohamed Najahi

**GitHub:** https://github.com/MohamedNajahi/SMS-Spam-Detection-Using-DVC