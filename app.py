# Rock Research Challenge 2026: Kenya manufacturing sector dashboard
# Team Market Movers, Strathmore University
#
# Every figure is a summary output from our three Kaggle notebooks, built on
# Rock Data Plus exports. No raw Rock Data Plus files are included in this app.
#
# Design rules (data storytelling):
#   - Each chart has a title that states the takeaway, a "how to read" note and
#     a short "what it means" explanation.
#   - Grey is context. Blue is the point we want you to see. Orange marks a
#     fall or a risk. No other colours are used.
#   - Key events (the 2023 trough, the rate cycle) are labelled on the charts.

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Kenya Manufacturing Sector Outlook",
                   page_icon="📈", layout="wide")

# ---------------------------------------------------------------------------
# COLOURS AND CHART HELPERS
# ---------------------------------------------------------------------------

ACCENT = "#257de0"       # blue: the point of the chart
RISK = "#f47230"         # orange: falls, headwinds
CONTEXT = "#9aa0a6"      # mid grey: context (readable on light and dark)
# Pale versions for heatmap cells, so dark cell text reads in both themes
HEAT_SCALE = [[0.0, "#f39a6b"], [0.5, "#eceff3"], [1.0, "#7fb2ee"]]
HEAT_TEXT = "#1f2328"


def show(fig, height=360, legend=False):
    """Apply one clean style to every chart, then draw it."""
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=20, b=10),
        showlegend=legend,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, title=None),
        hoverlabel=dict(font_size=13),
        font=dict(size=13),
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="rgba(128,128,128,0.18)", zeroline=False)
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})


def chart_title(takeaway, subtitle):
    """Action title (the takeaway) plus a plain subtitle (what is plotted)."""
    st.markdown(f"#### {takeaway}")
    st.caption(subtitle)


def chart_notes(how_to_read, meaning):
    """How to read the chart, then what it means for the investor."""
    st.caption(f"**How to read this:** {how_to_read}")
    st.markdown(f"**What it means:** {meaning}")


def year_axis(fig):
    """Treat years as labels so '2026*' is never dropped or misplaced."""
    fig.update_xaxes(type="category", title=None)
    return fig


# ---------------------------------------------------------------------------
# DATA: hard-coded summary figures from the notebook outputs
# ---------------------------------------------------------------------------

# Notebook 02: NASI year-end level and yearly change (2026* = to 29 Jun 2026)
nasi = pd.DataFrame({
    "Year": ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026*"],
    "Level": [171.20, 140.43, 166.41, 152.11, 166.46, 127.47, 92.11, 123.48, 186.58, 222.82],
    "Change %": [None, -18.0, 18.5, -8.6, 9.4, -23.4, -27.7, 34.1, 51.1, 19.4],
})

# Notebook 01: yearly price change % by stock (2026* = to 6 Nov 2026)
yearly = pd.DataFrame({
    "BAT":  [-4.6, -34.1, -24.5, 22.3, 4.2, -11.4, -7.7, 22.1, 20.7],
    "BOC":  [-29.9, -22.7, 8.6, 11.1, 1.1, 15.9, 8.2, 43.1, 45.9],
    "CARB": [-22.1, -16.0, 47.9, -9.1, 9.1, 25.0, 39.7, 40.1, 42.8],
    "CRWN": [0.0, -21.9, -39.2, -19.7, 37.2, -14.8, -7.7, 65.7, 11.9],
    "EABL": [-29.2, 15.8, -21.3, 7.0, 1.5, -31.9, 53.9, 49.9, 2.7],
    "EVRD": [-62.5, 21.1, 10.1, -18.3, -29.6, 56.5, 6.5, 19.1, -29.9],
    "FTGH": [-43.2, -8.0, -46.5, 2.4, -14.3, -3.7, -3.8, 57.0, 30.6],
    "UNGA": [25.2, -6.3, -6.5, -13.1, 15.7, -47.3, -11.0, 54.7, 58.4],
}, index=["2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026*"])

# Notebook 01: 12-month price change, 6 Nov 2025 to 6 Nov 2026
change_12m = pd.Series({"UNGA": 51.9, "BOC": 44.4, "CARB": 37.2, "BAT": 23.1,
                        "FTGH": 13.3, "EABL": 10.7, "CRWN": 2.5, "EVRD": -26.2})

# Notebook 01: share of sector traded value, last 12 months
liquidity = pd.DataFrame({
    "Ticker": ["EABL", "BAT", "CARB", "EVRD", "BOC", "CRWN", "UNGA", "FTGH"],
    "Share %": [71.12, 23.74, 2.46, 1.04, 0.70, 0.36, 0.35, 0.23],
    "Avg daily value (KES m)": [49.02, 16.43, 1.70, 0.72, 0.49, 0.25, 0.25, 0.16],
})

# Notebook 01: net foreign flow per year, KES bn (2026* = to 6 Nov)
flows = pd.DataFrame({
    "Year": ["2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026*"],
    "EABL": [-1.61, -2.09, 0.23, -0.92, -3.69, -1.64, 0.09, 0.73, -0.23, -3.14],
    "BAT":  [-0.10, 0.19, 0.25, -0.30, -0.62, -0.64, -1.14, -0.63, -0.69, -1.28],
})
flows["EABL + BAT"] = (flows["EABL"] + flows["BAT"]).round(2)

# Notebook 01 and 02: annual volatility % (daily std x sqrt 252)
volatility = pd.Series({"NASI": 15.6, "BAT": 28.4, "EABL": 31.1, "CARB": 39.6,
                        "BOC": 42.7, "CRWN": 45.3, "UNGA": 51.0, "FTGH": 61.1,
                        "EVRD": 63.4})

