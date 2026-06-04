"""
helpers.py - helper function for loading historical data from investpy and pretty formatting

@authors: Pratiksha Jain
"""
# --------------------------------- #

# Imports needed
import pandas as pd
import os
import warnings


warnings.filterwarnings("ignore")

# --------------------------------- #

DATAPATH = os.path.join(os.getcwd(), "trial")
APIKEY = "N1195WUMJ4PRSXUA"

# --------------------------------- #

# Refer to documentation: https://www.alphavantage.co/documentation/#intraday-extended
# Checks if stock is in investpy database

def verifyStock(stock):
    # stocks = investpy.stocks.get_stocks_list(country='India')
    # if not stock in stocks:
    #     raise Exception("Stock Ticker not found.")
    return True

# Check if we have already downloaded the csv file
def stockFileExists(stock):
    if os.path.exists(os.path.join(DATAPATH, stock)+'.csv'):
        return True
    else:
        return False

# Loads historical data of stock
def loadHistoricalData(stock, allData=False):
    if not allData:
        url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY_EXTENDED&symbol={stock}&interval=1min&slice=year1month1&adjusted=true&apikey={APIKEY}&datatype=csv'
        data = pd.read_csv(url)
        data.reindex(index=data.index[::-1])
        data.to_csv(os.path.join(DATAPATH, stock)+'.csv', index=False)
    
    if allData:
        data = pd.DataFrame()

        for i in range(1,3):
            for j in range(1,13):
                url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY_EXTENDED&symbol={stock}&interval=1min&slice=year{i}month{j}&adjusted=true&apikey={APIKEY}&datatype=csv'
                temp = pd.read_csv(url)
                data = pd.concat([data, temp], ignore_index=True)
                print(f"Year {i} Month {j} done")
                break

        data.reindex(index=range(len(data)))
        print(data.head(30))
        # data.to_csv(os.path.join(DATAPATH, stock)+'.csv', index=False)
    

# Loads stock and verifies it exists
def loadStock(stock):
    verifyStock(stock)
    if not stockFileExists(stock):
        print("Stock to be downloaded:: ",stock)
        loadHistoricalData(stock, allData=True)
        
    print("\nStock loading:: ",stock)
    historicalData = pd.read_csv(os.path.join(DATAPATH, stock)+'.csv', index_col=False)

    print(stock, ' loaded')
    return historicalData


# --------------------------------- #

# because i like this way of printing
def prettyPrint(risk, expectedReturn, weightCombination, stockNames, text):
    dictionary = {}
    dictionary['Returns'] = expectedReturn
    dictionary["Risks"] = risk

    for counter, ticker in enumerate(stockNames):
        dictionary[ticker+' weight'] = weightCombination[counter]

    prettyPrint = pd.DataFrame(dictionary, index=[""])
    
    print("\n",text)
    print(prettyPrint)


# --------------------------------- #

# TESTING ##
loadHistoricalData("JETAIRWAYS", allData=True)

# --------------------------------- #
