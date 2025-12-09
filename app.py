import streamlit as st
import pandas as pd
import plotly.express as px
car_data = pd.read_csv(r'C:\Users\Crist\Documents\TripleTen\Sprint#7\72\proyectoSprint7\vehicles_us.csv')
st.header('Datos de anuncios de venta de coches')
hist_button = st.checkbox('Construir histograma')
if hist_button:
    st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')
    fig = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig, use_container_width=True)
Dispersion_button = st.checkbox('Construir Grafico de dispersion')
if Dispersion_button:
    st.write('Creacion de un Diagrama de dispersion para el conjunto de datos de anuncios de venta de coches')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)