import pandas as pd
import os

input_path = os.path.join("data", "raw", "US_Accidents_March23.csv")
output_dir = os.path.join("data", "processed")
# Lưu ý: Đổi đuôi file thành .parquet
output_path = os.path.join(output_dir, "cleaned_US_Accidents.parquet")

def clean_full_data():
    print(" Đang đọc toàn bộ dữ liệu...")
    
    # 1. Giữ lại các cột quan trọng nhất cho 5 Page để tối ưu RAM
    cols_to_keep = [
        'ID', 'Severity', 'Start_Time', 
        'City', 'State', 'Start_Lat', 'Start_Lng',
        'Temperature(F)', 'Weather_Condition', 
        'Visibility(mi)', 'Wind_Speed(mph)' # Thêm để phong phú dữ liệu EDA
    ]
    
    df = pd.read_csv(input_path, usecols=cols_to_keep)
    print(f"Kích thước ban đầu: {df.shape}")
    
    # 2. Xóa các dòng bị thiếu thông tin CỐT LÕI (Bắt buộc làm để biểu đồ không lỗi)
    df = df.dropna(subset=['City', 'State', 'Start_Time', 'Weather_Condition'])
    
    # Điền giá trị thiếu cho thời tiết bằng trung vị (giữ lại tối đa dữ liệu)
    df['Temperature(F)'] = df['Temperature(F)'].fillna(df['Temperature(F)'].median())
    df['Visibility(mi)'] = df['Visibility(mi)'].fillna(df['Visibility(mi)'].median())
    df['Wind_Speed(mph)'] = df['Wind_Speed(mph)'].fillna(df['Wind_Speed(mph)'].median())
    
    # 3. Xử lý định dạng thời gian
    print(" Đang phân tích thời gian (bước này sẽ mất vài phút)...")
    df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
    df = df.dropna(subset=['Start_Time'])
    
    # Trích xuất đặc trưng thời gian
    df['Year'] = df['Start_Time'].dt.year
    df['Month'] = df['Start_Time'].dt.month
    df['Hour'] = df['Start_Time'].dt.hour
    
    # 4. Lưu định dạng Parquet
    print(" Đang nén và lưu file dạng Parquet...")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    # Cần cài đặt thư viện pyarrow hoặc fastparquet để chạy lệnh này
    df.to_parquet(output_path, index=False)
    
    print(f" Hoàn tất! Toàn bộ dữ liệu sạch đã được lưu tại: {output_path}")
    print(f"Kích thước dữ liệu cuối cùng: {df.shape}")

if __name__ == "__main__":
    clean_full_data()