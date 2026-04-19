import streamlit as st
import pandas as pd
import plotly.express as px


# Page config
st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

# Title
st.title("🌍 Climate Trend Analyzer Dashboard")

# Load data
df = pd.read_csv("data/processed/final_climate_data.csv")

# Ensure moving average exists
if 'moving_avg' not in df.columns:
    df = df.sort_values(['City', 'year'])  # important for rolling
    df['moving_avg'] = df.groupby('City')['AverageTemperature'] \
                         .transform(lambda x: x.rolling(5).mean())

# Sidebar filters
st.sidebar.header("Filters")

cities = st.sidebar.multiselect("Select Cities", df['City'].unique(), default=df['City'].unique()[:3])

year_range = st.sidebar.slider("Select Year Range",
                               int(df['year'].min()),
                               int(df['year'].max()),
                               (1950, 2010))

# Filter data
filtered_df = df[
    (df['City'].isin(cities)) &
    (df['year'] >= year_range[0]) &
    (df['year'] <= year_range[1])
]

## temperature trend graph
fig = px.line(
    filtered_df,
    x="year",
    y="AverageTemperature",
    color="City",
    title="Temperature Trend Over Time"
)
st.plotly_chart(fig, use_container_width=True)

#anamoly prediction
fig2 = px.scatter(
    filtered_df,
    x="year",
    y="AverageTemperature",
    color="anomaly",
    symbol="City",
    title="Anomaly Detection (Red = Extreme)"
)
st.plotly_chart(fig2, use_container_width=True)

#summary matrics 
st.subheader("📊 Key Insights")

col1, col2, col3 = st.columns(3)

col1.metric("Avg Temp", round(filtered_df['AverageTemperature'].mean(),2))
col2.metric("Max Temp", round(filtered_df['AverageTemperature'].max(),2))
col3.metric("Anomalies", int(filtered_df['anomaly'].sum()))


#moving average graph

fig3 = px.line(
    filtered_df,
    x="year",
    y="moving_avg",
    color="City",
    title="Smoothed Temperature Trend (Moving Average)"
)

st.plotly_chart(fig3, use_container_width=True)


#insight text panel 
st.subheader("🧠 Insights")

st.write("""
- Temperature trends show a gradual increase across most cities.
- Anomalies indicate extreme weather conditions.
- Post-2000 period shows higher variability in temperature.
""")


