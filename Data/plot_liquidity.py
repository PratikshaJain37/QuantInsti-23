from cProfile import label
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("Nifty-50.csv")

x = data["ticker_name"]
y = data["illiq_adj"]

fig = plt.figure()

plt.bar(x, y, color="b", width=0.1)
plt.axhline(y=y[24], color='r', linestyle='--', label="")

plt.xticks(rotation=30, ha="right", fontsize=8)

plt.xlabel("Stock Symbols")
plt.ylabel("Illiquidity (*10^11)")
plt.title("AMIHUD's Illiquidity Measure on NIFTY50LargeCap")
plt.savefig("AMIHUD_LargeCap.jpg")
plt.show()