# Notebook 03: CBR decisions (rate after each decision, %)
cbr_decisions = {"2021-01": 7.00, "2022-05": 7.50, "2022-09": 8.25, "2022-11": 8.75,
                 "2023-04": 9.50, "2023-07": 10.50, "2023-12": 12.50, "2024-02": 13.00,
                 "2024-08": 12.75, "2024-10": 12.00, "2024-12": 11.25, "2025-02": 10.75,
                 "2025-04": 10.00, "2025-06": 9.75, "2025-08": 9.50, "2025-10": 9.25,
                 "2025-12": 9.00, "2026-02": 8.75}
months = pd.period_range("2021-01", "2026-10", freq="M")
cbr = pd.Series(cbr_decisions)
cbr.index = pd.PeriodIndex(cbr.index, freq="M")
cbr = cbr.reindex(months).ffill()
cbr.index = cbr.index.to_timestamp()

# Notebook 03: PMI by year
pmi = pd.DataFrame({
    "Year": [str(y) for y in range(2015, 2026)] + ["2026*"],
    "Average": [54.19, 53.51, 46.61, 54.31, 52.59, 48.30, 50.82, 49.20, 48.07, 49.60, 51.02, 49.81],
    "Months below 50": [0, 0, 8, 0, 1, 6, 1, 6, 10, 5, 4, 4],
    "Months": [12] * 11 + [9],
})

# Notebook 03: latest macro readings, Jun to Sep 2026
latest = pd.DataFrame({
    "Month": ["Jun 2026", "Jul 2026", "Aug 2026", "Sep 2026"],
    "Inflation %": [6.4, 6.5, 6.6, 6.8],
    "91-day T-bill %": [8.83, 8.78, 8.77, 8.78],
    "Real T-bill rate %": [2.43, 2.28, 2.17, 1.98],
    "Credit growth %": [10.6, 10.2, 10.3, 10.6],
    "PMI": [50.0, 51.3, 49.7, 51.3],
    "USD/KES": [129.66, 129.36, 129.24, 129.79],
    "Kerosene KES/litre": [191.38, 191.38, 191.38, 191.38],
}).set_index("Month")

# Notebook 03: total public debt growth per year % (data end Apr 2025)
debt_growth = pd.Series({"2019": 14.7, "2020": 20.4, "2021": 12.7, "2022": 8.9,
                         "2023": 24.7, "2024": -1.9})

# Notebook 03: average monthly return % by CBR regime (6-month CBR change)
regimes = pd.DataFrame({
    "Regime": ["Cutting", "Hiking", "Hold"],
    "Sector": [2.91, 0.45, 0.39],
    "EABL": [2.64, 0.70, -1.90],
    "BAT": [2.15, -0.63, -0.45],
    "Months": [24, 27, 13],
    "Sector, compounded per year %": [41.0, 5.6, 4.8],
})

# Notebook 03: PMI regime, average monthly return %
pmi_regimes = pd.DataFrame({
    "PMI regime": ["PMI 50 or above", "PMI below 50"],
    "Sector": [0.14, 1.20], "EABL": [0.74, -0.01], "BAT": [0.67, -1.37],
    "Months": [69, 43],
})

# Notebook 03: correlation of sector monthly return with each macro series
corr = pd.DataFrame({
    "Same month": [-0.16, -0.14, 0.02, -0.06, -0.02, -0.13, -0.02],
    "3 months later": [-0.02, -0.15, 0.07, -0.07, -0.07, 0.05, -0.01],
    "6 months later": [-0.21, -0.28, 0.09, -0.04, -0.11, 0.02, 0.02],
}, index=["CBR change", "Credit growth", "91-day T-bill", "Inflation",
          "PMI", "USD/KES change", "Kerosene change"])

# ---------------------------------------------------------------------------
# HEADER AND SIDEBAR
# ---------------------------------------------------------------------------

st.title("How Macroeconomic Conditions Drive Kenya's Listed Manufacturers")
st.caption("A 12-month investment outlook (Dec 2026 to Dec 2027) · Team Market Movers · "
           "Rock Research Challenge 2026 · Strathmore University · Data: Rock Data Plus")

with st.sidebar:
    st.header("About this dashboard")
    st.markdown(
        "Read the tabs from left to right. Each one answers one question:\n\n"
        "1. **Overview**: what did we find?\n"
        "2. **Data & Process**: where did the numbers come from?\n"
        "3. **Market**: how have the stocks performed?\n"
        "4. **Macro**: what happened in the economy?\n"
        "5. **Evidence**: how are the two linked?\n"
        "6. **Outlook**: what should an investor do now?")
    st.divider()
    st.markdown(
        "**Kaggle notebooks**\n"
        "- [01 Manufacturing Stocks EDA](https://www.kaggle.com/code/philiptait/01-manufacturing-stocks-eda)\n"
        "- [02 NSE Indices EDA](https://www.kaggle.com/code/philiptait/02-nse-indices-eda)\n"
        "- [03 Macro Indicators and Sector Links](https://www.kaggle.com/code/philiptait/03-macro-indicators-and-sector-links)\n\n"
        "**Code**\n"
        "- [GitHub repository](https://github.com/Philtait/rock-research-challenge-2026)")
    st.divider()
    st.caption("Colour key: **blue** = the point of the chart, **orange** = a fall or a "
               "risk, **grey** = context.")
    st.caption("2026* = part year. Stock data run to 6 Nov 2026; index data to 29 Jun 2026. "
               "Returns are price only (no dividends). The raw Rock Data Plus files are "
               "licensed and are not published here.")

tabs = st.tabs(["Overview", "Data & Process", "Market", "Macro",
                "Evidence", "Outlook & Recommendations"])

