#Write a Python program using a while loop that asks the user to enter a password continuously 
# until they enter the correct password or run out of attempts. The correct password should be 
# python123, and the user should only have 3 attempts. If the user enters the correct password,
#  print "Access Granted".123 If the password is incorrect, print "Wrong Password" 
# along with the number of attempts left. After 3 failed attempts, print "Account Locked"


correct_password ="python123"
max_attempts = 3
attempts = max_attempts
while attempts > 0:
    #get password from user
    password_value = input("Enter Password:")

#Conditinal flow
    if password_value == correct_password:
      print ("Access Granted")
      break
   

    else:
       attempts -= 1
       if attempts > 0:
           print(f"Wrongpassword.Attemps left:{attempts}")
       else:
          print("Access Locked!")

