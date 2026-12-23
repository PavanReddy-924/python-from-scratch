#Taking Input 
name=input("Name: ")
marks=float(input("Marks: "))
attendance=float(input("Attendance: "))
income=int(input("Income: "))
fee=int(input("Tuition fee: "))

#Eligibility check

isMarksEligible= True if marks>=75.0 else False
isAttendanceEligible=True if attendance>=80 else False
isIncomeEligible=True if income<=250000 else False

eligible= "Eligible" if isMarksEligible and isAttendanceEligible and isIncomeEligible else "Not Eligible"

#Calculations

scholarship=(fee*0.4) if eligible=="Eligible" else 0
finalFee=fee-scholarship
monthlyFee=finalFee/12

#Printing Statements

print("="*7,"SCHOLARSHIP REPORT","="*7)
print(f"Name\t: {name}")
print(f"Marks\t: {marks:.2f}")
print(f"Attendance\t: {attendance:.2f}")
print(f"Family Income\t: {income}")
print(f"Status\t: {eligible}")
print(f"Tution Fee\t: {fee:.2f}")
print(f"Scholarship\t: {scholarship:.2f}")
print(f"Fee to pay\t: {finalFee:.2f}")
print(f"Per month\t: {monthlyFee:.2f}")
print("="*34)
