import streamlit as st
import plotly.express as px
from utils import load_data

st.set_page_config(page_title="Trải Nghiệm", page_icon="✨")
st.title("✨ PAGE 5: KHÔNG GIAN PHÂN TÍCH TƯƠNG TÁC SÂU")

df = load_data()

if not df.empty:
    # Sidebar gom nhóm toàn bộ bộ lọc
    st.sidebar.header("🎯 Bộ Lọc Đa Chiều")
    selected_year = st.sidebar.selectbox("1. Chọn Năm:", sorted(df['Year'].dropna().unique()))
    
    # Lọc Bang theo năm đã chọn để tối ưu dữ liệu
    available_states = df[df['Year'] == selected_year]['State'].dropna().unique()
    selected_state = st.sidebar.selectbox("2. Chọn Bang:", sorted(available_states))

    # Xử lý dữ liệu dựa trên bộ lọc
    filtered_data = df[(df['Year'] == selected_year) & (df['State'] == selected_state)]

    st.markdown(f"**Dữ liệu đang hiển thị cho:** Bang `{selected_state}` trong năm `{selected_year}`")

    # Sử dụng Tabs để tổ chức nội dung gọn gàng
    tab1, tab2, tab3 = st.tabs(["📊 Phân phối Nhiệt độ", "⏰ Tai nạn theo Giờ", "📂 Xem Dữ liệu Gốc"])

    with tab1:
        st.markdown("#### Biểu đồ phân phối Nhiệt độ (Histogram)")
        fig_hist = px.histogram(filtered_data, x="Temperature(F)", nbins=30, color_discrete_sequence=['indianred'])
        st.plotly_chart(fig_hist, use_container_width=True)

    with tab2:
        st.markdown("#### Khung giờ cao điểm xảy ra tai nạn")
        hour_counts = filtered_data['Hour'].value_counts().reset_index()
        hour_counts.columns = ['Giờ trong ngày', 'Số vụ']
        fig_hour = px.bar(hour_counts, x='Giờ trong ngày', y='Số vụ', text_auto=True)
        st.plotly_chart(fig_hour, use_container_width=True)

    with tab3:
        # Sử dụng Expander để ẩn/hiện dữ liệu, tránh làm rối mắt
        with st.expander("Bấm vào đây để xem dữ liệu chi tiết"):
            st.dataframe(filtered_data.head(100)) # Hiển thị 100 dòng đầu để tránh lag
            
        # Thêm nút Download (tăng điểm trải nghiệm người dùng)
        csv = filtered_data.head(100).to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Tải xuống dữ liệu mẫu (CSV)",
            data=csv,
            file_name=f'tai_nan_{selected_state}_{selected_year}.csv',
            mime='text/csv',
        )