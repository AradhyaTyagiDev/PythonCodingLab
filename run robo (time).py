#  1. battry voltage
#  2. battry power
#  3. current drawn by moter
#  4. no. of moters
#  5. output: no. of hours it will work

strbv = input("battry voltage: ")
strbp = input("battry power (mah): ")
strm = input("no. of moters: ")
strc = input("current drawn by moter(mAmp): ")

bv = float(strbv)
bp = float(strbp)
m = float(strm)
c = float(strc)

h = bp / c
t = h / m

print("no. of hours the moter will work: ",t)



