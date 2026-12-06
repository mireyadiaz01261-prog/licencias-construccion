import pandas as pd
import streamlit as st
import plotly.express as px

################################
# CARGA DE LOS DATOS

ruta = 'licencias.csv'
df = pd.read_csv(ruta)

################################
##### CALCULOS

total_licencias = df['Construcción'].sum()
num_departamentos = df['Cod Depar'].nunique()
num_regiones = df['Region'].nunique()

# CALCULO DE LICENCIAS POR REGION

licencias_region = df.groupby('Region')['Construcción'].sum().reset_index()
licencias_region = licencias_region.sort_values('Construcción', ascending=True)

################################
# VISUALIZACION

st.set_page_config(page_title='Licencias de construcción', layout='wide')

st.title('Licencias de construcción en Colombia')

st.caption('Datos de licencias urbanísticas reportadas entre 2018 y 2026. ¿En qué regiones se registra la mayor cantidad de licencias de construcción?')

st.caption('Fuente: Superintendencia de Notariado y Registro.')

st.caption('https://www.datos.gov.co/Justicia-y-Derecho/Licencias-Urbanisticas/psyr-i7bp')

col1, col2, col3 = st.columns(3)

with col1:
    st.metric('Licencias de construcción', total_licencias)

with col2:
    st.metric('Departamentos y Bogotá D.C.', num_departamentos)

with col3:
    st.metric('Regiones', num_regiones)

fig_region = px.bar(
    licencias_region,
    x='Construcción',
    y='Region',
    title='Licencias de construcción por región',
    labels={'Construcción': 'Cantidad de licencias', 'Region': 'Región'}
)

st.plotly_chart(fig_region, width='stretch')

# EXPLORACION DE LICENCIAS

st.subheader('Consultar licencias')

regiones = df['Region'].sort_values().unique().tolist()
region = st.selectbox('Región', ['Todas'] + regiones)

licencias = df

if region != 'Todas':
    licencias = licencias[licencias['Region'] == region]

tabla_licencias = licencias[['Departamento', 'Municipio', 'Curaduria', 'Construcción']]
tabla_licencias = tabla_licencias.sort_values('Construcción', ascending=False)
tabla_licencias.columns = ['Departamento', 'Municipio', 'Curaduría', 'Licencias de construcción']

st.dataframe(tabla_licencias, hide_index=True)