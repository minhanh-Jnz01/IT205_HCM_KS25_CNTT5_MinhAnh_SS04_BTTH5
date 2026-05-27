print("=== SHIFT REVENUE SUMMARY ===\n")

total_revenue = 0
invoice_count = 0
large_invoice_count = 0
customer_number = 1
continue_input = 'C'

print("Enter invoice information for the work shift (enter K to finish)\n")

while continue_input == 'C':
    valid = False
    while not valid:
        try:
            invoice_value = int(input(f"Customer {customer_number} - Enter invoice value: "))
            valid = True
        except ValueError:
            print("Invalid value. Please enter an integer.")
    
    total_revenue += invoice_value
    invoice_count += 1
    
    if invoice_value >= 1000000:
        large_invoice_count += 1
    
    valid = False
    while not valid:
        choice = input("Do you want to continue entering invoices? (C/K): ").strip().upper()
        
        if choice in ['C', 'K']:
            continue_input = choice
            valid = True
        else:
            print("Invalid choice. Please enter C or K.")
    
    customer_number += 1

print("\n" + "-" * 60)
print("   SHIFT REVENUE REPORT")
print("-" * 60)

if invoice_count == 0:
    print("No invoices were entered during the shift.")
else:
    percentage = (large_invoice_count / invoice_count) * 100
    
    print(f"Total invoices processed         : {invoice_count} invoices")
    print(f"Total shift revenue              : {total_revenue:>15,} VND")
    print(f"Large invoices (>= 1,000,000)   : {large_invoice_count} invoices")
    print(f"Large invoice percentage         : {percentage:.2f}%")