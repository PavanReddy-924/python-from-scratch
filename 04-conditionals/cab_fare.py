#Taking input
name=input("Name: ")
vehicle=input("Vehicle: ")
distance=int(input("Distance: "))
pickupAt=int(input("Pickup time: "))
coupon=input("Coupon: ")

#Terminate if invalid
# <>.lower() method is used to change the string to lowercase
if distance<1 or vehicle.lower() not in ("bike","auto","car") or not (0<=pickupAt<=23):
    if distance<1:
        print("Invalid distance")
    if vehicle.lower() not in ("bike","auto","car"):
        print("Invalid vehicle")
    if not (0<=pickupAt<=23):
        print("invalid pickup time")
    exit()

#Macthing the vehicle
match vehicle.lower():
    case "bike":
        basePrice=30
        ratePerKM=8
    case "auto":
        basePrice=40
        ratePerKM=12
    case "car":
        basePrice=80
        ratePerKM=18
    case _:
        basePrice=0

#Pricing according to distance
if distance>20:
    distancePrice=5*ratePerKM + (15*ratePerKM)*0.9 + ((distance-20)*ratePerKM)*0.8
elif distance<=20 and distance>5:
    distancePrice=5*ratePerKM + ((distance-5)*ratePerKM)*0.9
elif distance>=1:
    distancePrice=5*ratePerKM
else:
    distancePrice=0

totalFare=basePrice+distancePrice
lateNight=(23,0,1,2,3,4)


#Night surcharge
if pickupAt in lateNight:
    totalFare*=1.25

#Coupon if any
if coupon=="NEW50":
    totalFare-=50
elif coupon=="SAVE10":
    totalFare*=0.9
else:
    coupon="Invalid"

print("="*9,"CAB RECEIPT","="*9)
print("Customer    :",name )
print("Vehicle     :",vehicle )
print("Distance    :",distance )
print("Night ride  :","Yes" if pickupAt in lateNight else "No")
print("Coupon      :",coupon )
print("Final fare  :",totalFare )
print("="*31)




"""
You guys try out the bonus features:

1. Make the coupon check case-insensitive (`save10` should work too).
2. Add a `is_member` flag and give members free night surcharge.

"""