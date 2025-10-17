import requests
import pandas as pd

#zapytanie o kurs walut opublikowany dzisiaj z NBP

url = "https://api.nbp.pl/api/exchangerates/tables/A/today/" 

def pobierz_kurs(x):
    response = requests.get(x)
    if response.status_code == 200:
        data = response.json()
        rates = data[0]["rates"] #lista kursów poszczególnych walut
        df = pd.DataFrame(rates)
        df['Data'] = data[0]['effectiveDate']
        df = df[['Data', 'currency', 'code', 'mid']]
        df.columns = ['Data', 'Waluta', 'Kod', 'Kurs w PLN']
        df.to_csv('Kurs_walut.csv', sep=';', index=False, mode='a', header=not pd.io.common.file_exists('kurs_walut.csv'))
        print('Dane zapisane do pliku Kurs_walut.csv')
        return df
    else: 
        print("Błąd pobierania: ", response.status_code)

def main():
    pobierz_kurs(url)
main()