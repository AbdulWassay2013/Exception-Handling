# using a try and except 
try:
    number = int(input("Enter A Number"))
    print("The Number Enter is" , number)
#using Value Errors
except ValueError as ex:
      print("Exception ", ex)