import streamlit as st
import sqlite3
import pickle
import bz2

# Initialize database
conn = sqlite3.connect('users.db', check_same_thread=False)
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS users 
             (id INTEGER PRIMARY KEY, name TEXT, city TEXT, email TEXT UNIQUE, mobile TEXT, pincode TEXT, password TEXT)''')
conn.commit()

# Admin credentials
ADMIN_EMAIL = 'admin@admin.com'
ADMIN_PASS = 'admin123'

# Sidebar menu
menu = st.sidebar.selectbox("Navigate", ["Home", "Register", "Login"])

# Home page
if menu == "Home":
    st.title("Title Of APP")
    st.image("https://i.pinimg.com/originals/4b/92/a7/4b92a7fcfc1493a0e35eecf82cd1875f.gif", caption="Basic Flow")

# Register page
elif menu == "Register":
    st.title("User Registration")
    with st.form("register_form"):
        name = st.text_input("Name")
        city = st.text_input("City")
        email = st.text_input("Email")
        mobile = st.text_input("Mobile")
        pincode = st.text_input("pin-code")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submitted = st.form_submit_button("Register")
        if submitted:
            if not all([name, city, email, mobile, pincode, password, confirm_password]):
                st.error("Please fill in all fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            else:
                try:
                    c.execute("INSERT INTO users (name, city, email, mobile, pincode, password) VALUES (?, ?, ?, ?, ?, ?)",
                              (name, city, email, mobile, pincode, password))
                    conn.commit()
                    st.success("Registered successfully! Please log in.")
                except sqlite3.IntegrityError:
                    st.error("Email already registered.")
# Sidebar login
if menu == "Login":
    st.sidebar.markdown("### User/Admin Login")
    login_email = st.sidebar.text_input("Email")
    login_password = st.sidebar.text_input("Password", type="password")
    if st.sidebar.checkbox("Login"):
        if login_email == ADMIN_EMAIL and login_password == ADMIN_PASS:
            st.success("Logged in as Admin!")
            st.title("Admin Panel - User Management")
            c.execute("SELECT id, name, city, email, mobile, pincode FROM users")
            users = c.fetchall()
            for user in users:
                user_id, name, city, email, mobile, pincode = user
                st.write(f"**{name}** | {email} | {city} | {mobile} | {pincode}")
                if st.button(f"Delete {email}", key=user_id):
                    c.execute("DELETE FROM users WHERE id=?", (user_id,))
                    conn.commit()
                    
                    st.success(f"User {email} deleted.")
                    st.experimental_return()
        else:
            c.execute("SELECT * FROM users WHERE email=? AND password=?", (login_email, login_password))
            user = c.fetchone()
            if user:
                st.success("Logged in as User!")
                st.title("User Dashboard")
              
                sfile = bz2.BZ2File("model.pkl", 'rb')
                model = pickle.load(sfile)
               
                Age=st.slider("Age", 18, 120)
                Sex= st.selectbox("Gender",['Male', 'Female'])
                CP=st.slider("Chest_Pain", 1, 4)
                BP =st.slider("BP", 94, 200)
                CL =st.slider("CL", 18, 120)
                FB =st.slider("FB", 18, 120)
                EK=st.slider("EK", 18, 120)
                HR =st.slider("HR", 18, 120)
                EG =st.slider("EG", 18, 120)
                ST =st.slider("ST", 18, 120)
                SL =st.slider("SL", 18, 120)
                VF =st.slider("VF", 18, 120)
                TH=st.slider("TH", 18, 120)
                
                if Sex=="Male":
                    Sex=0
                else:
                    Sex=1
                data=[Age,Sex,CP,BP,CL,FB,EK,HR,EG,ST,SL,VF,TH]
                md=st.selectbox("Select Model",["K-Nearest Neighbors", "SVM",
                                             "Decision Tree", "Random Forest",
                                             "Naive Bayes","ExtraTreesClassifier","VotingClassifier"])
               
                if st.button("Predict"):
                    if md=="K-Nearest Neighbors":
                        prd=model[0].predict([data])
                    elif md=="SVM":
                        prd=model[1].predict([data])
                    elif md=="Decision Tree":
                        prd=model[2].predict([data])
                    elif md=="Random Forest":
                        prd=model[3].predict([data])
                    elif md=="Naive Bayes":
                        prd=model[4].predict([data])
                    elif md=="ExtraTreesClassifier":
                        prd=model[5].predict([data])
                    else:
                        prd=model[6].predict([data])
                    st.success(prd)

            else:
                st.error("Invalid credentials.")



