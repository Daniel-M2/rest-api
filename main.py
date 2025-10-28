# 1. Import package
from fastapi import FastAPI, HTTPException
import pandas as pd

# 2. Create FastAPI object
app = FastAPI()
# 3. Create some endpoints (GET)
# 3.1. endpoint main
@app.get('/')  # REQUEST MASUKKKK
def handleMain():

    # RESPONSE NYAA --> hrus dalam format JSON (dict)
    return {
        "msg":"hello world"
    }
# 3.2. endpoint get all data
# url .get ga boleh sama... hrus beda
@app.get('/data')

# klo function nya namanya sama.. ga masalah yg penting
# hrus lgsng di bawah REQUEST nya
def handleMain():
    # 1. tampilkan data dari CSV
    # tambahin library pandas
    # data nya ga boleh ada yg NULL!!!
    df = pd.read_csv('bikeshare_trips.csv').dropna()

    # 2. kasih dataframe
    # orient --> ilangin index dari df, terus compile data lgsng per row.
    # orient --> mirip hasil nya kek df.loc[0], df.loc[1]
    return df.to_dict(orient='records') # convert ke JSON


# 3.3. endpoint get specific data
# bikin url yg dinamis
@app.get('/data/{trip_id}')

def handleMain(trip_id: int):
    # menampilkan data dari csv
    # based on required trip_id

    # 1. read_csv
    df = pd.read_csv('bikeshare_trips.csv').dropna()

    # 2. Filtering Dulu & Assing ke variable
    result = df[df['trip_id'] == trip_id]

    # 3. Kasih pesan error:
    if len(result) == 0:
        # jika kosong, kaish error, pake RAISE
        raise HTTPException(status_code = 404, detail="Waduh, datanya ga ada bro!")

    # 4. Return hasil
    return result.to_dict(orient='records')