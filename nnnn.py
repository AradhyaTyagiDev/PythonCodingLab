strr = input("enter the radii of wheel: ")
strRPM = input("enter the RPM of wheel: ")

r = int(strr)
RPM = int(strRPM)

DPR = 2 * 3.14 * r
DPM = DPR * RPM
DPMM = DPM / 1000

print("distance travel per min by robo (m): ", DPMM , "m")
