"""
Liquidity Measure - Ahimad's Measure
"""

import numpy as np 
import yfinance as yf
import csv

illiq_dict = []

# with open("Nifty-50-LargeCap-Mar2019.txt", "r") as file:
#     tickers = file.readlines()[1:]
#     tickers = [ticker[:-1] for ticker in tickers]

tickers = ["PVR", "HFCL"]
for ticker in tickers:
    # data = yf.download(ticker+".NS", start="2018-10-01", end="2019-3-31")

    data = yf.download(ticker+".NS", start="2023-02-02", end="2023-2-08", interval="1m")

    print(data.head(20))

    # data = data[["Volume", "Adj Close"]]



    # p = np.array(data["Adj Close"]) 
    # dollar_vol = np.array(data["Volume"]*p) 
    # ret = np.array((p[1:] - p[:-1])/p[1:]) 
    # illiq = np.mean(np.divide(abs(ret),dollar_vol[1:])) 

    # illiq_dict += [{'ticker_name':ticker, 'illiq_adj':illiq*100000000000}]

    # print("Aminud illiq for =",ticker,illiq)

# toPrint = "["
# for key in illiq_dict:
#     toPrint += "symbol(\'" + key["ticker_name"] + "\'), "
# print(toPrint+"]")

# illiq_dict = sorted(illiq_dict, key=lambda d: d['illiq_adj'])

# print()
# toPrint = "["
# for key in illiq_dict:
#     toPrint += "symbol(\'" + key["ticker_name"] + "\'), "
# print(toPrint+"]")

# with open("Nifty-50-LargeCap-Mar2019.csv", "w") as csvfile:
#     writer = csv.DictWriter(csvfile, fieldnames=["ticker_name", "illiq_adj"])
#     writer.writeheader() 
#     writer.writerows(illiq_dict) 

