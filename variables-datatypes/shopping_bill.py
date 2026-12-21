# Constant for GST rate
GST_RATE = 18

# Customer and product details
customer_name = "Rahul"
product_name = "Wireless Mouse"
price_per_item = 499.99
quantity = 3
discount_percentage = 10
is_member = True

# Calculations
subtotal = price_per_item * quantity
discount_amount = subtotal * discount_percentage / 100
discounted_amount = subtotal - discount_amount
gst_amount = discounted_amount * GST_RATE / 100
final_amount = discounted_amount + gst_amount

# Convert boolean to Yes/No for display
member_status = "Yes" if is_member else "No"

# Print the formatted bill
print("=========== SHOPPING BILL ===========")
print(f"Customer   : {customer_name}")
print(f"Product    : {product_name}")
print(f"Price      : {price_per_item:.2f}")
print(f"Quantity   : {quantity}")
print(f"Subtotal   : {subtotal:.2f}")
print(f"Discount   : {discount_amount:.2f}")
print(f"GST (18%)  : {gst_amount:.2f}")
print(f"Final      : {final_amount:.2f}")
print(f"Member     : {member_status}")
print("======================================")