# ---------------------------------------------------------------------------
# TAB 1: OVERVIEW
# ---------------------------------------------------------------------------
with tabs[0]:
    st.header("1. Executive summary")
    st.info("**Our 12-month view: Neutral / Selective.** Interest rates are the clearest "
            "driver of manufacturing share prices. The rate cuts that powered the 2024 to "
            "2026 rally have stopped, and inflation and fuel costs are rising. We favour the "
            "liquid leaders, **EABL** and **BAT**, and would take profits in small caps.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avg monthly sector return, rate-cut months", "+2.91%",
              "vs +0.39% on hold", delta_color="off", delta_arrow="off", border=True)
    c2.metric("Central Bank Rate", "8.75%", "unchanged since Feb 2026",
              delta_color="off", delta_arrow="off", border=True)
    c3.metric("Inflation, Sep 2026", "6.8%", "+2.4 pts since Mar 2026",
              delta_color="inverse", border=True)
    c4.metric("EABL + BAT share of trading", "95%", "last 12 months",
              delta_color="off", delta_arrow="off", border=True)

    st.subheader("The story in three acts")
    a1, a2, a3 = st.columns(3)
    with a1:
        st.markdown("##### 1. 2022 to 2023: the squeeze")
        st.write("The CBR rose from 7% to 13%, the shilling fell to 161 per dollar and "
                 "kerosene hit KES 205. The PMI was below 50 in 10 of 12 months of 2023. "
                 "The NASI fell 23% and then 28%, bottoming in November 2023.")
    with a2:
        st.markdown("##### 2. 2024 to 2025: the recovery")
        st.write("The CBK cut rates 10 times to 8.75%, the shilling settled near 129.9 and "
                 "private credit began to recover from its January 2025 low of -2.9%. The NASI rose 34% in 2024 and 51% in "
                 "2025.")
    with a3:
        st.markdown("##### 3. 2026: tailwinds fading")
        st.write("Rates have been on hold since February, inflation rose from 4.4% to 6.8%, "
                 "kerosene jumped 25% in June and the PMI hovers around 50. Hold months have "
                 "historically delivered much weaker returns.")

    st.subheader("Team Market Movers")
    st.dataframe(pd.DataFrame({
        "Name": ["Harsimran Gurbux", "Bravin Kariuki", "Philip Tait"],
        "Admission no.": ["153369", "150755", "166384"],
        "Course": ["Bachelor of Commerce (BCom)", "Bachelor of Commerce (BCom)",
                   "BSc. Informatics and Computer Science (BICS)"],
        "Year": ["Year 4", "Year 4", "Year 4"],
        "Email": ["harsimran.gurbux@strathmore.edu", "bravin.kariuki@strathmore.edu",
                  "philip.tait@strathmore.edu"],
    }), hide_index=True, width="stretch")

    st.header("2. Introduction and objective")
    st.write(
        "A share price reflects investors' expectations of a company's future profits. "
        "Manufacturers' profits depend on borrowing costs, input prices, consumer demand and "
        "the exchange rate, so macroeconomic conditions should influence their share prices. "
        "This study aims to:\n"
        "1. describe how the sector and the economy have moved since 2017;\n"
        "2. measure how closely the two are linked;\n"
        "3. form a 12-month investment outlook (December 2026 to December 2027).")

