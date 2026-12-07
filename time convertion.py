stry = input("enter the birth year: ")

y = float(stry)

d = int(365 * y)
m = int (12 * y)
w = int(d / 7)
h = int(24 * d)

print("month = ",m)
print("weak = ",w)
print("days = ",d)
print("hour = ",h)