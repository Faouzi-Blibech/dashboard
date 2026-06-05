import pandas as pd

df = pd.read_excel(r'dashboard_colombus-/data/fx_merged.xlsx')  

df = df.drop(columns=['EUR/GBP', 'EUR/GBP_chg%', 'TND/EUR', 'TND/EUR_chg%', 'TND/GBP', 'TND/GBP_chg%', 'TND/USD', 'TND/USD_chg%'])

df.to_csv('FullData.csv', index=False)