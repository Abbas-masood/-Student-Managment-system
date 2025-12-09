class students:
    def __init__(self,name,roll,mark):
        self.name=name
        self.roll=roll
        self.marks=mark
    
    def display(self):
        print(f"name:{self.name}\nroll:{self.roll}\nmarks:{self.marks}")
if __name__=="__main__":
    s1=students("abbas",2,88)
    s1.display()