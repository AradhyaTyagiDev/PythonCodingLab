strc = input("enter your body temprature in celsius: ")

c = float(strc)

f = int((c * 9/5) + 32)
 
if f < 96:
    print("you are feeling cooler , check with doc")
elif f == 98:
     print("you are feeling normal")
elif f > 98 and f <= 100:
      print("you are feeling warm")
elif f > 100 and f <= 102:
     print("your are feeling fever") 
elif f > 101 and f <= 103:
      print("you are feeling high fever")
elif f > 103 and f <= 104:
     print("you are feeling almost dead")
elif f > 104:
      print("you are dead")
 