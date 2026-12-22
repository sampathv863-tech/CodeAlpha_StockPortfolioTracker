stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "NVDA": 160,
    "MRF": 100,
    "AMZN": 150
}
total_investment = 0
portfolio = {}
print("------ welcome to the stock portfolio tracker --------")
while True:
    stock_name = input("enter the stock name or 'DONE' to finish: ").upper()
    if stock_name == "DONE":
            break
    if stock_name in stocks:
            try:
                quantity = int(input("enter the quantity(positive integer only):"))
                if quantity <= 0:
                    print("quantity should be a positive integer.")
                    continue
            except ValueError:
                print("invalid input. please enter an integer.")
                continue
            total_price = stocks[stock_name]* quantity
            total_investment += total_price
            if stock_name in portfolio:
                portfolio[stock_name] += quantity
            else:
                 portfolio[stock_name] = quantity
                 print("stock added to your portfolio")
    else:
        print("stock not found")    
print("------ your total investment --------")
for stock in portfolio:
    individual_investment = portfolio[stock]* stocks[stock]
    print(f"{stock} : {portfolio[stock]} shares each at ${stocks[stock]} per share and individual investment is ${individual_investment}")            
print(f"total investment is ${total_investment}")
with open("portfolio.txt","w") as file:
     file.write("my stock portfolio\n")
     for stock in portfolio:
          individual_investement = portfolio[stock]* stocks[stock]
          file.write(f"stock_name: {stock}\n")
          file.write(f"quantity: {portfolio[stock]}\n")
          file.write(f"individual_investment: ${individual_investement}\n")
     file.write("------------------------------------------\n")      
     file.write(f"total_investment: ${total_investment}\n")
file.close()
