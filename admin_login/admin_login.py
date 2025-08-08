import tkinter as tk
from tkinter import messagebox, Menu, ttk
import mysql.connector


# Establish connection to the MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",  # Replace with your MySQL username
    password="pass123",  # Replace with your MySQL password
    database="retinopathy_db"
)
cursor = conn.cursor()

# Function to handle login
def handle_login():
    username = username_entry.get()
    password = password_entry.get()

    # Query to validate the user
    cursor.execute("SELECT * FROM admin_credentials WHERE username = %s AND password = %s", (username, password))
    result = cursor.fetchone()

    if result:
        messagebox.showinfo("Login Success", "Welcome to the Admin Page!")
        root.destroy()
        open_admin_page()
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")


# Function placeholders for menu options
def show_database():
    # Create a new window for displaying the database
    db_window = tk.Toplevel()
    db_window.title("Database Viewer")
    db_window.geometry("900x500")
    db_window.configure(bg="#303032")  # Dark background for a professional look

    # Header Label
    header_label = tk.Label(
        db_window,
        text="Patient Database Viewer",
        font=("Arial", 20, "bold"),
        fg="#27ae60",
        bg="#303032"
    )
    header_label.pack(pady=10)

    # Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="pass123",  # Adjust if you have a password
        database="retinopathy_db"
    )
    cursor = conn.cursor()

    # Fetch data from the patient table
    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()

    # Create a table using Treeview
    columns = ("ID", "Name", "Age", "Phone No", "DOB", "Gender", "Eye Image Path")
    tree = ttk.Treeview(db_window, columns=columns, show="headings", style="Custom.Treeview")
    tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    # Define column headings
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=120, anchor="center")

    # Insert rows into the table
    for row in rows:
        tree.insert("", tk.END, values=row)

    # Add delete functionality
    def delete_record():
        selected_id = delete_entry.get()
        if not selected_id:
            messagebox.showerror("Error", "Please enter a valid ID to delete")
            return

        try:
            # Reconnect to the database in this function
            delete_conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="pass123",  # Adjust if you have a password
                database="retinopathy_db"
            )
            delete_cursor = delete_conn.cursor()

            # Delete record from the database
            delete_cursor.execute("DELETE FROM patients WHERE id = %s", (selected_id,))
            delete_conn.commit()

            if delete_cursor.rowcount > 0:
                messagebox.showinfo("Success", f"Record with ID {selected_id} deleted")
                db_window.destroy()
                show_database()  # Refresh the table
            else:
                messagebox.showerror("Error", f"No record found with ID {selected_id}")

            # Close the delete connection
            delete_cursor.close()
            delete_conn.close()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")

    # Delete section
    delete_frame = tk.Frame(db_window, bg="#303032")
    delete_frame.pack(pady=10)

    delete_label = tk.Label(
        delete_frame,
        text="Enter ID to Delete:",
        font=("Arial", 12),
        fg="white",
        bg="#303032"
    )
    delete_label.pack(side=tk.LEFT, padx=5)

    delete_entry = tk.Entry(delete_frame, width=10)
    delete_entry.pack(side=tk.LEFT, padx=5)

    delete_button = tk.Button(
        delete_frame,
        text="Delete Record",
        command=delete_record,
        bg="#27ae60",
        fg="white",
        font=("Arial", 12),
        padx=10,
        pady=5
    )
    delete_button.pack(side=tk.LEFT, padx=10)

    # Close the main cursor
    cursor.close()

    # Add cleanup for database connection when window is closed
    def on_close():
        conn.close()
        db_window.destroy()

    db_window.protocol("WM_DELETE_WINDOW", on_close)

    # Add Treeview styling
    style = ttk.Style()
    style.configure("Custom.Treeview", background="#444", foreground="white", fieldbackground="#303032")
    style.map("Custom.Treeview", background=[("selected", "#27ae60")])



def register_new_user():
    messagebox.showinfo("Menu Option", "Register New User option clicked!")

def search_by_id():
    messagebox.showinfo("Menu Option", "Search by ID option clicked!")

def test_the_eyes():
    messagebox.showinfo("Menu Option", "Test the Eyes option clicked!")