# ---------------------------------------------------------------------------
# TAB 2: DATA & PROCESS
# ---------------------------------------------------------------------------
with tabs[1]:
    st.header("3. Companies reviewed")
    st.dataframe(pd.DataFrame({
        "Company": ["East African Breweries", "British American Tobacco Kenya", "Unga Group",
                    "BOC Kenya", "Carbacid Investments", "Crown Paints", "Flame Tree Group",
                    "Eveready East Africa", "Mumias Sugar"],
        "Ticker": ["EABL", "BAT", "UNGA", "BOC", "CARB", "CRWN", "FTGH", "EVRD", "MSC"],
        "Main products": ["Beer and spirits", "Cigarettes and nicotine products",
                          "Flour and animal feed", "Industrial and medical gases",
                          "Carbon dioxide", "Paints and coatings",
                          "Plastics, cosmetics and food", "Batteries and consumer goods",
                          "Sugar (suspended, so excluded from returns)"],
    }), hide_index=True, width="stretch")

    st.header("4. Data and methodology")
    st.subheader("4.1 Data acquisition")
    st.write(
        "The team registered on **Rock Data Plus**, the challenge's official data platform. "
        "In the **Stock Market dashboard**, we selected the manufacturing securities and the "
        "NSE indices, chose the data types (stock prices, trading volumes and net foreign "
        "flows) and the full time period, then exported the results from Data View as CSV. "
        "Each **macroeconomic module** (Central Bank Rate, private sector credit, Treasury "
        "bills, inflation, PMI, exchange rates, fuel prices and public debt) was exported with "
        "the year filter set to *All Years*. The **10 CSV files** were kept in a private Kaggle "
        "dataset, because each file carries a Rock Data Plus licence stamp. Rock Data Plus "
        "compiles its figures from the NSE, the Central Bank of Kenya (CBK), KNBS, Stanbic "
        "Bank and EPRA.")

    st.subheader("4.2 Tools")
    st.write(
        "- **Rock Data Plus**: data source and CSV export\n"
        "- **Kaggle Notebooks** with **Python 3**: **pandas** (loading, cleaning, "
        "transforming), **NumPy** (calculations), **Matplotlib** (charts)\n"
        "- **Streamlit** and **Plotly**: this interactive dashboard\n"
        "- **GitHub** and **Streamlit Community Cloud**: version control and hosting\n"
        "- **Microsoft Word**: the final challenge report")

    st.subheader("4.3 Datasets, data quality and cleaning")
    st.dataframe(pd.DataFrame({
        "Dataset": ["Manufacturing stocks", "NSE indices", "Central Bank Rate",
                    "Private credit growth", "Treasury bills", "Inflation", "PMI",
                    "USD/KES", "Fuel", "Public debt"],
        "Rows × cols": ["30,202 × 6", "16,145 × 6", "70 × 3", "69 × 3", "1,819 × 3",
                        "131 × 3", "141 × 3", "1,000 × 3", "177 × 3", "604 × 3"],
        "Period and frequency": ["Daily, Jun 2017 to Nov 2026", "Daily, Jan 2017 to Jun 2026",
                                 "Monthly, Jan 2021 to Oct 2026", "Monthly, Jan 2021 to Sep 2026",
                                 "Weekly, Jan 2015 to Oct 2026", "Monthly, Nov 2015 to Sep 2026",
                                 "Monthly, Jan 2015 to Sep 2026", "Daily, May 2023 to Oct 2026",
                                 "Monthly, Jan 2012 to Sep 2026", "Monthly, Sep 1999 to Apr 2025"],
        "Contents": ["Date, Security, Price, Volume, Net Foreign Flow, Change %",
                     "NASI, NSE 20, NSE 25 index levels",
                     "CBK policy rate (%)", "Yearly growth in bank lending (%)",
                     "91, 182 and 364-day auction rates (%)", "Headline inflation (%)",
                     "Stanbic PMI (50 = no change)", "Shillings per US dollar",
                     "Kerosene pump price (KES/litre)", "Domestic and external debt (KES)"],
        "Quality issues and handling": [
            "Unquoted commas in flows: rows rebuilt by hand; non-price rows dropped; 20 bad prices corrected; non-trading days ('-') dropped",
            "2,225 bond turnover rows removed; 6,960 duplicate rows removed; 3 bad values corrected",
            "Clean; range 7.00% to 13.00%, mean 9.34%",
            "Clean; range -2.9% to 14.2%, mean 7.91%",
            "Clean; no rates outside 1% to 30%; 91-day rate used, last auction of each month",
            "Clean; range 2.7% to 11.7%, median 5.72%",
            "Clean; range 34.4 to 59.1, mean 50.69",
            "Clean; 1,000-row export cap limits history; month-end rate used",
            "Clean; only kerosene available (energy-cost proxy)",
            "Clean; ends Apr 2025, so used descriptively only"],
    }), hide_index=True, width="stretch")
    st.write(
        "The *Source* licence column was dropped from every file. Gaps in coverage are "
        "reported as limitations rather than filled with estimates. A stock price was treated "
        "as an error if it was zero, more than five times or less than one-fifth of the "
        "stock's median, or more than 30% away from its 5-day rolling median. Each error was "
        "replaced with the previous valid price.")

    st.subheader("4.4 Analysis workflow")
    st.write(
        "Each dataset went through the same exploratory data analysis (EDA):\n"
        "1. **Structure**: rows, columns, names and data types\n"
        "2. **Type conversion**: text such as 'KES 554.00' or '7.00%' to numbers; dates parsed\n"
        "3. **Data quality**: missing values, duplicates and impossible values\n"
        "4. **Coverage**: start and end dates, frequency, rows per year, longest gap\n"
        "5. **Descriptive statistics**: minimum, maximum, mean, median, mode and range\n"
        "6. **Visualisation** and **written findings**\n\n"
        "We then built an **equal-weighted monthly index of eight manufacturers** "
        "(July 2017 = 100) and merged it with the macroeconomic series. Two tests measured "
        "the links: **lagged correlation** (0, 3 and 6 months) and **regime analysis**, which "
        "labels each month as cutting, hiking or holding from the six-month change in the CBR "
        "and compares average returns across the three groups.")

    st.subheader("Examples of corrected values")
    st.dataframe(pd.DataFrame({
        "Series": ["Carbacid", "B.O.C", "Flame Tree", "Eveready", "NSE 20", "NSE 25"],
        "Date": ["21 Jun 2017", "21 Jun 2017", "4 Feb 2021", "6 Jul 2026",
                 "24 Jul 2018", "8 May 2024"],
        "Value in file": ["17,121,500.00", "2,217.11", "136.00", "24.35",
                          "4,466.52", "27,773.87"],
        "Replaced with": ["13.60", "93.00", "1.36", "1.10", "3,318.72", "2,748.00"],
    }), hide_index=True, width="stretch")
    st.caption("A Carbacid price of KES 17.1 million on a KES 13 stock is clearly a typing "
               "error. Left in, one value like this would distort every return and average.")

