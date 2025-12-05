Amount = int(input())  
denom_start = int(input())
denominations = [100, 50, 20, 10, 5, 2, 1]
current_amount = Amount
print(f"Total Amount: {Amount}")
print(f"Starting Denomination: {denom_start}\n")
try:
    start_index = denominations.index(denom_start)
except ValueError:
    print(f"Error: Starting denomination {denom_start} not recognized.")
    exit()
for denom in denominations[start_index:]:
    notes = current_amount // denom
    current_amount %= denom
    if notes > 0:
        print(f"{denom} rupees note/coin: {notes}")
