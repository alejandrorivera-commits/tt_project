# app.py — Paso 4: Dashboard básico con Streamlit + plotly-express

from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Vehicles US — Dashboard", layout="wide")
st.header("Vehicles US — Cuadro de mandos")

# --- Carga de datos (mismo CSV que usaste en el notebook) ---
DATA_PATH = Path("data/vehicles_us.csv")
df = pd.read_csv(DATA_PATH)

st.write("Vista rápida (primeras filas):")
st.dataframe(df.head())

# Columnas numéricas / categóricas para selección
num_cols = df.select_dtypes(include="number").columns.tolist()
cat_cols = df.select_dtypes(exclude="number").columns.tolist()

# Controles
st.sidebar.subheader("Controles")
# Parámetros para histograma
hist_col = st.sidebar.selectbox(
    "Columna numérica (histograma)", 
    num_cols, 
    index=num_cols.index("price") if "price" in num_cols else 0
)
bins = st.sidebar.slider("Bins (histograma)", 5, 100, 40)

# Parámetros para dispersión
x_scatter = st.sidebar.selectbox(
    "X (dispersión)", 
    num_cols, 
    index=num_cols.index("model_year") if "model_year" in num_cols else 0
)
y_scatter = st.sidebar.selectbox(
    "Y (dispersión)", 
    num_cols, 
    index=num_cols.index("price") if "price" in num_cols else (1 if len(num_cols) > 1 else 0)
)
color_scatter = st.sidebar.selectbox(
    "Color (opcional)", 
    ["(ninguno)"] + cat_cols, 
    index=(["(ninguno)"] + cat_cols).index("condition") if "condition" in cat_cols else 0
)

# Alternativa opcional: checkboxes en lugar de botones
use_checkboxes = st.sidebar.checkbox("Usar casillas de verificación (opcional)")

# =============== MODO BOTONES (requerido) ===============
if not use_checkboxes:
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Construir histograma"):
            st.write(f"Histograma de **{hist_col}**")
            fig_h = px.histogram(df, x=hist_col, nbins=bins, title=f"Histograma de {hist_col}")
            st.plotly_chart(fig_h, use_container_width=True)

    with col2:
        if st.button("Construir gráfico de dispersión"):
            st.write(f"Dispersión **{y_scatter}** vs **{x_scatter}**")
            color_arg = None if color_scatter == "(ninguno)" else color_scatter
            fig_s = px.scatter(
                df, x=x_scatter, y=y_scatter, color=color_arg,
                title=f"Dispersión: {y_scatter} vs {x_scatter}",
                hover_data=cat_cols[:3] if cat_cols else None
            )
            st.plotly_chart(fig_s, use_container_width=True)

# =============== MODO CHECKBOXES (opcional) ===============
else:
    show_hist = st.checkbox("Mostrar histograma")
    show_scatter = st.checkbox("Mostrar dispersión")

    if show_hist:
        st.write(f"Histograma de **{hist_col}**")
        fig_h = px.histogram(df, x=hist_col, nbins=bins, title=f"Histograma de {hist_col}")
        st.plotly_chart(fig_h, use_container_width=True)

    if show_scatter:
        st.write(f"Dispersión **{y_scatter}** vs **{x_scatter}**")
        color_arg = None if color_scatter == "(ninguno)" else color_scatter
        fig_s = px.scatter(
            df, x=x_scatter, y=y_scatter, color=color_arg,
            title=f"Dispersión: {y_scatter} vs {x_scatter}",
            hover_data=cat_cols[:3] if cat_cols else None
        )
        st.plotly_chart(fig_s, use_container_width=True)

st.caption("Streamlit + plotly-express • Dataset: data/vehicles_us.csv")