# ---------------------------------------------------------------------------
# TAB 3: MARKET
# ---------------------------------------------------------------------------
with tabs[2]:
    st.header("6.1 Market findings")
    st.write("This tab answers: **how have the market and the manufacturers performed, and "
             "who is doing the buying?**")

    # --- Chart 1: NASI yearly change -------------------------------------
    chart_title("Two bad years, then the market more than doubled",
                "NASI (NSE All Share Index) change per calendar year, %. 2026* = to 29 Jun 2026.")
    nasi_chg = nasi.dropna(subset=["Change %"])
    colours = [RISK if y in ("2022", "2023") else ACCENT if y in ("2024", "2025", "2026*")
               else CONTEXT for y in nasi_chg["Year"]]
    fig = go.Figure(go.Bar(
        x=nasi_chg["Year"], y=nasi_chg["Change %"], marker_color=colours,
        text=[f"{v:+.1f}%" for v in nasi_chg["Change %"]], textposition="outside",
        cliponaxis=False, hovertemplate="%{x}: %{y:+.1f}%<extra></extra>"))
    fig.add_hline(y=0, line_color=CONTEXT, line_width=1)
    fig.add_annotation(x=5, y=-27.7,  # 5 = position of 2023 on the axis
                       yshift=-28, showarrow=False,
                       text="Rates at 13%, shilling at 161")
    fig.add_annotation(x=7, y=51.1,  # 7 = position of 2025
                       yshift=28, showarrow=False,
                       text="Rate cuts under way")
    fig.update_yaxes(title="% change", range=[-45, 70])
    show(year_axis(fig))
    chart_notes(
        "Each bar is one year's change in the whole market. Orange bars are the 2022 to "
        "2023 sell-off; blue bars are the recovery.",
        "The market fell 23.4% in 2022 and 27.7% in 2023, then rose 34.1%, 51.1% and 19.4%. "
        "It bottomed at 85.54 on 7 Nov 2023 and reached 222.82 on 29 Jun 2026, 160.5% above "
        "the low. The manufacturers followed the same U-shape.")

    st.divider()

    # --- Chart 2: 12-month change -----------------------------------------
    left, right = st.columns(2)
    with left:
        chart_title("Small caps led the last year; EABL and BAT lagged",
                    "Share price change over 12 months, 6 Nov 2025 to 6 Nov 2026, %.")
        s = change_12m.sort_values()
        colours = [RISK if v < 0 else ACCENT if t in ("EABL", "BAT") else CONTEXT
                   for t, v in s.items()]
        fig = go.Figure(go.Bar(
            x=s.values, y=s.index, orientation="h", marker_color=colours,
            text=[f"{v:+.1f}%" for v in s.values], textposition="outside", cliponaxis=False,
            hovertemplate="%{y}: %{x:+.1f}%<extra></extra>"))
        fig.add_vline(x=0, line_color=CONTEXT, line_width=1)
        fig.update_xaxes(title="% change", range=[-40, 65])
        show(fig, height=340)
        chart_notes(
            "Longer bars mean bigger gains. Blue marks our two preferred stocks; orange is "
            "the only faller.",
            "Unga (+51.9%), BOC (+44.4%) and Carbacid (+37.2%) have already run hard. EABL "
            "(+10.7%) and BAT (+23.1%) rose less, which leaves more room if conditions hold.")

    # --- Chart 3: liquidity ---------------------------------------------------
    with right:
        chart_title("Two stocks account for 95% of all trading",
                    "Share of the sector's traded value over the last 12 months, %.")
        liq = liquidity.sort_values("Share %")
        colours = [ACCENT if t in ("EABL", "BAT") else CONTEXT for t in liq["Ticker"]]
        fig = go.Figure(go.Bar(
            x=liq["Share %"], y=liq["Ticker"], orientation="h", marker_color=colours,
            text=[f"{v:.1f}%" for v in liq["Share %"]], textposition="outside",
            cliponaxis=False, customdata=liq["Avg daily value (KES m)"],
            hovertemplate="%{y}: %{x:.1f}% of value<br>Avg KES %{customdata:.2f}m a day"
                          "<extra></extra>"))
        fig.update_xaxes(title="% of traded value", range=[0, 85])
        show(fig, height=340)
        chart_notes(
            "Each bar is one stock's share of all money traded in the sector. Hover to see "
            "the average value traded per day.",
            "EABL (71%, about KES 49m a day) and BAT (24%, about KES 16m a day) are the only "
            "stocks a large investor can buy or sell easily. The others trade under KES 2m a "
            "day, so a few trades can move their prices sharply.")

    st.divider()

    # --- Chart 4: heatmap of yearly change -------------------------------------
    chart_title("Most stocks fell in 2023, and every stock rallied in 2025",
                "Yearly share price change by stock, %. 2026* = to 6 Nov 2026.")
    heat = yearly.T
    fig = go.Figure(go.Heatmap(
        z=heat.values, x=list(heat.columns), y=list(heat.index),
        colorscale=HEAT_SCALE, zmin=-60, zmax=60, xgap=2, ygap=2,
        text=[[f"{v:+.0f}" for v in row] for row in heat.values],
        texttemplate="%{text}", textfont=dict(color=HEAT_TEXT, size=13),
        hovertemplate="%{y}, %{x}: %{z:+.1f}%<extra></extra>",
        colorbar=dict(title="%", thickness=12)))
    fig.update_yaxes(autorange="reversed", showgrid=False)
    show(year_axis(fig), height=360)
    chart_notes(
        "Rows are stocks, columns are years. Blue cells are gains, orange cells are losses; "
        "the stronger the colour, the bigger the move.",
        "Colours tend to run down whole columns: in 2025 all eight stocks rose. Stocks rise "
        "and fall together, which points to a common, economy-wide driver rather than "
        "company news. The Evidence tab tests this.")

    st.divider()

    # --- Chart 5: foreign flows ------------------------------------------------
    left, right = st.columns(2)
    with left:
        chart_title("Foreign investors kept selling; local investors drove the rally",
                    "Net foreign flow into EABL and BAT combined, KES bn per year. "
                    "Below zero = foreigners sold more than they bought.")
        colours = [RISK if v < 0 else ACCENT for v in flows["EABL + BAT"]]
        fig = go.Figure(go.Bar(
            x=flows["Year"], y=flows["EABL + BAT"], marker_color=colours,
            text=[f"{v:+.1f}" for v in flows["EABL + BAT"]], textposition="outside",
            cliponaxis=False, customdata=flows[["EABL", "BAT"]].values,
            hovertemplate="%{x}: %{y:+.2f}bn<br>EABL %{customdata[0]:+.2f}bn, "
                          "BAT %{customdata[1]:+.2f}bn<extra></extra>"))
        fig.add_hline(y=0, line_color=CONTEXT, line_width=1)
        fig.update_yaxes(title="KES bn", range=[-5.5, 1.8])
        show(year_axis(fig), height=340)
        chart_notes(
            "Orange bars are net foreign selling. Hover to split the total into EABL and BAT.",
            "Foreigners sold about KES 3.1bn of EABL and KES 1.3bn of BAT in 2026, and have "
            "sold BAT every year since 2020. Prices still rose, so the rally rests on local "
            "buyers. A return of foreign buying would be an upside risk.")

    # --- Chart 6: volatility ---------------------------------------------------
    with right:
        chart_title("Single stocks swing two to four times more than the market",
                    "Annual volatility (standard deviation of daily returns × √252), %.")
        v = volatility.sort_values()
        colours = [CONTEXT if t == "NASI" else ACCENT if t in ("EABL", "BAT") else RISK
                   for t in v.index]
        fig = go.Figure(go.Bar(
            x=v.values, y=v.index, orientation="h", marker_color=colours,
            text=[f"{x:.0f}%" for x in v.values], textposition="outside", cliponaxis=False,
            hovertemplate="%{y}: %{x:.1f}%<extra></extra>"))
        fig.update_xaxes(title="Annual volatility, %", range=[0, 75])
        show(fig, height=340)
        chart_notes(
            "Longer bars mean bumpier prices. Grey is the whole market (NASI) for comparison.",
            "EABL (31%) and BAT (28%) are the steadiest manufacturers. Small caps swing 40% "
            "to 63% a year, so position sizes in them should be small.")

