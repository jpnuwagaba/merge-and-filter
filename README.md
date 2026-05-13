# Merge and Filter

A simple Streamlit app for uploading CSV or GeoJSON files, merging them into one dataset, and filtering the rows using dynamic filters.

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   streamlit run app.py
   ```

## Usage

- Upload one or more `.csv` or `.geojson` files.
- The app merges the uploaded datasets.
- Use the preset filter panel to narrow results.
- The total and filtered record counts are displayed above the result table.

## Requirements

- `streamlit`
- `pandas`
- `streamlit-dynamic-filters`
