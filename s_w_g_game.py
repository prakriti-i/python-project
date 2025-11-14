#snake_water_gun game alternate method

'''
 1 for snake
 -1 for water
 0 for gun
 
'''
import random

computer = random.choice([-1,0,1])   #computer chooses a random number among -1, 0,1 
youStr= input("Enter your choice (s or w or g): ")
youDict= {"s":1, "w":-1, "g":0}
reverseDict={1:"snake", -1:"Water", 0:"Gun"}
you= youDict[youStr]

print(f"Computer chose {reverseDict[computer]} and You chose {reverseDict[you]}")

if(computer==you):
    print("Its a draw")
    
else:
    # if(computer==-1 and you==1):
    #  print("You win!")
    
    # elif(computer==-1 and you==0):
    #  print("You loose!")
    
    # elif(computer==1 and you==0):
    #     print("You win!")
    
    # elif(computer==1 and you==-1):
    #     print("You loose!")
    
    # elif(computer==0 and you==-1):
    #     print("You win!")
    
    # elif(computer==0 and you==1):
    #  print("You loose!")
    
    # else:
    #     print("something went wrong")
    
    if((computer-you)== -1 or (computer-you)==2):
        print("you loose!")
    else:
        print("you win!")