# ---------------------------------------------------------------------------
# TAB 4: MACRO
# ---------------------------------------------------------------------------
with tabs[3]:
    st.header("5. How the macroeconomy affects manufacturers")
    st.write(
        "- **Interest rates**: higher rates raise borrowing costs, reduce consumer spending, "
        "and make government securities more attractive than shares.\n"
        "- **Inflation**: reduces household purchasing power and raises production costs.\n"
        "- **Exchange rate**: manufacturers import machinery, packaging and raw materials, "
        "so a weaker shilling raises their costs.\n"
        "- **Fuel**: energy is a major cost in production and distribution.\n"
        "- **PMI and credit**: both indicate overall business activity and demand.")

    st.header("6.2 Macroeconomic findings")

    # --- Chart 7: CBR cycle ------------------------------------------------------
    chart_title("A full rate cycle: seven rises to 13%, ten cuts to 8.75%, now on hold",
                "Central Bank Rate, %, monthly, Jan 2021 to Oct 2026.")
    fig = go.Figure(go.Scatter(
        x=cbr.index, y=cbr.values, mode="lines", line=dict(color=ACCENT, width=3, shape="hv"),
        hovertemplate="%{x|%b %Y}: %{y:.2f}%<extra></extra>"))
    phases = [("2022-05-01", "2024-02-01", RISK, "Hiking"),
              ("2024-08-01", "2026-02-01", ACCENT, "Cutting"),
              ("2026-02-01", "2026-10-31", CONTEXT, "Hold")]
    for start, end, colour, label in phases:
        fig.add_vrect(x0=start, x1=end, fillcolor=colour, opacity=0.12, line_width=0,
                      annotation_text=label, annotation_position="top left")
    fig.add_annotation(x="2024-02-01", y=13.0, text="Peak 13.00% (Feb 2024)",
                       showarrow=True, arrowhead=0, ax=-80, ay=-10)
    fig.add_annotation(x="2026-06-01", y=8.75, text="8.75%", showarrow=False, yshift=14)
    fig.update_yaxes(title="%", range=[6, 14.5])
    fig.update_xaxes(title=None)
    show(fig, height=380)
    chart_notes(
        "The line is the CBK's policy rate. Shaded bands mark when the rate was rising "
        "(orange), falling (blue) and unchanged (grey).",
        "The tightening from May 2022 to Feb 2024 matches the market's sell-off, and the 10 "
        "cuts from Aug 2024 match the rally. Since Feb 2026 the rate has not moved, so this "
        "tailwind has stopped.")

    st.divider()

    left, right = st.columns(2)
    # --- Chart 8: PMI ------------------------------------------------------------
    with left:
        chart_title("Business conditions shrank most in 2023",
                    "Stanbic PMI, yearly average. Dashed line = 50; above it, conditions are improving.")
        colours = [RISK if v < 50 else CONTEXT for v in pmi["Average"]]
        fig = go.Figure(go.Bar(
            x=pmi["Year"], y=pmi["Average"], marker_color=colours,
            text=[f"{v:.1f}" for v in pmi["Average"]], textposition="outside",
            cliponaxis=False,
            customdata=pmi[["Months below 50", "Months"]].values,
            hovertemplate="%{x}: average %{y:.1f}<br>%{customdata[0]} of %{customdata[1]} "
                          "months below 50<extra></extra>"))
        fig.add_hline(y=50, line_dash="dash", line_color=CONTEXT)
        fig.update_yaxes(title="PMI", range=[42, 57])
        show(year_axis(fig), height=340)
        chart_notes(
            "Orange bars are years when business conditions, on average, got worse. Hover "
            "to see how many months were below 50.",
            "2023 was the weakest year since 2017 (average 48.1, with 10 of 12 months below "
            "50). 2026 so far averages 49.8, with 4 of 9 months below 50, so demand is flat "
            "rather than growing.")

    # --- Chart 9: Public debt ----------------------------------------------------
    with right:
        chart_title("Public debt jumped 24.7% in 2023, then fell slightly in 2024",
                    "Growth in total public debt (domestic + external), % per year.")
        colours = [RISK if y == "2023" else CONTEXT for y in debt_growth.index]
        fig = go.Figure(go.Bar(
            x=list(debt_growth.index), y=debt_growth.values, marker_color=colours,
            text=[f"{v:+.1f}%" for v in debt_growth.values], textposition="outside",
            cliponaxis=False, hovertemplate="%{x}: %{y:+.1f}%<extra></extra>"))
        fig.add_hline(y=0, line_color=CONTEXT, line_width=1)
        fig.update_yaxes(title="% growth", range=[-6, 30])
        show(year_axis(fig), height=340)
        chart_notes(
            "Each bar is one year's growth in what the government owes.",
            "Debt reached KES 11.49 trillion in Apr 2025, 54% of it domestic. Heavy domestic "
            "borrowing competes with businesses for bank credit. The data end in Apr 2025, so "
            "we use debt as background only.")

    st.divider()

    # --- Latest readings as a scorecard -----------------------------------------
    chart_title("In 2026 the supports are fading: inflation, T-bills and fuel are rising",
                "Latest readings from Rock Data Plus.")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Inflation, Sep", "6.8%", "+0.4 pts since Jun", delta_color="inverse", border=True)
    m2.metric("Real 91-day T-bill rate, Sep", "1.98%", "-0.45 pts since Jun",
              delta_color="off", delta_arrow="off", border=True)
    m3.metric("Kerosene, Jun to Sep", "KES 191.38", "+25.3% in Jun", delta_color="inverse",
              border=True)
    m4.metric("PMI, Sep", "51.3", "+1.3 since Jun", border=True)
    m5, m6, m7, m8 = st.columns(4)
    m5.metric("CBR, Oct", "8.75%", "on hold since Feb", delta_color="off", delta_arrow="off", border=True)
    m6.metric("91-day T-bill, Sep", "8.78%", "up from 7.5% in Apr", delta_color="inverse",
              border=True)
    m7.metric("Private credit growth, Sep", "10.6%", "from -2.9% in Jan 2025", border=True)
    m8.metric("USD/KES, Sep", "129.79", "stable since mid-2024",
              delta_color="off", delta_arrow="off", border=True)
    st.caption("**How to read this:** green means the change helps manufacturers and red "
               "means it hurts; grey is neutral. Inflation, T-bills and fuel show red when "
               "they rise, because higher costs and rates hurt.")
    st.markdown(
        "**What it means:** inflation rose from 4.4% (March) to 6.8% (September), close to "
        "the CBK's 7.5% ceiling. The real T-bill rate fell from about 3.3% to 2.0%. Kerosene "
        "rose 25.3% in June after peaking at KES 205.06 in Oct 2023. Credit and the shilling "
        "are still supportive, but further rate cuts look unlikely while inflation rises.")
    with st.expander("Show the monthly figures (Jun to Sep 2026)"):
        st.dataframe(latest, width="stretch")

