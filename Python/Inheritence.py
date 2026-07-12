
class Employee:
    Salary= 100000
    


    @property
    def Salary(self):
        print(f"The Salary is:{self.Salary}")
    def salaryAfterIncreament():


Emp=Employee()
Emp.showInfo()

i=int(input("Enter the increament:"))
Emp.Incr(i)
Emp.showInfo()







# class Animal:
#     pass
# class Pets(Animal):
#     pass
# class Dog(Pets):
#     def __init__(self):
#         print("bahuuu! bahuuu!")
#     pass

# D= Dog()


# class Employee:
#     Salary= 100000

#     def Incr(self,inc):
#         self.Salary+=inc
#     def showInfo(self):
#         print(f"The Salary is:{self.Salary}")

# Emp=Employee()
# Emp.showInfo()

# i=int(input("Enter the increament:"))
# Emp.Incr(i)
# Emp.showInfo()