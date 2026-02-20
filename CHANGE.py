#PLAN
#Price of the item is 7300
#Assume the customers pays 10000
#change = customer payment - price of the item
#Print change with the fewest coin
price = 7300
print('price: ',price,'shillings')
payments = 10000
print('payments: ',payments,'shillings')
change = payments - price
print('change:',change)
coin1000 = change//1000
print('1000 shillings: ',coin1000)
Balance1 = change%1000
coin500 = Balance1//500
print('500 shillings: ',coin500)
Balance2 = Balance1%500
coin200 = Balance2//200
print('200 shillings: ',coin200)
Balance3 = Balance2%200
coin100 = Balance3//100
print('100 shillings: ',coin100)