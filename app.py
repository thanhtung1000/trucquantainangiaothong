import streamlit as st

st.set_page_config(page_title="US Accidents Dashboard", page_icon="🚗", layout="wide")

st.title("🚗 HỆ THỐNG PHÂN TÍCH TAI NẠN GIAO THÔNG MỸ")
st.markdown("""
Chào mừng đến với Dashboard phân tích dữ liệu US Accidents. 
Hệ thống được chia thành 5 trang chính ở menu bên trái để đáp ứng các góc nhìn phân tích khác nhau:
1. **Tổng quan:** Các chỉ số KPI chính về tình hình tai nạn.
2. **Xu hướng:** Phân tích sự thay đổi số lượng vụ tai nạn theo thời gian.
3. **Khu vực:** So sánh mật độ tai nạn giữa các tiểu bang.
4. **Phân tích yếu tố (Thời tiết):** Đánh giá các nguyên nhân, điều kiện môi trường dẫn đến tai nạn.
5. **Trải nghiệm tương tác:** Chế độ lọc sâu đa chiều dành cho người dùng.

👈 **Vui lòng chọn các trang ở thanh Sidebar (Bên trái) để bắt đầu khám phá.**
""")