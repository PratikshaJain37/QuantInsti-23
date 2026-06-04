import pandas as pd
import math
import statistics

# name_id = 'NIFTY50LargeCap1m'

for name_id in ['NIFTY100Liquid151m', 'NIFTY100Liquid155m', 'NIFTY100Liquid1510m']:
    tranData = pd.read_csv(f"/home/prati/Repo/QuantInsti'23/Data/{name_id}/transactions.csv")
    rData = f"/home/prati/Repo/QuantInsti'23/RData/{name_id}_returns.txt"

    enter = [] 
    exit = []
    for i in range(tranData.shape[0]):
        temp=tranData['amount'].iloc[i]
        if(temp >0):
            enter.append(tranData['price'].iloc[i])
        else:
            exit.append(tranData['price'].iloc[i])
    # 
    returns=0
    indiReturns=[]
    meanReturns=0

    for i in zip(exit, enter):
        tempReturns = (math.log(i[0],math.e) - math.log(i[1],math.e))
        indiReturns.append(tempReturns)
        returns+=tempReturns

    # 
    # print("the return in MYR is {}".format(returns))
    with open(rData,'w') as file1:
        for i in indiReturns:
            print(i,file=file1)
    file1.close()
    # print("the individual return in MYR is {}".format(indiReturns))


    stdDev= statistics.stdev(indiReturns)
    gamma=0
    n=len(exit)

    print(name_id)
    print("n:",n)
    rBar = returns/n
    for i in range(n):
        tempG = (((indiReturns[i]- rBar)**3)/(n*(stdDev**3)))
        gamma+=tempG
        
    s = rBar/stdDev
    Tsa = (n**0.5)*(s+((gamma*(s**2))/3)+(gamma/(6*n)))
    print("tsa of stocks is ",Tsa)
    print("standardized mean of returns", s)
    print("estimated skewness of returns", gamma)


    print("rMean", rBar*100)
    pcnt=0
    for i in range(n):
        if((exit[i]-enter[i])>0):
            pcnt+=1
    print("winning Prob:", pcnt/n)
    p=pcnt/n
    p0=0.5
    sigma= (n* p0 * (1-p0))**0.5
    Z=(n*(p-p0))/sigma
    print("Z:",Z)
