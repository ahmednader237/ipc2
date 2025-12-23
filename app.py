import streamlit as st

def calculate_ipc():
    st.set_page_config(page_title="حاسبة الوزن المطلوب", layout="wide")
    st.title("حاسبة الوزن المطلوب (IPC Calculator)")
    st.markdown("أداة لحساب الوزن المطلوب من Lot 2 بناءً على البيانات المدخلة.")

    # Input fields organized in columns for better layout
    col1, col2, col3 = st.columns(3)

    with col1:
        st.header("البيانات العامة")
        total_theoretical = st.number_input("الوزن النظري الكلي (Total Theoretical - kg)", min_value=0.0, format="%.6f", key="total_theoretical")

    with col2:
        st.header("بيانات Lot 1")
        lot1_assay = st.number_input("نسبة الفحص لـ Lot 1 (Assay %)", min_value=0.0, max_value=100.0, format="%.6f", key="lot1_assay")
        lot1_moisture = st.number_input("نسبة الرطوبة لـ Lot 1 (Moisture %)", min_value=0.0, max_value=100.0, format="%.6f", key="lot1_moisture")
        lot1_weight = st.number_input("الوزن الفعلي لـ Lot 1 (Actual Weight - kg)", min_value=0.0, format="%.6f", key="lot1_weight")

    with col3:
        st.header("بيانات Lot 2")
        lot2_assay = st.number_input("نسبة الفحص لـ Lot 2 (Assay %)", min_value=0.0, max_value=100.0, format="%.6f", key="lot2_assay")
        lot2_moisture = st.number_input("نسبة الرطوبة لـ Lot 2 (Moisture %)", min_value=0.0, max_value=100.0, format="%.6f", key="lot2_moisture")

    st.markdown("---")

    if st.button("احسب الوزن المطلوب (CALCULATE)", use_container_width=True):
        try:
            # التحقق من أن جميع المدخلات أكبر من أو تساوي الصفر
            inputs = [total_theoretical, lot1_assay, lot1_moisture, lot1_weight, lot2_assay, lot2_moisture]
            if any(i is None or i < 0 for i in inputs):
                st.error("الرجاء إدخال أرقام صحيحة وموجبة في جميع الحقول.")
                return

            # Effective % for each lot
            # (Assay * (100 - Moisture)) / 100
            lot1_effective = (lot1_assay * (100 - lot1_moisture)) / 100
            lot2_effective = (lot2_assay * (100 - lot2_moisture)) / 100

            # Theoretical covered by Lot 1
            # Lot 1 Actual Weight * (Lot 1 Effective / 100)
            theoretical_from_lot1 = lot1_weight * (lot1_effective / 100)

            # Remaining theoretical
            remaining_theoretical = total_theoretical - theoretical_from_lot1

            # Weight required from Lot 2
            # Remaining theoretical / (Lot 2 Effective / 100)
            
            # التحقق من القسمة على صفر
            if lot2_effective == 0:
                st.error("خطأ في الحساب: نسبة الفحص لـ Lot 2 بعد خصم الرطوبة تساوي صفر. لا يمكن إكمال الحساب.")
                return

            lot2_required = remaining_theoretical / (lot2_effective / 100)

            if lot2_required < 0:
                st.warning(f"الوزن المطلوب من Lot 2 هو قيمة سالبة: {lot2_required:.6f} كجم. هذا يعني أن Lot 1 قد غطى بالفعل الوزن النظري الكلي أو تجاوزه.")
            
            st.success(f"**الوزن المطلوب من Lot 2:**")
            st.metric(label="Lot 2 Required Weight", value=f"{lot2_required:.6f} kg")

        except Exception as e:
            st.error(f"حدث خطأ أثناء الحساب. الرجاء التأكد من إدخال أرقام صالحة. الخطأ: {e}")

    st.markdown("---")
    st.caption("Made by: Dr Ahmed Nader")

if __name__ == "__main__":
    calculate_ipc()
