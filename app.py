import streamlit as st
import pandas as pd

st.set_page_config(page_title="ERP عقود", layout="wide")
st.markdown("<h2 style='text-align:center'>🏗️ ERP عقود المقاولات</h2>", unsafe_allow_html=True)

menu = st.sidebar.radio("القائمة", ["📊 لوحة التحكم", "📄 رفع ملف", "📈 المقارنة"])

if menu == "📊 لوحة التحكم":
    st.subheader("لوحة التحكم")
    try:
        conn = st.connection("supabase", type="sql")
        df = conn.query("SELECT * FROM public.v_subcontractor_balance_ar LIMIT 100")
        st.success(f"متصل بـ SQL - عدد الصفوف: {len(df)}")
        st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.warning("لسه مش متوصل بـ SQL - هنوصله في الخطوة اللي بعدها")
        st.code(str(e))

elif menu == "📄 رفع ملف":
    st.subheader("رفع ملف PDF")
    f = st.file_uploader("ارفع العقد / الملحق / المستخلص", type="pdf")
    if f:
        st.success(f"وصل الملف: {f.name}")

else:
    st.subheader("العقد + الملاحق - المنفذ = المتبقي")
    st.info("هنا هيظهر جدول المقارنة من SQL بعد الربط")
