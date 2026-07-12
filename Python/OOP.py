class Programmer:
    Name = ""
    Position = ""
    Salary = ""

    def __init__(self):
        print("Provide your Infromation!")
    def getInfo(self,n,p,s):
        self.Name=n
        self.Position=p
        self.Salary=s
    def showInfo(self):
        print("\nFollowing is your Information!")
        print(f"Your Name is: {self.Name} \nYour Position is: {self.Position} \nYour Salary is: {self.Salary}")
Employer= Programmer() 
n=input("Enter your Name:")
p=input("Enter your Position:")
s=int(input("Enter your Salary:"))
Employer.getInfo(n,p,s)
Employer.showInfo()
