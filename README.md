
# 🐍 PyFix AI
### Intelligent Python Error Detection and Debugging Assistant

## 📌 Project Overview

PyFix AI is a machine learning-based Python error detection and debugging assistant. It helps beginners understand common Python errors by providing error classifications, explanations, and suggested fixes.

## ✨ Features

- Python syntax error detection
- Indentation error detection
- Machine learning-based error classification
- Error explanations
- Suggested fixes
- Interactive dashboard
- Error history
- Error category visualization

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- Scikit-learn
- Plotly
- TF-IDF Vectorization
- Linear Support Vector Classification (Linear SVC)
- Python AST

## 🧠 Machine Learning Algorithm

PyFix AI uses a machine learning pipeline consisting of:

1. TF-IDF Vectorizer
2. Linear Support Vector Classifier (Linear SVC)

The model is trained using a dataset containing Python error messages and their corresponding error categories.

## 📂 Project Structure

```text
PyFix_AI/
│
├── data/
│   └── error_dataset.csv
│
├── model/
│   ├── train_model.py
│   └── pyfix_model.pkl
│
├── utils/
│   └── error_analyzer.py
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd PyFix_AI
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Train the machine learning model

```bash
python model/train_model.py
```

### 7. Run the application

```bash
python -m streamlit run streamlit_app.py
```

## 🔍 How It Works

1. The user enters Python code or a Python error message.
2. The application checks code syntax using Python AST.
3. Pasted error messages are classified using the trained ML model.
4. The application retrieves explanations and suggested fixes from the dataset.
5. Results are displayed through the Streamlit interface.

## 📊 Dataset

The project uses a sample dataset containing Python error messages, error categories, explanations, and suggested fixes.

## ⚠️ Limitations

- The model uses a small sample dataset.
- Predictions are experimental and may not identify every error correctly.
- Syntax checking does not detect all runtime errors.
- The application does not execute user-submitted code.

## 🚀 Future Enhancements

- Expand the training dataset.
- Improve classification performance.
- Add more Python error categories.
- Provide better debugging suggestions.
- Add persistent analysis history.
- Develop more advanced code analysis features.

## 👩‍💻 Project

**Project Name:** PyFix AI

**Domain:** Artificial Intelligence and Machine Learning

**Application:** Python Error Detection and Debugging