# Admin Page Function
import tkinter as tk
from tkinter import Menu
from tkinter import messagebox
from update_page import update_page # Import the update_page function
from register_new_user import register_new_user
from search_patient import search_by_id
from ml_model import test_check


def open_admin_page():
    # Create the Admin Page Window
    admin_page = tk.Tk()
    admin_page.title("Admin Page")
    admin_page.geometry("800x500")  # Set a larger window
    admin_page.state("zoomed")  # Start in fullscreen
    admin_page.configure(bg="#303032")  # Developer-like dark background

    # Add a central header
    header_frame = tk.Frame(admin_page, bg="#303032")
    header_frame.pack(pady=20)

    tk.Label(
        header_frame,
        text="Welcome to the Admin Page",
        font=("Arial", 24, "bold"),
        fg="#27ae60",
        bg="#303032"
    ).pack()

    tk.Label(
        header_frame,
        text="Manage patients and analyze results efficiently",
        font=("Arial", 14),
        fg="#666",
        bg="#303032"
    ).pack(pady=5)

    # Create a styled Menu Bar
    menu_bar = Menu(admin_page, bg="#444", fg="white", activebackground="#27ae60", activeforeground="white")

    # Add menu items with proper styling
    menu_bar.add_command(label="Show Database", command=show_database)
    menu_bar.add_command(label="Register New User", command=register_new_user)
    menu_bar.add_command(label="Search by ID", command=search_by_id)
    menu_bar.add_command(label="Test the Eyes", command=test_check)
    menu_bar.add_command(label="Update Record", command=update_page)

    # Configure the menu bar
    admin_page.config(menu=menu_bar)

    # Add a footer
    footer = tk.Label(
        admin_page,
        text="Developed by Priyadahrshni G | Admin Panel",
        font=("Arial", 10),
        fg="#666",
        bg="#303032"
    )
    footer.pack(side="bottom", pady=10)

    # Run the Admin Page loop
    # admin_page.mainloop()

# Placeholder functions for other menu options
# def search_by_id():
#     messagebox.showinfo("Info", "Search by ID functionality is not implemented yet.")

# def test_the_eyes():
#     messagebox.showinfo("Info", "Test the Eyes functionality is not implemented yet.")

# Run the Admin Page


# Create the main login GUI
root = tk.Tk()
root.title("Retinopathy Check-Up")
root.geometry("800x600")  # Start with a larger default size
root.state('zoomed')  # Make the window fullscreen
root.configure(bg="#303032")  # Developer-like dark background

# Main container frame for styling and centering
frame = tk.Frame(root, bg="#303032")
frame.pack(expand=True)

# Welcome text
tk.Label(
    frame,
    text="Welcome to Retinopathy Check-Up",
    font=("Arial", 24, "bold"),
    fg="#27ae60",
    bg="#303032"
).pack(pady=20)

tk.Label(
    frame,
    text="Admin Page",
    font=("Arial", 20, "bold"),
    fg="#ea670b",
    bg="#303032"
).pack(pady=10)

# Username entry
tk.Label(
    frame,
    text="Username:",
    font=("Arial", 16),
    fg="white",
    bg="#303032"
).pack(pady=5)

username_entry = tk.Entry(frame, font=("Arial", 14), width=30, bg="#444", fg="white", relief="flat")
username_entry.pack(pady=10)

# Password entry
tk.Label(
    frame,
    text="Password:",
    font=("Arial", 16),
    fg="white",
    bg="#303032"
).pack(pady=5)

password_entry = tk.Entry(frame, show="*", font=("Arial", 14), width=30, bg="#444", fg="white", relief="flat")
password_entry.pack(pady=10)

# Login button
login_button = tk.Button(
    frame,
    text="Login",
    font=("Arial", 16, "bold"),
    bg="#27ae60",
    fg="white",
    activebackground="#1e8449",
    activeforeground="white",
    relief="flat",
    command=handle_login
)
login_button.pack(pady=20)

# Footer (optional)
tk.Label(
    root,
    text="Developed by Priyadharshni G",
    font=("Arial", 10),
    fg="#666",
    bg="#303032"
).pack(side="bottom", pady=10)

root.mainloop()

# Close the database connection
conn.close()
