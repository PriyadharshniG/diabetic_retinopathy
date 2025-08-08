import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import mysql.connector
import os


def register_new_user():
    # Create the Registration Page window
    register_window = tk.Toplevel()
    register_window.title("Register New User")
    register_window.geometry("800x500")
    register_window.state("zoomed")
    register_window.configure(bg="black")  # White background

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

    # Title Label
    tk.Label(
        register_window,
        text="Register New Patient",
        font=("Helvetica", 24, "bold"),
        bg="#ffffff",
        fg="#27ae60"
    ).pack(pady=20)

    # Form Frame
    form_frame = ttk.Frame(register_window, padding=20, style="FormFrame.TFrame")
    form_frame.pack(fill="x", expand=True, padx=20, pady=10)

    # Add Labels and Entry Fields
    def add_field(label_text, field_var, field_type="entry", **kwargs):
        label = ttk.Label(form_frame, text=label_text, font=("Helvetica", 14), style="FieldLabel.TLabel")
        label.pack(fill="x", pady=5)
        if field_type == "entry":
            entry = ttk.Entry(form_frame, textvariable=field_var, font=("Helvetica", 14), **kwargs)
            entry.pack(fill="x", pady=5)
            return entry
        elif field_type == "file":
            # For file input, show a disabled entry box and a Browse button
            file_frame = ttk.Frame(form_frame)
            file_frame.pack(fill="x", pady=5)
            file_entry = ttk.Entry(file_frame, textvariable=field_var, font=("Helvetica", 14), state="readonly")
            file_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
            browse_button = ttk.Button(file_frame, text="Browse", command=kwargs['command'], style="Accent.TButton")
            browse_button.pack(side="right")
            return file_entry

    # Variables for form inputs
    name_var = tk.StringVar()
    age_var = tk.StringVar()
    phone_var = tk.StringVar()
    dob_var = tk.StringVar()
    gender_var = tk.StringVar()
    eye_image_path = tk.StringVar()

    # Input fields
    add_field("Name:", name_var)
    add_field("Age:", age_var)
    add_field("Phone:", phone_var)
    add_field("Date of Birth (YYYY-MM-DD):", dob_var)
    add_field("Gender (Male/Female):", gender_var)

    # File input for image
    add_field("Upload Eye Image:", eye_image_path, field_type="file", command=lambda: browse_file(eye_image_path))

    # Function to Browse File
    def browse_file(var):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
        if file_path:
            var.set(file_path)

    # Submit Button
    def register_user():
        name = name_var.get()
        age = age_var.get()
        phone = phone_var.get()
        dob = dob_var.get()
        gender = gender_var.get()
        image_path = eye_image_path.get()

        if not (name and age and phone and dob and gender and image_path):
            messagebox.showwarning("Input Error", "All fields are required")
            return

        try:
            # Save image to a folder
            image_folder = "eye_images"
            os.makedirs(image_folder, exist_ok=True)
            image_filename = os.path.basename(image_path)
            saved_image_path = os.path.join(image_folder, image_filename)

            # Safely move the file
            try:
                os.replace(image_path, saved_image_path)
            except Exception as e:
                messagebox.showerror("File Error", f"Failed to save image: {e}")
                return

            # Insert into database
            query = """
                INSERT INTO patients (name, age, phone_no, dob, gender, eye_image_path)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (name, age, phone, dob, gender, saved_image_path)
            cursor.execute(query, values)
            conn.commit()

            messagebox.showinfo("Success", "Patient registered successfully")
            clear_form()
        except Exception as e:
            messagebox.showerror("Registration Error", f"Error: {e}")

    # Clear Form After Submission
    def clear_form():
        name_var.set("")
        age_var.set("")
        phone_var.set("")
        dob_var.set("")
        gender_var.set("")
        eye_image_path.set("")

    # Register Button
    ttk.Button(register_window, text="Register", command=register_user, style="Accent.TButton").pack(pady=20)

    # Style Enhancements
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Accent.TButton", background="#27ae60", foreground="white", font=("Helvetica", 14, "bold"))
    style.map("Accent.TButton", background=[("active", "#1e8449")])
    style.configure("FieldLabel.TLabel", background="#ffffff", foreground="#333333")
    style.configure("FormFrame.TFrame", background="#ffffff")

    # Close connection on window close
    def on_close():
        cursor.close()
        conn.close()
        register_window.destroy()

    register_window.protocol("WM_DELETE_WINDOW", on_close)
    # register_window.mainloop()


# Main Application or Admin Page Function
# def main_admin_page():
#     # Main admin page logic here
#     pass  # Replace with actual admin page implementation


# Only call `main_admin_page` if necessary, and not from `register_new_user`.
# if __name__ == "__main__":
#     main_admin_page()
