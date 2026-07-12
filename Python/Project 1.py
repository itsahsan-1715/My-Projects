# The Snake, Water and Gun game.......

import random
'''
Snake=1
Water=-1
Gun=0
'''
Computer= random.choice([1,-1,0])

Youstr=input("Enter Your Choice(S,W,G):").upper()
Youdict={"S":1, "W":-1, "G":0}
revdict={1:"Snake",-1:"Water",0:"Gun"}
You=Youdict[Youstr]

print(f"Your Choice:{revdict[You]}! \nComputer Choice:{revdict[Computer]}!")
if(Computer==You):
    print("It's a draw!")
else:
    if(Computer==-1 and You==1):
        print("You Win!")
    elif(Computer==-1 and You==0):
        print("You Lose!")
    elif(Computer==0 and You==-1):
        print("You Win!")
    elif(Computer==0 and You==1):
        print("You Lose!")
    elif(Computer==1 and You==-1):
        print("You Lose!")
    elif(Computer==1 and You==0):
        print("You wins!")




