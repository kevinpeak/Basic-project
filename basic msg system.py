import mysql.connector as contr
from mysql.connector import Error

#Creation of Database-Chatterbox
def create_database_and_tables():
    
    try:
        con=contr.connect(
            host="localhost",  
            user="root",      
            password="Kevin_09092007")
        cur=con.cursor()
    
        cur.execute("Create Database IF NOT EXISTS Chatterbox")
        print("Database Chatterbox already exists or was successfully created.")

              
       #Database- Chatterbox Setup 
        con.database='Chatterbox'
        
       # Creation of Table Users
        cur.execute('''Create Table IF NOT EXISTS Users(
                       Userid INT AUTO_INCREMENT PRIMARY KEY, 
                       Username VARCHAR(50) NOT NULL UNIQUE,
                       Password VARCHAR(50))''')

       # Creation of Table Messages
        cur.execute('''Create Table IF NOT EXISTS Messages(
                       MessageId INT AUTO_INCREMENT PRIMARY KEY,
                       Sender VARCHAR(50),
                       Receiver VARCHAR(50),
                       Message TEXT NOT NULL,
                       Status ENUM("sent", "delivered", "read") DEFAULT "sent",
                       Timestamp DATETIME DEFAULT CURRENT_TIMESTAMP)''')
 
        print("Table 'Users' & 'Messages' has been created successfully!")
    
    except Error as e:
        print(f"Error during database and table creation: {e}") 
    finally:
        if 'cur' in locals() and con.is_connected():
            cur.close()
      
        if 'con' in locals() and con.is_connected():
            con.close()
        

#Registering the user to the database

def registration():
    username=input('Enter Username:')
    password=input('Enter Password(Include letters,digits etc):')
    
    if not username or not password:
       print("Username and Password cannot be empty.")
       return
    
    try:
        con = contr.connect(
              host="localhost",  
              user="root",      
              password="Kevin_09092007",
              database="Chatterbox")
        cur=con.cursor()
        
        cur.execute('Select Username from Users where Username = %s', (username,))
        existing_user = cur.fetchone()

        if existing_user:
            print("❌ Username already exists. Please choose a different username.")
            return
        
        cur.execute('Insert into Users (Username,Password) values (%s,%s)',(username,password))
        con.commit()
        print('✅ User registered successfully! 🎉')
       
    except Error as e:
         print(f"Error during registration: {e}")
    finally:
        if 'cur' in locals() and con.is_connected():
            cur.close()
        if 'con' in locals() and con.is_connected():
            con.close()
  
#for the user logging in
def login():
    username=input('Enter Username:')
    password=input('Enter Password(Include letters,digits etc):')
    
    try:
        con = contr.connect(
              host="localhost",  
              user="root",      
              password="Kevin_09092007",
              database="Chatterbox")
        cur=con.cursor()
              
        cur.execute( 
                    "SELECT Username FROM Users WHERE Username = %s AND Password = %s", 
                      (username,password) )                 
        check = cur.fetchone()

        if check:  
           print(f'WELCOME {check[0]}!')
           return check[0] 
        else:
           print("Invalid username or password")

    except Error as e:
           print(f"Error during login: {e}")
         
    finally:
        if 'cur' in locals() and con.is_connected():
            cur.close()
        if 'con' in locals() and con.is_connected():
            con.close()

# Message from sender to reciever    
def messages(sender):
    while True:
        receiver = input("Enter the receiver's username: ")
        
        if not receiver.strip(): 
            print("❌ Receiver's username cannot be empty.")
            continue
        message = input("Enter your message: ")
        if not message.strip():
            print("❌ Message cannot be empty.") 
            continue
        try:
            con = contr.connect(
                  host="localhost",  
                  user="root",      
                  password="Kevin_09092007",
                  database="Chatterbox")
            cur=con.cursor()
            
            cur.execute("SELECT Username FROM Users WHERE Username = %s",(receiver,))
            receiver_exists = cur.fetchone()
            
            if not receiver_exists:
                print("❌ Receiver username not found in the system. Please try again.")
                continue
        
            cur.execute(
                           "Insert into Messages(Sender,Receiver,Message)values(%s,%s,%s)”,
                             (sender,receiver,message))
            con.commit()
            print(f"✅ Message sent successfully to {receiver}! Status: 'sent'.")
            break
       
        except Error as e:
           print(f"Error during sending message: {e}")

        finally:
           if 'cur' in locals() and con.is_connected():
              cur.close()
           if 'con' in locals() and con.is_connected():
              con.close()
        
# To Update message status to 'delivered'
def Update_to_delivered(receiver):
   
    try:
        con = contr.connect(
              host="localhost",  
              user="root",      
              password="Kevin_09092007",
              database="Chatterbox")
        cur=con.cursor()
        
        cur.execute("SELECT Username FROM Users WHERE Username = %s", (receiver,))
        receiver_exists = cur.fetchone()

       
        if not receiver_exists:
              print(f"❌ Receiver '{receiver}' not found in the system.")
              return
    
        cur.execute(
                 "Update Messages set Status='delivered' where Receiver=%s andStatus='sent' ",(receiver,))
        con.commit()
        rows_affected = cur.rowcount
        
        if rows_affected > 0:
           print(f"✅ {rows_affected} message(s) updated to 'delivered' for {receiver}")
        else:
             print(f "❌ No messages were updated. Ensure the receiver has messages with Status='sent'.")

   
    except Error as e:
        print(f "Error updating status to 'delivered': {e}")

    finally:
        if 'cur' in locals() and con.is_connected():
            cur.close()
        if 'con' in locals() and con.is_connected():
            con.close()

