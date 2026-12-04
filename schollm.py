units = int(input("mott unit din: "))

if units <= 50:
    rate = 5.25

elif units <= 100:
    rate = 6.75

elif units <= 200:
    rate = 8.50

elif units <= 300:
    rate = 10.80

else:
    rate = 13.00

bill = units * rate
vat = bill * 0.05
total_bill = bill + vat

print("\n===== bidut bill =====")
print(f"baborit unit: {units}")
print(f"rate: {rate} taka")
print(f"mull bill: {bill:.2f} taka")
print(f"VAT: {vat:.2f} taka")
print(f"mott  bill: {total_bill:.2f} taka")