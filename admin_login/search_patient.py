# search_patient.py
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk  # For displaying images
import mysql.connector

def search_by_id():
    # Create search window
    search_window = tk.Toplevel()
    search_window.title("Search Patient by ID")
    search_window.configure(bg="#f7f7f7")  # Light background color

    # Center the search window on the screen
    screen_width = search_window.winfo_screenwidth()
    screen_height = search_window.winfo_screenheight()
    window_width = 500
    window_height = 600
    x_coordinate = (screen_width - window_width) // 2
    y_coordinate = (screen_height - window_height) // 2
    search_window.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    # Database connection
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",  # Replace with your MySQL username
            password="pass123",  # Replace with your MySQL password
            database="retinopathy_db"  # Replace with your database name
        )
        cursor = conn.cursor()
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")
        return

    # Search by ID label
    tk.Label(search_window, text="Enter Patient ID to Search", font=("Arial", 15), bg="#f7f7f7", fg="#27ae60").pack(pady=20)

    # Input field for patient ID
    id_var = tk.StringVar()
    tk.Label(search_window, text="Patient ID:", font=("Arial", 12), anchor="w", bg="#f7f7f7").pack(fill="x", pady=5)
    id_entry = ttk.Entry(search_window, textvariable=id_var, font=("Arial", 12))
    id_entry.pack(fill="x", pady=5)

    # Function to search the database for the patient by ID
    def search_patient():
        patient_id = id_var.get()

        if not patient_id:
            messagebox.showwarning("Input Error", "Please enter a Patient ID")
            return

        try:
            # Query the database for the patient by ID
            query = "SELECT * FROM patients WHERE id = %s"
            cursor.execute(query, (patient_id,))
            result = cursor.fetchone()

            if result:
                # Clear existing details (if any)
                for widget in search_window.winfo_children():
                    if isinstance(widget, ttk.Frame):
                        widget.destroy()

                # Display the patient's details
                name, age, phone, dob, gender, image_path = result[1], result[2], result[3], result[4], result[5], result[6]

                details_frame = ttk.Frame(search_window, padding=20)
                details_frame.pack(fill="x", expand=True)

                tk.Label(details_frame, text=f"Name: {name}", font=("Arial", 12)).pack(fill="x", pady=5)
                tk.Label(details_frame, text=f"Age: {age}", font=("Arial", 12)).pack(fill="x", pady=5)
                tk.Label(details_frame, text=f"Phone: {phone}", font=("Arial", 12)).pack(fill="x", pady=5)
                tk.Label(details_frame, text=f"DOB: {dob}", font=("Arial", 12)).pack(fill="x", pady=5)
                tk.Label(details_frame, text=f"Gender: {gender}", font=("Arial", 12)).pack(fill="x", pady=5)

                # Display the image
                try:
                    img = Image.open(image_path)
                    img = img.resize((200, 200))
                    photo = ImageTk.PhotoImage(img)
                    img_label = tk.Label(details_frame, image=photo)
                    img_label.image = photo
                    img_label.pack(pady=10)
                except Exception as e:
                    tk.Label(details_frame, text=f"Image Error: {str(e)}", font=("Arial", 12), fg="red").pack(pady=10)
            else:
                messagebox.showwarning("No Patient Found", "No patient found with this ID")
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    # Search button
    ttk.Button(search_window, text="Search", command=search_patient, style="Accent.TButton").pack(pady=20)

    # Style Enhancements
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Accent.TButton", background="#27ae60", foreground="white", font=("Arial", 12, "bold"))
    style.map("Accent.TButton", background=[("active", "#1e8449")])

    # Close connection on window close
    def on_close():
        cursor.close()
        conn.close()
        search_window.destroy()

    search_window.protocol("WM_DELETE_WINDOW", on_close)
    search_window.mainloop()
