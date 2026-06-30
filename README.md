# Lumis AI

**A structured data profiling and preparation engine for analytics.**

---

## About Lumis

Lumis AI is a Python-based utility designed to handle safe dataset importing, validation, and preview profiling. The tool aims to bridge the gap between raw data files and analytical processing by establishing a robust, error-tolerant foundation for data handling. 

Lumis is being built to provide a reliable, modular entry point for datasets, reducing the friction commonly associated with manual loading and validation pipelines.

---

## Why Lumis?

In any analytical workflow, developers and analysts spend significant time on repetitive data preparation steps before actual analysis begins:

* **Repetitive Data Loading**: Writing boilerplate code to handle file paths, check extensions, and configure parsing parameters.
* **Dataset Validation**: Ensuring files are structurally sound, conform to expected formats, and are not empty.
* **Data Quality Checks**: Finding missing values, identifying incorrect data types, and checking for anomalies early in the pipeline.

Lumis addresses these pain points by offering an automated, modular, and reusable loading layer that catches data issues at ingest time, before they cascade into downstream tasks.

---

## Current Release

> [!NOTE]
> ### 🚀 Current Release: `v0.1 — CSV Data Loader`
> The initial release establishes a structured project hierarchy and handles the fundamentals of robust local dataset importing with safe validation, parsing, and diagnostic reporting.

---

## Features

* **✅ Modular DataLoader**: Dedicated data access layer via the [DataLoader](file:///c:/Users/user/Desktop/Lumis%20AI/src/data_loader.py) class for reusable data ingestion.
* **✅ CSV Validation**: Verifies local file existence and enforces file extension integrity (`.csv`).
* **✅ Exception Handling**: Gracefully handles parsing errors, empty files (`pd.errors.EmptyDataError`), and missing resources with user-friendly diagnostics.
* **✅ Dataset Preview**: Automatically outputs basic structural metadata, including dataset head records and shape dimensions upon successful load.

---

## Project Structure

The project has a modular layout designed for extensibility:

```text
Lumis AI/
├── assets/            # Static assets and documentation media
├── data/              # Sample datasets for development and testing
├── notebooks/         # Jupyter Notebooks for exploratory data analysis
├── reports/           # Target directory for generated analytical summaries
├── src/               # Application source code
│   ├── __init__.py    # Exposes core package interfaces
│   └── data_loader.py # DataLoader utility class
├── uploads/           # Target location for user uploaded files
├── .gitignore         # Excluded paths and build artifacts list
├── app.py             # Main entry point orchestration script
├── README.md          # Project documentation
└── requirements.txt   # Pin-point project dependency list
```

---

## Installation

### Prerequisites

* Python 3.10 or higher
* `pip` package manager

### Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/thearyanprasad/Lumis-AI.git
   cd Lumis-AI
   ```

2. **Configure virtual environment**:
   * **Windows (PowerShell)**:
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

To execute the data loader and load the default sample dataset, run:

```bash
python app.py
```

### Sample Output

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

## Technologies

* **Python** — Core application language, selected for its strong ecosystem in data processing.
* **Pandas** — Reading and processing datasets into structured DataFrames.
* **OpenPyXL** — Future Excel (`.xlsx`) file reader support.
* **python-dotenv** — Environment configuration utility for managing environment variables and local settings.

---

## Development Roadmap

* **✅ v0.1**: CSV Data Loader
* **⬜ v0.2**: Data Quality Analyzer
* **⬜ v0.3**: Automatic KPI Detection
* **⬜ v0.4**: Executive Summary Generator
* **⬜ v0.5**: Ask Lumis (Natural Language Queries)
* **⬜ v0.6**: Business Recommendations
* **⬜ v1.0**: Public Web Application

---

## Development Progress

| Version | Status |
| :--- | :--- |
| **v0.1** | Completed |
| **v0.2** | In Progress |
| **v0.3** | Planned |
| **v0.4** | Planned |
| **v0.5** | Planned |
| **v0.6** | Planned |
| **v1.0** | Planned |

---

## Release Notes

### v0.1

#### Added
* Modular [DataLoader](file:///c:/Users/user/Desktop/Lumis%20AI/src/data_loader.py) class.
* Safe CSV file validation (existence and extension checks).
* Graceful exception handling for empty or malformed files.
* Project folder structure and path separation.
* Requirements management configuration.

#### Next
* Data Quality Analyzer implementation.

---

## Future Improvements

* Add flexible schema-based validation configurations.
* Improve warning messages during data type inference mismatches.
* Implement support for alternative CSV delimiters and custom encodings.

---

## License

This project is licensed under the MIT License - see the [LICENSE](file:///c:/Users/user/Desktop/Lumis%20AI/LICENSE) file for details.

---

## Contribution

Lumis AI is currently under active development. Contributions, bug reports, and feedback are welcome as the project moves along the roadmap.
