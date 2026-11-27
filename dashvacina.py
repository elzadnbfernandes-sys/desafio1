import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='DashVacina',layout='wide')

st.title('Dashboard Vacinas')

df=pd.read_csv('vacinacao_corrigido.csv')

df['date']=pd.to_datetime(df['date'])

fig1=px.line(df,x='date',y='total_vaccinations',
             color='location', title='Total de vacinações por data')
fig1.update_layout(xaxis_title='Data', yaxis_title='Total de vacinações')

filtro=df.query('location=="BRAZIL" or location =="INDIA" or location =="UNITED STATES"')
fig2=px.pie(filtro,values='people_fully_vaccinated', names ='location',title='Pessoas Totalmente Vacinadas')

filtro2=df.query('location == "ASIA" or location == "CHINA"')
fig3 = px.histogram(filtro2,x='date', y='daily_vaccinations',color='location',
                    title = 'Comparativo de pessoas diariamente vacinadas',
                    barmode="group", text_auto=True, nbins=30)

st.plotly_chart(fig1,use_container_width=True)
st.plotly_chart(fig2,use_container_width=True)
st.plotly_chart(fig3,use_container_width=True)
