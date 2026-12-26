CGPA = float(input("enter your graduation percentage :-"))
expereince = int(input("enter your years of expereince :-"))
score = float(input("enter you technical test score out of 100 :-"))

if CGPA >= 60 :
    if expereince >= 2 :
        if score >= 60 :
            print("you are selected")
        else :
            print("you are rejected, reason : low technical test score ")
    else :
        if score >=80:
            print("you are selcted")
        else :
            print("you are rejected, reason : low technical score bcz expereince is below 2 years")    
else :
    print("you are rejected, reason : low CGPA")     
      
