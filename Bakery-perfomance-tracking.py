White = 22  # bread class as selling price
Wholewheat = 18
Rye = 25
cost_white = 15   #cost_(bread class) as cost of production
cost_wholewheat = 12
cost_rye = 12
tot_rev = 0
sold = [] # act as a place holder for number of sold breads a day over 7 days.
earnt = [] 
profit_1 = []

def pct_change_func(n,m):
    try:
        pct_change = ((n-m)/n)*100
    except ZeroDivisionError:
        pct_change = 0
    return pct_change

def is_palindrome(s):
    return s == s[::-1]  
for day in range(1,8): #iterates for 1-7 as days of the week
    diff = 0
    no_white = int(input("enter number of white loaves sold : "))
    no_wholewheat = int(input("enter number of wholewheat loaves sold :"))
    no_rye = int(input("enter number of rye loaves sold :"))
    sales_code_day = no_white*"WW" + no_wholewheat * "WH" +  no_rye*"RY"
    total_loaves_sold = no_rye + no_white + no_wholewheat
    revenue = (White*no_white) + (no_rye*Rye) + (Wholewheat*no_wholewheat)
    prod_cost = (no_white*cost_white) + (cost_rye*no_rye) + (no_wholewheat*cost_wholewheat)
    profit = revenue - prod_cost
    tot_rev += revenue
    prev_tot_rev = tot_rev - revenue
    diff = pct_change_func(prev_tot_rev  ,  tot_rev)
    sold.append(total_loaves_sold)
    earnt.append(revenue)
    if (no_rye*Rye) > (no_white*White) and (no_rye*Rye) > (Wholewheat*no_wholewheat):
        bread_type = "Rye"

    elif (White*no_white) > (no_rye*Rye) and (White*no_white) > (Wholewheat*no_wholewheat):
        bread_type = "White"

    elif (Wholewheat*no_wholewheat) > (White*no_white) and (Wholewheat*no_wholewheat) > (no_rye*Rye):
        bread_type = "Wholewheat"
    profit_1.append(profit) # all profit data is appended into a list for better handling 
    
    print(f"Day {day} | Total loaves sold: {total_loaves_sold} | pct_change:{diff} % | Top bread: {bread_type} | Revenue:R {revenue} | Profit:R {profit} | Palindrome: {is_palindrome(sales_code_day)} | W_count: {sales_code_day.count("W")}")

highest_profit_day = profit_1.index(max(profit_1)) +1   # must add 1 since  index count starts at 0!!
print("## End of the week!!!!!!!!!")
print(f"Total loaves sold : {sum(sold)} loaves")   # total number of all loaves sold in 7 days
print(f"Average revenue:R {sum(earnt)}")      # average revenue over 7 days
print(f"Best day: Day {highest_profit_day}")  # the day with the most profit