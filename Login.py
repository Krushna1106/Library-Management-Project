def Library():

    import random
    import string
    from pathlib import Path
    import json
    from datetime import datetime
    

    class Login :
        datafile = 'Data.json'
        data = []

        try :
            if Path(datafile).exists():
                with open(datafile) as fs:
                    data = json.load(fs)  #data = json.load(fs.read) this is wrong
            else:
                print("No Such file exists")
        except Exception as err:
            print(f"An Error Occured {err}")

        @classmethod
        def __update(cls): #Updating the dumpy file data in main datafile
            with open(cls.datafile,'w') as fs:
                json.dump(cls.data, fs, indent=4)
                #fs.write(json.dumps(Login.data)) this is wrong
        @staticmethod
        def account_number_generator():
            name = 'LIBR'
            mid = '0'
            last = ''.join(random.choices(string.ascii_uppercase + string.digits ,k=5))
            id = name + mid + last
            return id

        def create_account(self):
            info = {
            "Name" : str(input("Enter Your Name : ")),
            "Age" : int(input("Enter Your Age : ")),
            "Contact No" : input("Enter Your Contact Number : "),
            "Password": int(input("Enter a 4 Digit Password Pin : ")),
            "Library_No" : Login.account_number_generator(),
            "Books" : [] #initialising for books data
            }

            if info['Age'] <= 16 or len(str(info['Password'])) != 4 or len(str(info['Contact No'])) != 10 :
                print("Your Age Should be 16 or above and Generate a Pin of 4 Digits.")
            else:
                Login.data.append(info)
                Login.__update()
                print("Account Created Sucessfully ✅.")
                print(f"Note Down Your Library No {info['Library_No']}")
                print("You Can Login To Your Account !")


        def login(self):
            username = input("Enter Your Library Id : ")
            password = int(input("Enter Your 4-Digit Pin : "))
            
            for user in Login.data :
                if user['Library_No'] == username and user['Password'] == password:
                    print(f"\nWelcome, {user['Name']}!")
                    self.user_menu(user)
                    return

            print("Wrong Data Input")

        def user_menu(self, user):
            while True:
                print("\n1). Issue Book \n"
                      "2). View Issued Books \n"
                      "3). Logout \n")
                
                choice = input("Select a Option From Above : ")

                if choice == '1':
                    self.issue_book(user)
                elif choice == '2':
                    self.view_books(user)
                elif choice == '3':
                    print("Logging out...")
                    break
                else:
                    print("Invalid Option!")

        def issue_book(self, user):
            book = {
                "Book Name": input("Enter Book Name: "),
                "Reg No": input("Enter Your Reg No: "),
                "Date of Issue": input("Enter Date of Issue (YYYY-MM-DD): "),
                "Date of Submission": input("Enter Submission Date (YYYY-MM-DD): ")
            }

            user["Books"].append(book)
            Login.__update()
            print("\n\n✅ Book issued and saved successfully!")

        def view_books(self, user):
            if not user["Books"]:
                print("No books issued yet.")
                return
            print("\n📚 Issued Books:")
            for b in user["Books"]:
                print(f"- {b['Book Name']} | Issued: {b['Date of Issue']} | Return: {b['Date of Submission']}")


    # Account Creation System:
    user = Login()
    print("Welcome To KP's Library \n"
        "Choose The Below Option : \n"
        "1). Create a Account \n"
        "2). Login ")

    response = int(input("Select The Required Operation : "))

    if response == 1 :
        user.create_account()
    elif response == 2 :
        user.login()
    else:
        print("Wrong Input !")


Library()
