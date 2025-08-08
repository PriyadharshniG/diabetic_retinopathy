import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

def update_page():
    # Create a new window for updating the database
    update_window = tk.Toplevel()
    update_window.title("Update Patient Record")
    update_window.geometry("600x500")
    update_window.configure(bg="#f0f0f5")

    # Center the window on the screen
    window_width, window_height = 600, 500
    screen_width = update_window.winfo_screenwidth()
    screen_height = update_window.winfo_screenheight()
    position_x = (screen_width - window_width) // 2
    position_y = (screen_height - window_height) // 2
    update_window.geometry(f"{window_width}x{window_height}+{position_x}+{position_y}")

    # Database connection
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="pass123",  # Adjust if you have a password
        database="retinopathy_db"
    )
    cursor = conn.cursor()

    # Heading Label
    heading_label = tk.Label(update_window, text="Update Patient Record", font=("Helvetica", 16, "bold"), bg="#f0f0f5", fg="#333")
    heading_label.pack(pady=10)

    # Frame for Search Section
    search_frame = tk.Frame(update_window, bg="#f0f0f5")
    search_frame.pack(pady=10)
    tk.Label(search_frame, text="Search Patient by ID:", font=("Arial", 12), bg="#f0f0f5").grid(row=0, column=0, padx=5, pady=5, sticky="w")
    search_entry = tk.Entry(search_frame, width=25, font=("Arial", 12))
    search_entry.grid(row=0, column=1, padx=5, pady=5)
    search_button = tk.Button(search_frame, text="Search", command=lambda: search_record(), bg="#0078D7", fg="white", font=("Arial", 10, "bold"))
    search_button.grid(row=0, column=2, padx=5, pady=5)

    # Frame for Patient Details
    form_frame = tk.Frame(update_window, bg="#f0f0f5")
    form_frame.pack(pady=20)

    # Labels and Entry fields for patient details
    labels = ["Name:", "Age:", "Phone Number:", "Date of Birth:", "Gender:", "Eye Image Path:"]
    entries = {}
    for i, label in enumerate(labels):
        tk.Label(form_frame, text=label, font=("Arial", 12), bg="#f0f0f5").grid(row=i, column=0, padx=10, pady=5, sticky="w")
        entry = tk.Entry(form_frame, width=40, font=("Arial", 12))
        entry.grid(row=i, column=1, padx=10, pady=5)
        entries[label] = entry

    name_entry = entries["Name:"]
    age_entry = entries["Age:"]
    phone_entry = entries["Phone Number:"]
    dob_entry = entries["Date of Birth:"]
    gender_entry = entries["Gender:"]
    image_path_entry = entries["Eye Image Path:"]

    # Functions for Search and Update
    def search_record():
        patient_id = search_entry.get()
        if not patient_id:
            messagebox.showerror("Error", "Please enter a valid Patient ID")
            return
        try:
            cursor.execute("SELECT * FROM patients WHERE id = %s", (patient_id,))
            result = cursor.fetchone()
            if result:
                name_entry.delete(0, tk.END)
                name_entry.insert(0, result[1])
                age_entry.delete(0, tk.END)
                age_entry.insert(0, result[2])
                phone_entry.delete(0, tk.END)
                phone_entry.insert(0, result[3])
                dob_entry.delete(0, tk.END)
                dob_entry.insert(0, result[4])
                gender_entry.delete(0, tk.END)
                gender_entry.insert(0, result[5])
                image_path_entry.delete(0, tk.END)
                image_path_entry.insert(0, result[6])
            else:
                messagebox.showerror("Error", "No patient found with the given ID")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")

    def update_record():
        patient_id = search_entry.get()
        name = name_entry.get()
        age = age_entry.get()
        phone = phone_entry.get()
        dob = dob_entry.get()
        gender = gender_entry.get()
        image_path = image_path_entry.get()

        if not patient_id or not name or not age or not phone or not dob or not gender:
            messagebox.showerror("Error", "All fields must be filled")
            return
        try:
            cursor.execute("""
                UPDATE patients 
                SET name=%s, age=%s, phone_no=%s, dob=%s, gender=%s, eye_image_path=%s 
                WHERE id=%s
            """, (name, age, phone, dob, gender, image_path, patient_id))
            conn.commit()
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", "Record updated successfully")
            else:
                messagebox.showerror("Error", "No record found to update")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")

    # Frame for Action Buttons
    button_frame = tk.Frame(update_window, bg="#f0f0f5")
    button_frame.pack(pady=20)
    update_button = tk.Button(button_frame, text="Update Record", command=update_record, bg="#28A745", fg="white", font=("Arial", 10, "bold"))
    update_button.grid(row=0, column=0, padx=10, pady=10)
    close_button = tk.Button(button_frame, text="Close", command=update_window.destroy, bg="#DC3545", fg="white", font=("Arial", 10, "bold"))
    close_button.grid(row=0, column=1, padx=10, pady=10)

    # Cleanup connections on close
    def on_close():
        cursor.close()
        conn.close()
        update_window.destroy()

    update_window.protocol("WM_DELETE_WINDOW", on_close)
