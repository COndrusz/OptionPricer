import streamlit as st
from BlackScholes import BlackScholes
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

st.set_page_config(layout="wide")
st.write("Black Scholes Option Price Calculator")
with st.sidebar:
    stock_price = st.number_input("Current Price", 0., 1000., value=30.)
    strike_price = st.number_input("Strike Price", 0., 1000., value=33.)
    risk_free_interest = st.number_input("Risk Free Interest", 0., 1., value=0.05)
    time_to_maturity = st.number_input("Years to maturity", 0., 10., value=1.)
    volatility = st.number_input("Volatility", 0., 1., value=0.2)
    dividend_yield = st.number_input("Dividend Yield", 0., 1., value=0.01)
call_price, put_price = BlackScholes(stock_price, strike_price, dividend_yield, risk_free_interest, time_to_maturity, volatility)
txt = f"Call Price {call_price:.2f}, Put Price {put_price:.2f}"
st.write(txt)


stock_hm= np.linspace(stock_price * 0.9, stock_price*1.1, 10)
vol_hm = np.linspace(volatility*0.7, volatility*1.3, 10)

calls = np.zeros((10,10))
puts = np.zeros((10,10))
for i,stock in enumerate(stock_hm):
    for j,vol in enumerate(vol_hm):
        call, put = BlackScholes(stock, strike_price, dividend_yield, risk_free_interest, time_to_maturity, vol)
        calls[i,j] = call
        puts[i,j] = put

col1, col2 = st.columns(2)

with col1:
    st.subheader("Calls Heatmap")
    fig1, ax1 = plt.subplots()
    fig1.set_figheight(10)
    fig1.set_figwidth(10)
    call_ax = sns.heatmap(calls, ax=ax1, annot=True, cmap="bone")
    ax1.set_yticklabels(['{:,.2f}'.format(x) for x in stock_hm])
    ax1.set_xticklabels(['{:,.2f}'.format(x) for x in vol_hm])
    ax1.set_ylabel("Strike Price")
    ax1.set_xlabel("Volatility")
    st.pyplot(fig1)

with col2:
    st.subheader("Puts Heatmap")
    fig2, ax2 = plt.subplots()
    fig2.set_figheight(10)
    fig2.set_figwidth(10)
    put_ax = sns.heatmap(puts, ax=ax2, annot=True, cmap="bone")
    ax2.set_yticklabels(['{:,.2f}'.format(x) for x in stock_hm])
    ax2.set_xticklabels(['{:,.2f}'.format(x) for x in vol_hm])
    ax2.set_ylabel("Strike Price")
    ax2.set_xlabel("Volatility")
    st.pyplot(fig2)

