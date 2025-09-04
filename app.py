import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Configuracion de la pagina
st.set_page_config(page_title='Guia CXO - IA & Noticias', page_icon='', layout='wide')

# Header principal
st.title(' Guia Interactiva para CXOs')
st.subheader('Tu centro de conocimiento para liderazgo ejecutivo en la era digital')

# Menu de navegacion
tab1, tab2, tab3, tab4 = st.tabs([' Inicio', ' Temas CXO', ' Noticias IA', ' Analytics'])

with tab1:
    st.header('Dashboard Ejecutivo')
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric('Tendencias', 'IA +45%', 'Crecimiento en adopcion')
    with col2:
        st.metric('Inversion', '.5B', 'Mercado global IA')
    with col3:
        st.metric('Innovacion', '78%', 'Empresas adoptando IA')
    with col4:
        st.metric('ROI', '320%', 'Retorno promedio IA')
    
    # Grafico interactivo
    dates = pd.date_range(start='2024-01-01', end='2025-01-01', freq='M')
    ai_investment = np.random.exponential(1000, len(dates)) + 5000
    df = pd.DataFrame({'Fecha': dates, 'Inversion': ai_investment})
    fig = px.line(df, x='Fecha', y='Inversion', title='Tendencias de IA en 2024-2025')
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.header(' Temas Clave para CXOs')
    topics = ['Estrategia Digital', 'Inteligencia Artificial', 'Gestion de Datos', 'Ciberseguridad', 'Sostenibilidad']
    selected_topic = st.selectbox('Selecciona un tema:', topics)
    if selected_topic == 'Estrategia Digital':
        st.write('Transformacion digital, innovacion tecnologica y estrategias de mercado')
        st.markdown('- Transformacion digital de la empresa')
        st.markdown('- Innovacion en productos y servicios')
    elif selected_topic == 'Inteligencia Artificial':
        st.write('Implementacion de IA, machine learning y automatizacion')
        st.markdown('- Estrategias de implementacion de IA')
        st.markdown('- Machine Learning en el negocio')

with tab3:
    st.header(' Ultimas Noticias de IA')
    st.info('OpenAI lanza GPT-5 con capacidades revolucionarias')
    st.info('Microsoft integra IA en todas sus herramientas empresariales')
    st.info('Google anuncia nuevos avances en IA generativa para empresas')

with tab4:
    st.header(' Analytics y Metricas')
    industries = ['Tecnologia', 'Finanzas', 'Salud', 'Retail', 'Manufactura']
    adoption_rates = [85, 72, 68, 61, 58]
    df_industries = pd.DataFrame({'Industria': industries, 'Adopcion (%)': adoption_rates})
    fig_bar = px.bar(df_industries, x='Industria', y='Adopcion (%)', title='Adopcion de IA por Industria')
    st.plotly_chart(fig_bar, use_container_width=True)
