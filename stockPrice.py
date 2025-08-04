"""
證交所及櫃買中心爬蟲程式
程式碼撰寫: 蘇彥庭
日期: 20210105
程式說明: 此程式主要用於下載股價資料表(爬取最近7個交易日資料)
"""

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

dateList = ['20250729']
number = 1
f1 = open("./data/name_" + str(number) + ".txt", 'w')
f2 = open("./data/total_" + str(number) + ".txt", 'w')
f3 = open("./data/high_" + str(number) + ".txt", 'w')
f4 = open("./data/low_" + str(number) + ".txt", 'w')

count_stock = 0
count_stock1 = 0

lock = 0

# 迴圈日期下載資料
for iDate in dateList:

    # 下載證交所資料
    # 取得目標日期資料
    url = 'https://www.twse.com.tw/exchangeReport/MI_INDEX?response=html&date=' + iDate + '&type=ALLBUT0999'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # 判斷是否有空資料存在 若存在則跳離此次迴圈
    if ('很抱歉，沒有符合條件的資料!' in soup.text):
        continue

    # 整理證交所每日收盤行情表
    table = soup.find_all('table')[8]
    columnNames = table.find_all('tr')
    stock_num = -1
    for cc in columnNames:
        #print("------------------------")
        #print(cc)
        count = 0 
        stock_num = -1
        for k in cc:
            #print(dir(k))
            if(count == 1 and str.isdigit(k.text)):
                stock_num = int(k.text) 
                if(stock_num > 1000 and stock_num < 10000):
                    count_stock = count_stock + 1
                    #print(stock_num)
                    
            if(count == 3 and stock_num > 1000 and stock_num < 10000):
                stock_name = k.text
                
            if(count == 5 and stock_num > 1000 and stock_num < 10000):
                string = ''
                for st in k.text:
                    if(str.isdigit(st)):
                        string = string + st
                if(string == ''):
                    string = '0'
                total = int(string)
            if(count == 11 and stock_num > 1000 and stock_num < 10000):
                string = ''
                for st in k.text:
                    if(str.isdigit(st) or st == '.'):
                        string = string + st
                if(string == ''):
                    string = '0'
                high = float(string)
            if(count == 17 and stock_num > 1000 and stock_num < 10000):
                string = ''
                for st in k.text:
                    if(str.isdigit(st) or st == '.'):
                        string = string + st
                if(string == ''):
                    string = '0'
                low = float(string)
                #print(string)
            #print(k.text, count)
            count = count + 1
        if(stock_num > 1000 and stock_num < 10000):
            #print(stock_num, stock_name, total, high, low)
            f1.write(stock_name)
            f2.write(str(total))
            f3.write(str(high))
            f4.write(str(low))
            f1.write('\n')
            f2.write('\n')
            f3.write('\n')
            f4.write('\n')
    '''
    columnNames = table.find('thead').find_all('tr')[2].find_all('td')
    columnNames = [elem.getText() for elem in columnNames]
    rowDatas = table.find('tbody').find_all('tr')
    rows = list()
    for row in rowDatas:
        rows.append([elem.getText().replace(',', '').replace('--', '') for elem in row.find_all('td')])
    df = pd.DataFrame(data=rows, columns=columnNames)
    df = df[['證券代號', '證券名稱', '開盤價', '最高價', '最低價', '收盤價', '成交股數', '成交金額']]
    df = df.rename({'證券代號': 'code', '證券名稱': 'name', '開盤價': 'open', '最高價': 'high',
                    '最低價': 'low', '收盤價': 'close', '成交股數': 'volume', '成交金額': 'value'}, axis=1)
    df.insert(0, 'date', iDate, True)
    df.insert(1, 'mkt', 'tse', True)

    # 儲存證交所資料
    stockPriceData = pd.concat([stockPriceData, df])
    time.sleep(1)
    '''
    '''
    # 下載櫃買中心資料
    # 取得目標日期資料
    url = ('https://www.tpex.org.tw/web/stock/aftertrading/otc_quotes_no1430/stk_wn1430_result.php?'
           'l=zh-tw&o=htm&d=' + str(int(iDate[0:4])-1911) + '/' + iDate[4:6] + '/' + iDate[6:8] + '&se=EW&s=0,asc,0')
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # 整理櫃買中心每日收盤行情表
    table = soup.find('table')
    columnNames = table.find_all('tr')
    columnNames = [elem.getText() for elem in columnNames]
    stock_num = -1
    for cc in columnNames:
        #print("------------------------")
        #print(cc)
        count = 0 
        stock_num = -1
        string = ''
        string_arr = []
        for k in cc:
            
            if(k == '\n'):
                #print(string)
                string_arr.append(string)
                string = ''
            else:
                string = string + k
                
        #print(len(string_arr))
        #print(string_arr)
        if(len(string_arr) == 18 and str.isdigit(string_arr[1])):
            
             
             
             stock_num = int(string_arr[1])
             #print(stock_num)
             if(stock_num == 3131 or stock_num == 3529 or stock_num == 5274 or stock_num == 6223 or stock_num == 7734):
                continue
                
             stock_name = string_arr[2]
             if(string_arr[3] == "----"):
                low = 0
             else:
                low = float(string_arr[3])
             
             if(string_arr[5] == "----"):
                high = 0
             else:
                high = float(string_arr[5])
             
             total = string_arr[8]
             
             if(stock_num > 1000 and stock_num < 10000):
                 #print(stock_num, stock_name, total, high, low)
                 count_stock1 = count_stock1 + 1
                 f1.write(stock_name)
                 f2.write(str(total))
                 f3.write(str(high))
                 f4.write(str(low))
                 f1.write('\n')
                 f2.write('\n')
                 f3.write('\n')
                 f4.write('\n')
    '''
    '''
    columnNames = table.find('thead').find_all('tr')[1].find_all('th')
    columnNames = [elem.getText() for elem in columnNames]
    rowDatas = table.find('tbody').find_all('tr')
    rows = list()
    for row in rowDatas:
        rows.append([elem.getText().replace(',', '').replace('----', '') for elem in row.find_all('td')])
    df = pd.DataFrame(data=rows, columns=columnNames)
    df = df[['代號', '名稱', '開盤', '最高', '最低', '收盤', '成交股數', '成交金額(元)']]
    df = df.rename({'代號': 'code', '名稱': 'name', '開盤': 'open', '最高': 'high',
                    '最低': 'low', '收盤': 'close', '成交股數': 'volume', '成交金額(元)': 'value'}, axis=1)
    df.insert(0, 'date', iDate, True)
    df.insert(1, 'mkt', 'otc', True)

    # 儲存櫃買中心資料
    stockPriceData = pd.concat([stockPriceData, df])
    time.sleep(1)
    

# 檢查資料完整度
# print(stockPriceData.groupby('date').count())

# 呈現結果
#print(stockPriceData)
'''
print(count_stock, count_stock1)
