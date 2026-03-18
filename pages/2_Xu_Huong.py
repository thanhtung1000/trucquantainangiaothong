import streamlit as st
import plotly.express as px
from utils import load_data

st.set_page_config(page_title="Xu Hướng", page_icon="📈")
st.title("📈 PAGE 2: XU HƯỚNG TAI NẠN THEO THỜI GIAN")

df = load_data()

if not df.empty:
    # Bộ lọc thời gian (Năm)
    st.sidebar.header("Bộ lọc thời gian")
    years = sorted(df['Year'].dropna().unique())
    selected_year = st.sidebar.select_slider("Chọn Năm để phân tích:", options=years, value=years[-1])

    # Lọc dữ liệu theo năm
    filtered_df = df[df['Year'] == selected_year]

    # Groupby theo Tháng
    trend_data = filtered_df.groupby('Month').size().reset_index(name='Total_Accidents')

    st.markdown(f"### Xu hướng tai nạn trong năm {selected_year}")
    
    # Biểu đồ Plotly
    fig = px.line(
        trend_data, x='Month', y='Total_Accidents', 
        markers=True, 
        title=f"Số lượng vụ tai nạn theo các tháng trong năm {selected_year}",
        labels={'Month': 'Tháng', 'Total_Accidents': 'Số vụ tai nạn'}
    )
    fig.update_xaxes(dtick=1) # Hiển thị đủ 12 tháng
    st.plotly_chart(fig, use_container_width=True)