import streamlit as st
import pandas as pd
import json
from streamlit_dynamic_filters import DynamicFilters

# Set page layout to wide
st.set_page_config(layout="wide", page_title="Merge and Filter", page_icon="🔍")

# App title
st.markdown("<h1 style='color:#51534a;'>Merge and Filter</h1>", unsafe_allow_html=True)

# app description
st.markdown(
    """
    <p style='color:#51534a; font-size:16px; margin-bottom:24px;'>
    Upload multiple CSV or GeoJSON files to merge and filter the data. Use the dynamic filter to explore Compliance.
    </p>
    """,
    unsafe_allow_html=True
)

def load_file(file):
    """Load a file (CSV or GeoJSON) and return a DataFrame"""
    if file.name.endswith('.csv'):
        return pd.read_csv(file)
    elif file.name.endswith('.geojson'):
        geojson_data = json.load(file)
        # Convert GeoJSON features to DataFrame
        features = geojson_data.get('features', [])
        records = []
        for feature in features:
            record = feature.get('properties', {})
            records.append(record)
        return pd.DataFrame(records)
    return None

def merge_datasets(uploaded_files):
    """Merge all uploaded datasets"""
    if not uploaded_files:
        return None
    
    dataframes = []
    for file in uploaded_files:
        df = load_file(file)
        if df is not None:
            dataframes.append(df)
    
    if not dataframes:
        return None
    
    # Merge all dataframes
    merged_df = pd.concat(dataframes, ignore_index=True)
    return merged_df

# File uploader for multiple files (GeoJSON and CSV)
uploaded_files = st.file_uploader(
    "Upload files",
    type=["geojson", "csv"],
    accept_multiple_files=True
)

# Display preview table
if uploaded_files:
    
    # Merge and display
    merged_data = merge_datasets(uploaded_files)
    
    if merged_data is not None:
        st.markdown("<h2 style='color:#007680;'>Preview</h2>", unsafe_allow_html=True)

        # 30 70 column layout
        col1, col2 = st.columns([3, 7])
        with col1:
            dynamic_filters = DynamicFilters(merged_data, filters=['Recommended Compliance Status'])  # Replace with actual column names
            dynamic_filters.display_filters()

        with col2: 
            # put nothing here for now
            st.write("")            
            
        stats_html = f"""
        <div style='display:flex; gap:12px; flex-wrap: wrap; align-items:center; margin-bottom:16px;'>
            <div style=''>
                <strong>Total Records:</strong> {len(merged_data)}
            </div>
            <div style=''>
                <strong>Filtered Records:</strong> {len(dynamic_filters.filter_df())}
            </div>
        </div>
        """
        st.markdown(stats_html, unsafe_allow_html=True)

        # st.dataframe(merged_data, use_container_width=True)
        dynamic_filters.display_df()
else:
    st.info("No files uploaded yet. Upload CSV or GeoJSON files to get started.")
