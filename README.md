# Lumis AI

**Turning Data into Decisions with AI.**

Lumis AI is a data analysis utility designed to turn raw dataset variables into structured, actionable insights. By establishing a solid foundation for robust data handling, Lumis AI aims to bridge the gap between complex datasets and decisive actions.

> [!NOTE]
> This repository is a work in progress and does not represent a completed AI application. It is an evolving software product.

---

## Vision
The long-term vision of Lumis AI is to provide a self-service data profiling and insights engine that automates correlation detection, anomaly scanning, and natural language analytical reports for developers and business analysts alike.

---

## Current Version: `v0.1 — CSV Data Loader`
The initial release establishes a structured project hierarchy and handles the fundamentals of robust dataset importing.

### Current Features
* **Safe Dataset Import**: Securely imports CSV records into a pandas DataFrame.
* **Input Validation**: Verifies local file existence and enforces file extension integrity (`.csv`).
* **Error Mitigation**: Gracefully catches parsing and empty-file exceptions (`pd.errors.EmptyDataError`), outputting user-friendly error diagnostics.
* **Preview Profiling**: Automatically outputs a basic overview showing dataset head records and shape dimensions upon loading.

---

## Project Architecture & Folder Structure
Lumis AI is built with a modular structure designed for extensibility:

```text
Lumis AI/
├── assets/            # Static assets and media (e.g. diagrams, screenshots)
├── data/              # Raw data files (e.g. employee_data.csv)
├── notebooks/         # Jupyter Notebooks for exploratory data analysis
├── reports/           # Generated PDF/HTML analytical summaries
├── src/               # Application source code
│   ├── __init__.py    # Exposes core package interfaces
│   └── data_loader.py # DataLoader utility class
├── uploads/           # Target location for user uploaded files
├── .gitignore         # Excluded files list
├── app.py             # Main entry point orchestration script
├── README.md          # Project documentation
└── requirements.txt   # Project dependencies list
```

---

## Getting Started

### Prerequisites
* Python 3.10 or higher
* `pip` package manager

### Installation & Virtual Environment Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/lumis-ai.git
   cd lumis-ai
   ```

2. **Set up a virtual environment**:
   * **Windows (Command Prompt / PowerShell)**:
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   * **macOS / Linux**:
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Project

To execute the data loader and load the default sample dataset, run the following command:

```bash
python app.py
```

### Example Output
```text
Dataset Loaded Successfully!

  Employee Department  Salary
0    Aryan  Analytics   70000
1    Rahul    Finance   65000
2     Neha  Marketing   72000
3     Aman         HR   58000
4    Priya         IT   81000

Shape: (5, 3)
```

---

## Technologies Used
* **Python**: Core programming language.
* **Pandas**: Fast and powerful data analysis toolkit.
* **OpenPyXL**: Excel file reader support.
* **Python-dotenv**: Environment configuration utility.

---

## Roadmap: v0.1 to v1.0
- [x] **v0.1**: Initial setup with modular CSV loader, directory layout, and robust local error management.
- [ ] **v0.3**: Excel (`.xlsx`) and JSON parsing integration.
- [ ] **v0.5**: Automatic statistical analysis, detecting column types, and scanning for missing values.
- [ ] **v0.7**: Interactive web GUI (using vanilla JS/HTML or visual loaders) for dataset exploration.
- [ ] **v0.9**: Multi-variable charting (correlation matrices, bar charts, trend lines).
- [ ] **v1.0**: AI-powered descriptive insights summarizing patterns in standard language.

---

## Future Improvements
* Define validation rules using configurable configuration schemas.
* Enhance warning messages during type inference mismatch.
* Improve CSV edge-case handling (alternative delimiters and encodings).
