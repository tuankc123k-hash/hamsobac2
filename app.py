import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Giải Hàm Số Bậc 2", page_icon="📈")

st.title("📈 Dùng AI để Giải và Minh Họa Hàm Số Bậc 2")
st.write("Nhập vào các hệ số của hàm số bậc 2:  \n"
         "Hàm có dạng **y = ax² + bx + c**")

# Nhập hệ số
a = st.number_input("Hệ số a", value=1.0)
b = st.number_input("Hệ số b", value=0.0)
c = st.number_input("Hệ số c", value=0.0)

if st.button("Giải và vẽ đồ thị"):
    # Tính delta và nghiệm
    delta = b**2 - 4*a*c

    st.subheader("🧮 Kết quả giải phương trình")
    if delta < 0:
        st.error("Phương trình vô nghiệm thực.")
    elif delta == 0:
        x = -b / (2*a)
        st.info(f"Phương trình có nghiệm kép: x = {x:.2f}")
    else:
        x1 = (-b + np.sqrt(delta)) / (2*a)
        x2 = (-b - np.sqrt(delta)) / (2*a)
        st.success(f"Phương trình có 2 nghiệm phân biệt: x₁ = {x1:.2f}, x₂ = {x2:.2f}")

    # Đỉnh parabol
    x_vertex = -b / (2*a)
    y_vertex = a*x_vertex**2 + b*x_vertex + c

    st.subheader("📊 Đồ thị hàm số y = ax² + bx + c")
    x_vals = np.linspace(x_vertex - 10, x_vertex + 10, 400)
    y_vals = a*x_vals**2 + b*x_vals + c

    fig, ax = plt.subplots()
    ax.plot(x_vals, y_vals, label=f"y = {a}x² + {b}x + {c}")
    ax.scatter(x_vertex, y_vertex, color='red', label='Đỉnh parabol')
    ax.axhline(0, color='black', linewidth=0.5)
    ax.axvline(0, color='black', linewidth=0.5)
    ax.legend()
    st.pyplot(fig)

    st.subheader("🧠 So sánh AI và cách học sinh học trên lớp")
    st.write("""
    - **AI (trí tuệ nhân tạo)** giải bằng cách nhập công thức, tính toán và vẽ đồ thị tự động bằng máy tính.  
    - **Học sinh trên lớp** thường phải:
        - Tính ∆ (delta), tìm nghiệm bằng tay.  
        - Xác định đỉnh, trục đối xứng, bảng biến thiên.  
        - Vẽ đồ thị bằng thước và giấy.  
    - **Điểm khác biệt:** AI nhanh, chính xác, trực quan; học sinh hiểu sâu bản chất hơn khi làm thủ công.
    """)
