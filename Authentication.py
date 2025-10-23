import AuthenticationValidators
Email = input("Enter your email:")
if AuthenticationValidators.login(Email) == True:#and AuthenticationValidators.email(Email) == True and AuthenticationValidators.length(Email) == True and AuthenticationValidators.special_characters(Email) == True:
    print("Login Successful")
else:
    print("Not correct")    