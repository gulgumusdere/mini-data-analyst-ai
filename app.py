import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Mini AI Data Analyst 🧮")
st.write("CSV yükleyin, sütunları seçin, filtreleyin ve analiz edin!")

uploaded_file = st.file_uploader("CSV dosyanızı seçin", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Veri Önizlemesi")
    st.write(df.head())

    st.subheader("Temel İstatistikler")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    if numeric_cols:
        selected_cols = st.multiselect("Hangi sütunları görmek istersiniz?", numeric_cols, default=numeric_cols[:2])

        for col in selected_cols:
            min_val = float(df[col].min())
            max_val = float(df[col].max())
            selected_range = st.slider(f"{col} aralığını seçin", min_val, max_val, (min_val, max_val))
            filtered_df = df[(df[col] >= selected_range[0]) & (df[col] <= selected_range[1])]
            st.subheader(f"{col} Grafiği (Filtreli)")
            st.bar_chart(filtered_df[[col]])

        # Korelasyon grafiği
        if len(selected_cols) > 1:
            st.subheader("Korelasyon Matrisi")
            corr = df[selected_cols].corr()
            st.write(corr)
            fig, ax = plt.subplots()
            cax = ax.matshow(corr, cmap='coolwarm')
            fig.colorbar(cax)
            ax.set_xticks(range(len(selected_cols)))
            ax.set_yticks(range(len(selected_cols)))
            ax.set_xticklabels(selected_cols, rotation=45)
            ax.set_yticklabels(selected_cols)
            st.pyplot(fig)
    else:
        st.write("Sayısal sütun bulunamadı.")