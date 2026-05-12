import pandas as pd
import json

df = pd.read_csv('data/guniverse_mission_data.csv', encoding='utf-8-sig')
with open('data/cols.json', 'w', encoding='utf-8') as f:
    json.dump(df.columns.tolist(), f, ensure_ascii=False)