# To update message status to 'read'
def update_to_read(message_id):    
   
    try:
        con = contr.connect(
              host="localhost",  
              user="root",      
              password="Kevin_09092007",
              database="Chatterbox")
        cur=con.cursor()
        
        cur.execute("SELECT * FromMessages WHERE MessageId= %s", (message_id,))
        message = cur.fetchone()
        if not message:
            print(f"❌ No message found with ID {message_id}.")
            return
        
        cur.execute(
                "Update Messages Set Status='read' where MessageId=%s and Status='delivered' ",
                  (message_id ,) )
        con.commit()
        
        cur.execute("SELECT * FROM Messages WHERE MessageId = %s", (message_id,))
        updated_message = cur.fetchone()
        if updated_message and updated_message[4] == 'read':  
            print(f"✅ Message ID {message_id} marked as 'read'.")
        else:
              print(f"❌ Failed to mark Message ID {message_id} as 'read'.")
              print("Check if its status was 'delivered'.")
    except Error as e:
        print(f "Error updating status to 'read': {e}")
    finally:
        if 'cur' in locals() and con.is_connected():
            cur.close()
        if 'con' in locals() and con.is_connected():
            con.close()
            
# To retrieve messages for a user
def get_messages(receiver):
    try:
        con = contr.connect(
             host="localhost",
             user="root",
             password="Kevin_09092007",
             database="Chatterbox")
        cur = con.cursor()
        cur.execute(
                       """SELECT MessageId, Sender, Receiver, Message, Status,Timestamp From
                          Messages Where Receiver = %s OR Sender = %s ORDER BY Timestamp DESC """,
                          (receiver, receiver))
        messages = cur.fetchall()
        if messages:
            print("📩 Messages 📩")
            for msg in messages:
                direction = "From" if msg[1] != receiver else "To"
                counterpart = msg[1] if direction == "From" else msg[2]
                     print(f"ID:{msg[0]},{direction}:{counterpart},Message:{msg[3]},Status:{msg[4]},Time:{msg[5]}")
            else:
                print("No messages found.")

    except Error as e:
        print(f "Error fetching messages: {e}")
    finally:
        if 'cur' in locals() and con.is_connected():
            cur.close()
       if 'con' in locals() and con.is_connected():
            con.close()
  


# MENU PROGRAM 
if __name__ == "__main__":
    print("🚀 Starting the Chatterbox application setup...") 
    try:
        print("🔧 Creating database and tables, please wait...")
        create_database_and_tables()
        print("✅ Database and tables created successfully! Ready to chat. 💬")
   
    except Exception as e:
        print(f"❌ An error occurred during setup: {e}")
    
    finally:
        print("✨ Setup process completed. You can now use Chatterbox. 🎉")

while True:
    print("\n✨ Welcome to Chatterbox ✨")
    print("1. 📝 Register")
    print("2. 🔑 Login")
    print("3. ❌ Exit")
    choice = input("Enter your choice: ")
    
    if choice not in ['1', '2', '3']:
        print("❌ Invalid choice. Please enter 1, 2 or 3.")
        continue

    if choice == '1':
        print("\n🌟 Registration 🌟")
        registration()
    elif choice == '2':
        print("\n🔐 Login 🔐")
        user = login()
        if user:
            print(f"\n🎉 Welcome {user}! Let's get started! 🎉")
            
            while True:
                print("\n Available Actions:")
                print("1. ✉️ Send Message")
                print("2. 📩 View Messages")
                print("3. 🚚 Mark Messages as Delivered")
                print("4. ✅ Mark Messages as Read")
                print("5. 🔓 Logout")
                action = input("Enter your action: ")

                if action == '1':
                    print("\n✉️ Sending Message ✉️")
                    messages(user)
                    
                elif action == '2':
                    print("\n📩 Viewing Messages 📩")
                    get_messages(user)
                    
                elif action == '3':
                    print("\n🚚 Marking Messages as Delivered 🚚")
                    Update_to_delivered(user)
                    
                elif action == '4':
                     while True:
                          message_id = input("\nEnter the Message ID to mark as read: ")
                          if not message_id.isdigit():
                               print("❌ Invalid Message ID. Please enter a numeric value.")
                               continue
                          if int(message_id) <= 0:
                               print("❌ Message ID must be a positive number.")
                               continue
                          update_to_read(int(message_id))
                          print("Updated message details:")
                          try:
                              con= contr.connect(
                                   host="localhost",  
                                   user="root",      
                                   password="Kevin_09092007",
                                   database="Chatterbox")
                              cur=con.cursor()
                              cur.execute("Select * from Messages where MessageId = %s", (message_id,))
                              updated=cur.fetchone()
                              if updated:
                                   print(f"""
                                   ID: {updated[0]}
                                   To: {updated[1]}
                                   From: {updated[2]}
                                   Message: {updated[3]
                                   Status: {updated[4]}
                                   Time: {updated[5]} """)
                              else:
                                   print("❌ No message found with the provided ID.")
                         
                          except Exception as e:
                             print(f "Error retrieving updated message: {e}")
       
                          finally:
                               if 'cur' in locals() and con.is_connected():
                                   cur.close()
                               if 'con' in locals() and con.is_connected():
                                   con.close()
                          break          
                elif action == '5':
                    print("\n🔓 Logged out successfully. See you soon!")
                    break
                else:
                    print("\n❌ Invalid action. Please try again.")                    
        else:
            print("\n❌ Login failed. Please check your credentials.")
            
    elif choice == '3':
         print("\n👋 Exiting Chatterbox. Have a great day!")
         break
