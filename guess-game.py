secret=218

level= input("Choose you level (easy/hard/tough);")
if level=="easy":
    chances = 15
elif level=="hard":
    chances = 10
else:   
    chances = 5

count=0

while count < chances:
      userinput = int(input("Enter Number"))
      count += 1
      if userinput < secret:
        print ("Guess Higher...")
      elif userinput > secret:
        print ("Guess Lower...")
      else:
        print ("correct!!!")
        print ("you guessed in", count , "attempts")
        break

if userinput != secret:
    print("GAME OVER!")
    print ("the secret number was", secret)

if userinput==secret:
    if count <=3:
        print ("you are a pro")
    elif count <=7:
        print ("you are good")
    else:
        print ("well done")

