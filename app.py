import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashboard Online Food", layout="wide")

st.title("Dashboard Online Food")
st.write("analisa data oneline food")

df = pd.read_csv("data/onlinefoods.csv")

st.sidebar.title("Dashboard Online Food")
st.sidebar.header("Filter Data")

gender_options = df['Gender'].unique()
gender_filter = st.sidebar.multiselect(
    "Pilih Gender",
    options = gender_options,
    default = gender_options
)


occ_options = df['Occupation'].unique()
occ_filter = st.sidebar.multiselect(
    "Pilih Occupation",
    options = occ_options,
    default = occ_options
)


pilihan_analisis = st.sidebar.selectbox(
    "Pilih Data yang Dianalisis:",
    options=["Lokasi Pemesan (Peta)", "Distribusi Pendapatan", "Proporsi Feedback", "Tren Umur"]
)

if pilihan_analisis != "Lokasi Pemesan (Peta)":
    jenis_grafik = st.sidebar.selectbox(
        "Pilih Jenis Grafik:",
        options=["Bar Chart", "Line Chart", "Area Chart"]
    )

df_selection = df.query(
    "Gender == @gender_filter & Occupation == @occ_filter"
)


st.markdown('---')
st.subheader("Data Online Food")

total_data = len(df_selection)
rata_umur  = round(df_selection['Age'].mean(), 2)
keluarga_mean = round(df_selection['Family size'].mean(), 1)


kolom1, kolom2, kolom3 = st.columns(3)

with kolom1:
    st.metric(label="Total Pesanan", value=f"{total_data} Transaksi")

with kolom2:
    st.metric(label="Rata-rata Umur Pembeli", value=f"{rata_umur} Tahun")

with kolom3:
    st.metric(label="Rata-rata Ukuran Keluarga", value=f"{keluarga_mean} Orang")

st.dataframe(df_selection.head(10))

if(pilihan_analisis == "Lokasi Pemesan (Peta)"):
    st.subheader("Peta Lokasi Pemesan")
    st.map(df_selection)
else:
    if(pilihan_analisis == "Distribusi Pendapatan"):
      data_plot = df_selection['Monthly Income'].value_counts()
      judul_grafik = "**Distribusi Pendapatan Bulanan**" 
    
    elif(pilihan_analisis == "Proporsi Feedback"):
        data_plot = df_selection['Feedback'].value_counts()
        judul_grafik = "**Proporsi Feedback**"

    elif(pilihan_analisis == "Tren Umur"):
        data_plot = df_selection['Age'].value_counts().sort_index()
        judul_grafik = "**Tren Umur Pembeli**"

    
    if jenis_grafik == "Bar Chart":
        st.bar_chart(data_plot)
    elif jenis_grafik == "Line Chart":
        st.line_chart(data_plot)
    elif jenis_grafik == "Area Chart":
        st.area_chart(data_plot)


st.markdown('---')