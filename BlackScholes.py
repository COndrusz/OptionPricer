import numpy as np
from scipy.stats import norm

def d1(price: float, strike: float, rf: float, years: float, volatility: float):
    value = (np.log(price/strike) +
             (rf + (volatility**2) / 2)*years) / (volatility * np.sqrt(years))
    return value


def d2(d1: float, volatility: float, years: float):
    return d1 - volatility*np.sqrt(years)


def BlackScholes(price: float, strike: float, dividend: float,
                 rf: float, years: float, volatility: float):
    d_1 = d1(price, strike, rf, years, volatility)
    d_2 = d2(d_1, volatility, years)
    call_price = price * np.exp(-dividend*years) * norm.cdf(d_1) - strike * np.exp(-rf * years) * norm.cdf(d_2)
    put_price = strike * np.exp(-rf * years) * norm.cdf(-d_2) - price * np.exp(-dividend*years) * norm.cdf(-d_1)
    return call_price, put_price
