import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide", page_title="Pogoda")

def render_dashboard(file):
    df = pd.read_excel(file)

    if df.empty:
        st.warning("Brak danych do wyświetlenia")
        return

    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

    st.title("Dashboard pogodowy")

    st.sidebar.header("Modyfikuj widok")
    show_table = st.sidebar.checkbox("Pokaż tabelę z danymi", value=False)
    selected_column = st.sidebar.selectbox(
        "Wybierz kolumnę do wykresu",
        ["humidity", "wind", "pressure"]
    )

    last_row = df.iloc[-1]

    st.subheader("Aktualna pogoda")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if "temp" in df.columns:
            st.metric("Temperatura", f"{last_row['temp']}°C")
    with col2:
        if "humidity" in df.columns:
            st.metric("Wilgotność", f"{last_row['humidity']}%")
    with col3:
        if "pressure" in df.columns:
            st.metric("Ciśnienie", f"{last_row['pressure']} hPa")
    with col4:
        if "wind" in df.columns:
            st.metric("Wiatr", f"{last_row['wind']} km/h")

    st.divider()

    stats_cols = st.columns(4)

    with stats_cols[0]:
        if "temp" in df.columns:
            st.info(
                f"Średnia temperatura: {df['temp'].mean():.2f}°C \n\n"
                f"Minimalna: {df['temp'].min():.2f}°C \n\n"
                f"Maksymalna: {df['temp'].max():.2f}°C"
            )

    with stats_cols[1]:
        if "humidity" in df.columns:
            st.warning(
                f"Średnia wilgotność: {df['humidity'].mean():.2f}% \n\n"
                f"Minimalna wilgotność: {df['humidity'].min():.2f}% \n\n"
                f"Maksymalna wilgotność: {df['humidity'].max():.2f}%"
            )

    with stats_cols[2]:
        if "pressure" in df.columns:
            st.error(
                f"Średnie ciśnienie: {df['pressure'].mean():.2f} hPa \n\n"
                f"Minimalne ciśnienie: {df['pressure'].min():.2f} hPa \n\n"
                f"Maksymalne ciśnienie: {df['pressure'].max():.2f} hPa"
            )

    with stats_cols[3]:
        if "wind" in df.columns:
            st.info(
                f"Średnia prędkość wiatru: {df['wind'].mean():.2f} km/h \n\n"
                f"Minimalna prędkość wiatru: {df['wind'].min():.2f} km/h \n\n"
                f"Maksymalna prędkość wiatru: {df['wind'].max():.2f} km/h"
            )

    st.divider()
    st.subheader("Wykresy liniowe")
    line_charts = st.columns(2)

    with line_charts[0]:
        if all(col in df.columns for col in ["timestamp", "temp", "feels_like"]):
            st.markdown("**Temperatura w czasie**")
            st.line_chart(df, x="timestamp", y=["temp", "feels_like"], color=["red", "blue"])

    with line_charts[1]:
        if "timestamp" in df.columns and selected_column in df.columns:
            st.markdown(f"**{selected_column.capitalize()} w czasie**")
            st.line_chart(df, x="timestamp", y=selected_column)

    if show_table:
        st.subheader("Tabela danych")
        st.dataframe(df)

    st.subheader("Ostatnie 10 pomiarów")
    st.dataframe(df.tail(10), use_container_width=True)

    st.subheader("Opis statystyczny")
    numeric_df = df.select_dtypes(include="number")
    if not numeric_df.empty:
        st.dataframe(numeric_df.describe(), use_container_width=True)

    if "description" in df.columns:
        st.subheader("Warunki pogodowe")
        weather_counts = df["description"].value_counts()
        fig, ax = plt.subplots()
        ax.pie(weather_counts.values, labels=weather_counts.index, autopct="%1.0f%%")
        ax.axis("equal")
        st.pyplot(fig)
    from streamlit_autorefresh import st_autorefresh

    st_autorefresh(interval=5000, key="weather_refresh")
    render_dashboard("weather_data.xlsx")


render_dashboard("weather_data.xlsx")