# ---------------------------------------------------------------------------
# TAB 5: EVIDENCE
# ---------------------------------------------------------------------------
with tabs[4]:
    st.header("6.3 Evidence of the macro–market link")
    st.write("This tab answers: **which macro conditions actually move manufacturing share "
             "prices?** We tested every series two ways: average returns in each interest "
             "rate regime, and correlations at different time lags.")

    # --- Chart 10: regimes ------------------------------------------------------
    chart_title("Manufacturers gained about seven times more per month when rates were being cut",
                "Average monthly share price return of an equal-weighted index of 8 "
                "manufacturers, by CBR regime, 2021 to 2026, %.")
    colours = [ACCENT if r == "Cutting" else CONTEXT for r in regimes["Regime"]]
    labels = [f"{s:+.2f}% a month<br>≈ {y:+.1f}% a year · {m} months"
              for s, y, m in zip(regimes["Sector"], regimes["Sector, compounded per year %"],
                                 regimes["Months"])]
    fig = go.Figure(go.Bar(
        x=regimes["Regime"], y=regimes["Sector"], marker_color=colours, text=labels,
        textposition="outside", cliponaxis=False,
        hovertemplate="%{x}: %{y:+.2f}% a month<extra></extra>"))
    fig.add_hline(y=0, line_color=CONTEXT, line_width=1)
    fig.add_annotation(x="Hold", y=0.39, yshift=62, showarrow=False,
                       text="<b>We are here now</b>")
    fig.update_yaxes(title="Avg monthly return, %", range=[0, 3.9])
    fig.update_xaxes(title=None)
    show(fig, height=380)
    chart_notes(
        "Each month from 2021 is labelled by what the CBR did over the previous six months: "
        "cutting, hiking or on hold. Bars show the sector's average return in those months.",
        "Cutting months averaged +2.91% (about +41% a year), against +0.45% when hiking and "
        "+0.39% on hold. The CBR has been on hold since Feb 2026, the regime with the weakest "
        "returns, and EABL averaged -1.90% a month in hold months.")
    with st.expander("Show EABL and BAT by regime"):
        st.dataframe(regimes.set_index("Regime"), width="stretch")

    st.divider()

    # --- Chart 11: correlation heatmap -------------------------------------------
    chart_title("Rate changes act with a delay of about six months; most other links are weak",
                "Correlation between each macro series and the sector's monthly return, "
                "same month and 3 or 6 months later. * = stronger than ±0.2 (beyond noise).")
    text = [[f"{v:+.2f}{' *' if abs(v) > 0.2 else ''}" for v in row] for row in corr.values]
    fig = go.Figure(go.Heatmap(
        z=corr.values, x=list(corr.columns), y=list(corr.index),
        colorscale=HEAT_SCALE, zmin=-0.3, zmax=0.3, xgap=2, ygap=2,
        text=text, texttemplate="%{text}", textfont=dict(color=HEAT_TEXT, size=14),
        hovertemplate="%{y}, %{x}: r = %{z:+.2f}<extra></extra>",
        colorbar=dict(title="r", thickness=12)))
    fig.update_yaxes(autorange="reversed", showgrid=False)
    fig.update_xaxes(side="top", showgrid=False)
    show(fig, height=380)
    chart_notes(
        "Correlation runs from -1 to +1; 0 means no link. With about 100 months of data, "
        "only values beyond ±0.2 stand out from random noise. Orange cells are negative "
        "links, blue cells positive.",
        "A rise in the CBR is followed by weaker returns six months later (-0.21). Credit "
        "growth shows -0.28 at six months, which runs against intuition, so we treat it as "
        "inconclusive. All other values lie between -0.16 and +0.09: macro conditions set "
        "the direction over months and years, not each month's move.")

    st.divider()

    # --- PMI regime ---------------------------------------------------------------
    chart_title("Weak demand hurts BAT most; the PMI is not a reliable signal for the "
                "whole sector",
                "Average monthly return, %, when the PMI was 50 or above versus below 50.")
    pmi_long = pmi_regimes.melt(id_vars="PMI regime", value_vars=["Sector", "EABL", "BAT"],
                                var_name="Series", value_name="Return %")
    fig = px.bar(pmi_long, x="Series", y="Return %", color="PMI regime", barmode="group",
                 text="Return %", color_discrete_map={"PMI 50 or above": CONTEXT,
                                                      "PMI below 50": RISK})
    fig.update_traces(texttemplate="%{text:+.2f}%", textposition="outside", cliponaxis=False)
    fig.add_hline(y=0, line_color=CONTEXT, line_width=1)
    fig.update_yaxes(title="Avg monthly return, %", range=[-1.9, 1.7])
    fig.update_xaxes(title=None)
    show(fig, height=360, legend=True)
    chart_notes(
        "For each series, the grey bar is months when business conditions improved and the "
        "orange bar is months when they worsened.",
        "BAT averaged -1.37% a month when the PMI was below 50, against +0.67% above it. "
        "The sector as a whole did better in weak-PMI months (+1.20% against +0.14%), so the "
        "PMI alone does not predict the sector. These results show association, not cause "
        "and effect.")

