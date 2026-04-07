


name= input("enter your name:")
def printingName(name):
    print(f"name : {name}")
    
printingName(name)


letter=""" 
    My name is (enter your name) ,
    Iam From (enter your area) .
    """

print(letter.replace("(enter your name)","Sivakumar Chode").replace("(enter your area)", "RJY"))


def check_double_string(name):
    print(name.replace("  "," "))
    
check_double_string(name)

def naming_conversion():
    name=" Dear Chode,\n\t welcome to the BRR, \nThank you "
    print(name)

naming_conversion()    