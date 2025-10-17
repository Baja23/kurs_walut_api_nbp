import plotly.express as px
import streamlit as st
import pandas as pd

def wizualizacja(): #wizualizacja danych z dnia dzisiejszego
    df = pd.read_csv('Kurs_walut.csv', sep=';')
    df['Data'] = pd.to_datetime(df['Data'])
    data_dzisiejsza = df['Data'].max()
    df_dzisiaj = df[df['Data'] == data_dzisiejsza]
    fig = px.bar(df_dzisiaj, 
                 x= "Kod", 
                 y = "Kurs w PLN",
                 labels={"Kod":"Waluta"},
                 title=f"Kurs walut NBP - {data_dzisiejsza.strftime('%A, %d %B %Y')}")
    fig.update_layout(xaxis_tickangle=0)
    st.plotly_chart(fig)

def porównanie_kursów(): #porównanie kursów tej samej waluty z róznych dni
    df = pd.read_csv('Kurs_walut.csv', sep=';') 
    df['Data'] = pd.to_datetime(df['Data'])
    dostępne_waluty = sorted(df['Kod'].unique().tolist())
    waluta = st.selectbox(
        label= 'Wybierz walutę',
        options= [' '] + dostępne_waluty,
        index= 0
    )
    if waluta:
        df_waluta = df[df['Kod'] == waluta]
        fig = px.line(df_waluta, x='Data', y='Kurs w PLN',
                      labels={'Kurs w PLN': f'Kurs {waluta} w PLN'},
                      title=f'Zmiany kursu {waluta}')
        fig.update_traces(line_color="blue", marker_size=8)
        st.plotly_chart(fig)
    else:
        st.info("Wybierz walutę z listy, aby zobaczyć wykres.")
def main():
    wizualizacja()
    porównanie_kursów()

main()