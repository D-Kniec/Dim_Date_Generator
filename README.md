# Fabric Lakehouse Toolkit

A set of utility scripts I use for Microsoft Fabric projects.
The goal is to move business logic upstream ("Shift Left") — handling transformations in Python/SQL instead of DAX.

## What's inside

* **DimDate Generator** (`notebooks/dim_date_builder.ipynb`)
    * Generates a Calendar Delta Table (2020-2030).
    * Includes **Fiscal Years**, **Offsets** (CurrentMonth, PreviousMonth logic), and **Polish Holidays**.
    * Calculates working days for logistics reporting.

* **Holiday Loader** (`utils/generate_holidays_csv.py`)
    * Helper script using the `holidays` library.
    * Generates the configuration CSV automatically (no hardcoded dates).

## How to run

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  Generate the config file:
    ```bash
    python utils/generate_holidays_csv.py
    ```

3.  Run the notebook `notebooks/dim_date_builder.ipynb`.
    * If running locally: it generates a Pandas DataFrame.
    * If running in Fabric: it saves the table to OneLake (Delta format).

## Stack
* Python 3.10+
* Pandas / NumPy
* PySpark (for OneLake integration)