'''The greedy algorithm builds a solution step by step always choosing the option that 
seems best at that moment - hoping it leads to an optimal solution
it makes locally optimal choices with the hope of finding the globally optimal solution
why?
optimization
greedily without backtracking
fractional choices 
when?
optimal solution
sort or pick based on some criteria(like value or ratio
dp/backtracking is too slow
example
object:1,2,3,4,5,6,7
profit:5,10,15,7,8,9,4
weight:13,5,4,1,3,2
'''

def sort_by_value(item):
    return item[0]
def sort_by_weigth(item):
    return item[1]
def sort_by_ratio(item):
    return item[0]/item[1]
def fractional_knapsak(W,items,stratery='ratio'):
    if stratery=='value':
        items.sort(key=sort_by_value,reverse=True)
    elif stratery=='weight':
        items.sort(key=sort_by_weigth)
    elif stratery=='ratio':
        items.sort(key=sort_by_ratio,reverse=True)
    total_value=0.0
    result_items=[]
    for value,weight in items:
        if W==0:
            break
        if weight<=W:
            total_value+=value
            W-=weight
            result_items.append((value,weight,1.0))
        else:
            fraction=W/weight
            total_value+=value*fraction
            result_items.append((value,weight,fraction))
            W=0
    print(f"\nStrategy:{stratery.upper()}") 
    print(f"Total Profit:{total_value:.2f}")
    print("Item taken {value, weight, fraction}:")
    for v,w,f in result_items:
        print(f"Value: {v}, Weight: {w}, Factional: {f:.2f}")
    return total_value
items=[(5,1),(10,3),(15,5),(7,4),(8,1),(9,3),(4,2)]
W=15
print("Greedy is Max Value:",fractional_knapsak(W,items.copy(),'value'))
print("Greedy is Min Weight:",fractional_knapsak(W,items.copy(),'weight'))
print("Greedy is Value/Weight:",fractional_knapsak(W,items.copy(),'ratio'))
