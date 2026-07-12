Name= input("Enter your name:")

print("Good Morning "+ Name)
print(f"Good Morning {Name}")
import datetime
today= str(datetime.date.today())
letter= f"Dear {Name},\n Your are Selected \n {today}"
print(letter)

letter= '''Dear <|Name|> 
Your are selected 
<|Date|>'''

print(letter.replace("<|Name|>",Name).replace("<|Date|>",today))

N="I am learning Python"
print(N.replace(" ","  "))