# ---------------------------------------------------------------------------
# TAB 6: OUTLOOK & RECOMMENDATIONS
# ---------------------------------------------------------------------------
with tabs[5]:
    st.header("7. 12-month outlook (December 2026 to December 2027)")
    st.info("**View: Neutral / Selective.** The conditions behind the 2024 to 2026 rally have "
            "largely run their course, and rising inflation and fuel costs make further rate "
            "cuts unlikely in the near term.")

    st.subheader("Macro scorecard")
    st.dataframe(pd.DataFrame({
        "Driver": ["Central Bank Rate", "Inflation", "91-day T-bill", "Kerosene",
                   "PMI", "Private credit", "USD/KES"],
        "Latest": ["8.75%, on hold", "6.8%, rising", "8.78%, up from 7.5%",
                   "KES 191.38, +25.3% in Jun", "51.3, around 50",
                   "10.6% growth", "129.79, stable"],
        "Effect on manufacturers": ["Neutral: cuts have stopped",
                                    "Headwind: costs up, spending squeezed",
                                    "Headwind: bonds compete with shares",
                                    "Headwind: energy and transport costs",
                                    "Neutral: flat demand",
                                    "Support: lending has recovered",
                                    "Support: stable import costs"],
    }), hide_index=True, width="stretch")
    st.caption("Three headwinds, two neutral and two supports: a balanced picture, which is "
               "why our call is Neutral rather than Overweight.")

    st.subheader("Scenarios")
    st.dataframe(pd.DataFrame({
        "Scenario": ["Base (most likely)", "Upside", "Downside"],
        "Conditions": ["CBR held at 8.75%, PMI around 50, shilling stable",
                       "Inflation eases and rate cuts resume",
                       "Inflation above 7.5%, CBR raised, fuel rises again"],
        "Implication": ["Modest returns, in line with the +0.39% monthly average when rates "
                        "were unchanged",
                        "Returns approach the +2.91% monthly average seen during cuts",
                        "Share prices weaken about six months after a rise"],
    }), hide_index=True, width="stretch")
    st.caption("The scenarios are the team's judgement, based on the historical patterns "
               "in the Evidence tab.")

    st.header("8. Recommendations")
    st.dataframe(pd.DataFrame({
        "Stock": ["EABL", "BAT Kenya", "Unga, BOC, Carbacid", "Crown Paints, Flame Tree",
                  "Eveready"],
        "12-month change": ["+10.7%", "+23.1%", "+37% to +52%", "+2.5%, +13.3%", "-26.2%"],
        "Recommendation": ["Accumulate on dips", "Hold / Accumulate", "Take partial profits",
                           "Hold", "Avoid"],
        "Rationale": ["Most liquid; lagged the rally; strong in cutting periods",
                      "Second most liquid; lowest volatility; defensive demand",
                      "Large gains already; thin trading",
                      "Thin trading; sensitive to demand",
                      "Weak trend; highest volatility"],
    }), hide_index=True, width="stretch")
    st.markdown("**What to watch:** the CBK's next rate decisions, monthly inflation against "
                "the 7.5% ceiling, fuel price reviews, and whether foreign investors return "
                "to EABL and BAT.")

    st.header("9. Limitations")
    st.write(
        "- Index data end in June 2026, while stock data run to November 2026.\n"
        "- USD/KES data begin in May 2023 because of the 1,000-row export cap.\n"
        "- Kerosene is the only fuel series available, and public debt data end in April 2025.\n"
        "- The PMI covers the whole private sector, not manufacturing alone.\n"
        "- CBR data begin in 2021, so the regime tests cover one rate cycle (64 months).\n"
        "- Returns are price only and exclude dividends.\n"
        "- Small caps trade thinly, so their prices can move sharply on a few trades.\n"
        "- Correlations and regime averages show association, not cause and effect.")

    st.header("10. Conclusion")
    st.write(
        "Kenya's listed manufacturers have moved with the interest rate cycle. They fell "
        "during the 2022 to 2023 tightening and rallied strongly once rates were cut. With "
        "rates now on hold and inflation rising, we expect slower and more uneven returns over "
        "the next 12 months, and we favour the liquid leaders, EABL and BAT, over small caps "
        "that have already risen sharply.")

st.divider()
st.caption("Team Market Movers · Rock Research Challenge 2026 · Strathmore University. "
           "Data: Rock Data Plus. This dashboard is for an academic competition and is not "
           "investment advice.")
