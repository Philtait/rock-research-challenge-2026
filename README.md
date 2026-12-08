# Market Movers: Macroeconomic Drivers of Kenya's Listed Manufacturers

Interactive dashboard for our entry to the **Rock Research Challenge 2026** (Strathmore University).
It shows how Kenya's economy (interest rates, inflation, the shilling, fuel prices) affects the share prices
of manufacturers listed on the Nairobi Securities Exchange, and gives a 12-month investment outlook.

**Live app:** https://market-movers-rock2026.streamlit.app

## Key finding
Manufacturing shares rose by an average of **2.91% a month** while the Central Bank was cutting rates,
compared with about 0.4% a month when rates were rising or unchanged. With rates now on hold and inflation
rising, our view is **Neutral / Selective**: favour EABL and BAT, take some profit on Unga, BOC and Carbacid,
and avoid Eveready.

## Data
All data comes from [Rock Data Plus](https://www.rockdataplus.com). The app shows **summary results only**.
The raw data files are licensed and are not included in this repository.

## Analysis notebooks (Kaggle)
- [01 Manufacturing Stocks EDA](https://www.kaggle.com/code/philiptait/01-manufacturing-stocks-eda)
- [02 NSE Indices EDA](https://www.kaggle.com/code/philiptait/02-nse-indices-eda)
- [03 Macro Indicators and Sector Links](https://www.kaggle.com/code/philiptait/03-macro-indicators-and-sector-links)

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Files
- `app.py`: the Streamlit dashboard
- `requirements.txt`: Python packages
- `.github/workflows/keep-alive.yml`: visits the app every 6 hours so it stays awake

## Team Market Movers
Harsimran Gurbux (BCom) · Bravin Kariuki (BCom) · Philip Tait (BSc. Informatics and Computer Science)
Strathmore University, Year 4