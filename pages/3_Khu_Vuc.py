import streamlit as st
import plotly.express as px
import pydeck as pdk
from utils import load_data

st.set_page_config(page_title="Khu Vực", page_icon="🗺️", layout="wide")
st.title("🗺️ PAGE 3: PHÂN TÍCH KHÔNG GIAN VÀ ĐỊA LÝ")

df = load_data()

if not df.empty:
    st.sidebar.header("Bộ lọc Bản đồ")
    # Lọc theo tiểu bang để bản đồ không bị quá tải
    all_states = sorted(df['State'].dropna().unique())
    selected_state = st.sidebar.selectbox("📍 Chọn Bang để xem bản đồ nhiệt:", options=all_states, index=all_states.index('CA') if 'CA' in all_states else 0)

    # Lọc dữ liệu theo Bang được chọn
    state_data = df[df['State'] == selected_state].dropna(subset=['Start_Lat', 'Start_Lng'])

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown(f"### 📍 Bản đồ mật độ tai nạn tại {selected_state}")
        st.markdown("Cột sáng/cao thể hiện khu vực có nhiều tai nạn tập trung.")
        
        # Lấy mẫu 20,000 dòng để trình duyệt không bị treo khi render bản đồ 3D
        map_data = state_data.sample(n=min(20000, len(state_data)), random_state=42)
        
        # Cấu hình PyDeck (Bản đồ 3D Hexagon)
        view_state = pdk.ViewState(
            latitude=map_data['Start_Lat'].mean(),
            longitude=map_data['Start_Lng'].mean(),
            zoom=5, pitch=45 # Góc nghiêng 3D
        )
        
        layer = pdk.Layer(
            'HexagonLayer',
            data=map_data,
            get_position=['Start_Lng', 'Start_Lat'],
            radius=2000, # Bán kính lục giác (mét)
            elevation_scale=50,
            elevation_range=[0, 3000],
            pickable=True,
            extruded=True, # Bật chế độ 3D
        )
        
        st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view_state, tooltip={"text": "Khu vực có mật độ tai nạn cao"}))

    with col2:
        st.markdown("### 📊 Top 10 Thành phố nhiều tai nạn nhất")
        top_cities = state_data['City'].value_counts().head(10).reset_index()
        top_cities.columns = ['Thành phố', 'Số vụ']
        fig = px.bar(top_cities, x='Số vụ', y='Thành phố', orientation='h', text_auto=True)
        fig.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig, use_container_width=True)