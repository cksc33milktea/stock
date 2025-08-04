
# 載入套件
import datetime
import requests
import pandas as pd
import time
from bs4 import BeautifulSoup

# 產生近7個實際日期
todayDate = datetime.datetime.now()
dateList = []
for i in range(7):
    iDate = todayDate - datetime.timedelta(days=i)
    dateList.append(iDate.strftime('%Y%m%d'))

# 建立儲存表
stockPriceData = pd.DataFrame()

#print(dateList)

#dateList = ['20250729']
#f1 = open("name_7.txt", 'w')
#f2 = open("total_7.txt", 'w')
#f3 = open("high_7.txt", 'w')
#f4 = open("low_7.txt", 'w')

itr = 5

name_arr = []
total_arr = []
high_arr = []
low_arr = []

for i in range(itr):
    print(i)
    name = []
    total = []
    high = []
    low = []
    f1 = open("./data/name_" + str(i+1) + ".txt", 'r')
    f2 = open("./data/total_" + str(i+1) + ".txt", 'r')
    f3 = open("./data/high_" + str(i+1) + ".txt", 'r')
    f4 = open("./data/low_" + str(i+1) + ".txt", 'r')
    
    for line in f1:
        name.append(line)
    for line in f2:
        total.append(int(line))
    for line in f3:
        high.append(float(line))
    for line in f4:
        low.append(float(line))
        
    name_arr.append(name)
    total_arr.append(total)
    high_arr.append(high)
    low_arr.append(low)
    

for i in range(len(name_arr[0])):

    base_num = total_arr[0][i]
    flag = 0
    
    for j in range(itr - 1):
        if(total_arr[j + 1][i] >= base_num * 10):
            flag = 1
            
    if(flag == 1):
        print("name : ", name_arr[0][i])
        for j in range(itr):
            print(total_arr[j][i])
