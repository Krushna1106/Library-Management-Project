import streamlit as st
import json
import random
import string
from pathlib import Path
from datetime import datetime

# ---------------------- CLASS DEFINITION ----------------------
class Login:
    datafile = 'Data.json'
    data = []

    # Load existing data
    try:
        if Path(datafile).exists():
            with open(datafile) as fs:
                data = json.load(fs)
        else:
            st.warning("No existing data file found. A new one will be created.")
    except Exception as err:
        st.error(f"⚠️ Error loading data: {err}")

    @classmethod
    def __update(cls):
        """Update JSON database"""
        with open(cls.datafile, 'w') as fs:
            json.dump(cls.data, fs, indent=4)

    @staticmethod
    def account_number_generator():
        """Generate unique Library ID"""
        prefix = 'LIBR'
        mid = '0'
        suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        return prefix + mid + suffix

    def create_account(self, name, age, contact, password):
        """Create new library account"""
        if age < 16 or len(str(password)) != 4 or len(str(contact)) != 10:
            st.error("⚠️ Age must be 16+ and password must be a 4-digit number.")
            return False

        info = {
            "Name": name,
            "Age": age,
            "Contact No": contact,
            "Password": int(password),
            "Library_No": Login.account_number_generator(),
            "Books": []
        }

        Login.data.append(info)
        Login.__update()
        st.success("✅ Account Created Successfully!")
        st.info(f"Your Library ID: **{info['Library_No']}** — keep it safe for login.")
        return True

    def login(self, username, password):
        """User login"""
        for user in Login.data:
            if user['Library_No'] == username and user['Password'] == int(password):
                st.success(f"🎉 Welcome, {user['Name']}!")
                return user
        st.error("❌ Invalid Library ID or Password.")
        return None

    def issue_book(self, user, book_name, reg_no, issue_date, return_date):
        """Issue a book"""
        book = {
            "Book Name": book_name,
            "Reg No": reg_no,
            "Date of Issue": issue_date,
            "Date of Submission": return_date
        }
        user["Books"].append(book)
        Login.__update()
        st.success("✅ Book issued successfully!")

    def view_books(self, user):
        """Display user's issued books"""
        if not user["Books"]:
            st.info("📭 No books issued yet.")
        else:
            st.subheader("📚 Your Issued Books")
            for b in user["Books"]:
                st.write(f"**{b['Book Name']}** — Issued: {b['Date of Issue']} | Return: {b['Date of Submission']}")


# ---------------------- STREAMLIT INTERFACE ----------------------

def main():
    st.set_page_config(page_title="📖 KP's Library", page_icon="📚", layout="centered")
    st.title("📖 KP's Library Management System")

    menu = ["🏠 Home", "🧑‍💻 Create Account", "🔐 Login"]
    choice = st.sidebar.selectbox("Navigation", menu)

    user_obj = Login()

    if choice == "🏠 Home":
        st.markdown("""
        ### Welcome to KP's Digital Library 📚  
        Manage your book records easily — create accounts, issue books, and view them anytime!  
        """)

    elif choice == "🧑‍💻 Create Account":
        st.subheader("📝 Register a New Library Account")
        name = st.text_input("Enter Your Name")
        age = st.number_input("Enter Your Age", min_value=10, max_value=100, step=1)
        contact = st.text_input("Enter Your Contact Number")
        password = st.text_input("Create a 4-Digit PIN", type="password")

        if st.button("Create Account"):
            if name and contact and password:
                user_obj.create_account(name, age, contact, password)
            else:
                st.warning("⚠️ Please fill all the fields.")

    elif choice == "🔐 Login":
        st.subheader("🔑 Login to Your Account")
        username = st.text_input("Enter Your Library ID")
        password = st.text_input("Enter Your 4-Digit PIN", type="password")

        if st.button("Login"):
            user = user_obj.login(username, password)
            if user:
                st.session_state['user'] = user

        if 'user' in st.session_state:
            user = st.session_state['user']
            st.success(f"Logged in as: {user['Name']}")
            st.markdown("---")

            action = st.radio("Choose an Action", ["📘 Issue Book", "📚 View Issued Books", "🚪 Logout"])

            if action == "📘 Issue Book":
                book_name = st.text_input("Enter Book Name")
                reg_no = st.text_input("Enter Your Reg No")
                issue_date = st.date_input("Date of Issue", datetime.now())
                return_date = st.date_input("Submission Date")
                if st.button("Issue Book"):
                    user_obj.issue_book(user, book_name, reg_no, str(issue_date), str(return_date))

            elif action == "📚 View Issued Books":
                user_obj.view_books(user)

            elif action == "🚪 Logout":
                del st.session_state['user']
                st.info("Logged out successfully.")


if __name__ == "__main__":
    main()


#new terminal : paste : streamlit run library_app.py
