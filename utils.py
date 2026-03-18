import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_data():
    file_path = os.path.join("data", "processed", "cleaned_US_Accidents.parquet")
    if not os.path.exists(file_path):
        st.error("Không tìm thấy file dữ liệu. Vui lòng chạy code làm sạch trước!")
        return pd.DataFrame()
    
    df = pd.read_parquet(file_path)
    return df