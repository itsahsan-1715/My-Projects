# Poem= open("poem.txt","r")

# Lines=Poem.readline()
# print(Lines, end="")
# while(Lines!= ""):
#     Lines=Poem.readline()
#     print(Lines, end="")
# Poem.close()

# found=False
# Poem= open("poem.txt","r")
# for i in Poem:
#     if "Twinkle" in i:
#         found=True
# if found==True:
#     print("Found!")
# else:
#     print("Not Found!")
# Poem.close()


# with open("poem.txt") as Poem:

#     lines= Poem.readline()
#     print(lines,end="")

# with open("poem.txt") as Poem:
#     line= Poem.readlines()
#     for i in line:
#         if "Twinkle" in i:
#             print("Found!",i.find("Twinkle"))
#         else:
#             print("Not Found!")

# import random

# def game():
#     print("You are playing a game.....")
#     score= random.randint(1,40)

#     with open("score.txt","r") as S:
#         PrevScore= S.read()
#         if(PrevScore==""):
#             PrevScore= 0
#         else:
#             PrevScore= int(PrevScore)

#     print("Your Score:",score)

#     if score>PrevScore:
#         with open("score.txt","w") as S:
#             score=str(score)
#             S.write(score)
        
# game()


# with open("myfile.txt","r") as file:
#     if "donkey" in file:
#         with open("myfile.txt","w") as file:
#             file.write("######")


counter=1
with open("myfile.txt", "r") as file:
    while True:
        if not(file.readline() == ""):      
            Line=file.readline()
            counter+=1
            if "python" in Line:
                print(f"Word found in: Line no {counter}")
        else:
            break





