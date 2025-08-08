import streamlit as st
from components.chart import Chart
from utils.data_loader import load_data, preprocess_data

def main():
    st.set_page_config(
        page_title="TradeUp - TradingView Style",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Sidebar for watchlist
    st.sidebar.header("Watchlist")
    watchlist = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN"]
    selected_symbol = st.sidebar.selectbox("Select Symbol", watchlist)
    st.sidebar.write("Your Watchlist:")
    st.sidebar.table({"Symbol": watchlist})

    # Main layout
    st.markdown(
        "<h1 style='text-align: center; color: #2E86C1;'>TradeUp Trading Dashboard</h1>",
        unsafe_allow_html=True
    )

    # --- Added TradingView-style layout ---
    col1, col2 = st.columns([3, 1])

    with col1:
        st.subheader(f"Chart for {selected_symbol}")
        data = load_data(selected_symbol)
        processed_data = preprocess_data(data)
        chart = Chart()
        chart.render_chart(processed_data)

    with col2:
        st.subheader("Symbol Info")
        st.write(f"Selected: **{selected_symbol}**")
        # Add more info widgets here (price, volume, etc.)
        st.info("Add technical indicators, news, or notes here.")

if __name__ == "__main__":
    main()