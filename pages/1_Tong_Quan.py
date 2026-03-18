import streamlit as st
from utils import load_data

st.set_page_config(page_title="Tổng Quan", page_icon="📊")
st.title("📊 PAGE 1: TỔNG QUAN TÌNH HÌNH TAI NẠN")

df = load_data()

if not df.empty:
    st.markdown("### 📌 Chỉ số quan trọng (KPIs)")
    
    # Tính toán KPI
    total_accidents = len(df)
    total_states = df['State'].nunique()
    severe_accidents = len(df[df['Severity'] >= 3])
    
    # Hiển thị bằng st.metric
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Tổng số vụ tai nạn", value=f"{total_accidents:,}")
    with col2:
        st.metric(label="Số Bang ghi nhận", value=total_states)
    with col3:
        st.metric(label="Số vụ Nghiêm trọng (Mức 3 & 4)", value=f"{severe_accidents:,}")

    st.markdown("---")
    st.markdown("### 📋 Bảng tổng hợp số liệu theo Mức độ nghiêm trọng (Severity)")
    # Groupby tổng hợp
    summary_df = df.groupby('Severity').size().reset_index(name='Số lượng vụ')
    summary_df['Tỷ lệ (%)'] = (summary_df['Số lượng vụ'] / total_accidents * 100).round(2)
    st.dataframe(summary_df, use_container_width=True)