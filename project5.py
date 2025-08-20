#WAP A PROGRAM TO MAKE CONDTIONAL PROGRAM TO CHECK THAT PASSWORD IS STRONG OR NOT
def password_checker():
    user=input("enter password")
    if len(user)<8:
       print("not acceptable")
    elif(user.isalpha() or user.isdigit()):
        print("meadium password TRY TO MIX DIGIT AND LETTER")
    else:
        print("strong password")
password_checker()
    