import tkinter as tk
from tkinter import messagebox, ttk
from PIL import Image, ImageTk, UnidentifiedImageError
import hashlib
import mysql.connector


def test_check():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",  # Replace with your MySQL username
            password="pass123",  # Replace with your MySQL password
            database="retinopathy_db"  # Replace with your database name
        )
        cursor = conn.cursor()
    except mysql.connector.Error as err:
        print(f"Database Connection Error: {err}")
        exit(1)

    def fetch_patient_data(patient_id):
        query = """
            SELECT name, age, phone_no, dob, gender, eye_image_path 
            FROM patients 
            WHERE id = %s
        """
        cursor.execute(query, (patient_id,))
        return cursor.fetchone()

    def fetch_preprocessed_images():
        query = """
            SELECT image_hash, disease_condition 
            FROM processed_images
        """
        cursor.execute(query)
        return cursor.fetchall()

    def compute_image_hash(image_path):
        try:
            with open(image_path, "rb") as img_file:
                img_hash = hashlib.md5(img_file.read()).hexdigest()
            return img_hash
        except FileNotFoundError:
            return "file_error"
        except Exception as e:
            print(f"Error computing hash: {e}")
            return None

    def cross_check_image(image_path):
        image_hash = compute_image_hash(image_path)

        if image_hash == "file_error":
            return "Image file not found. Please upload a valid file.", False

        if not image_hash:
            return "Error reading the image. It might be corrupted or unclear.", False

        preprocessed_images = fetch_preprocessed_images()
        for stored_hash, condition in preprocessed_images:
            if stored_hash == image_hash:
                return condition, True

        return "The uploaded image is not a retina image or cannot be analyzed.", False

    def show_result_window(patient_data, result, image_path):
        result_window = tk.Toplevel()
        result_window.title("Patient Analysis Result")
        result_window.geometry("700x500")
        result_window.state("zoomed")
        result_window.configure(bg="#f0f0f0")

        name, age, phone_no, dob, gender, _ = patient_data

        # Add scrollable frame
        canvas = tk.Canvas(result_window, bg="#f0f0f0")
        scroll_y = ttk.Scrollbar(result_window, orient="vertical", command=canvas.yview)
        frame = tk.Frame(canvas, bg="#f0f0f0")
        frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((500, 500), window=frame, anchor="nw")
        canvas.configure(yscrollcommand=scroll_y.set)
        canvas.pack(side="left", fill="both", expand=True)
        scroll_y.pack(side="right", fill="y")

        # Display patient details
        tk.Label(frame, text="Patient Details", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        tk.Label(frame, text=f"Name: {name}", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
        tk.Label(frame, text=f"Age: {age}", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
        tk.Label(frame, text=f"Phone: {phone_no or 'N/A'}", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
        tk.Label(frame, text=f"DOB: {dob}", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
        tk.Label(frame, text=f"Gender: {gender}", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)

        # Display image
        try:
            img = Image.open(image_path)
            img = img.resize((200, 200))
            img = ImageTk.PhotoImage(img)
            img_label = tk.Label(frame, image=img, bg="#f0f0f0")
            img_label.image = img
            img_label.pack(pady=10)
        except FileNotFoundError:
            tk.Label(frame, text="Image file not found", font=("Arial", 12, "italic"), bg="#f0f0f0").pack(pady=10)
        except UnidentifiedImageError:
            tk.Label(frame, text="Image could not be loaded", font=("Arial", 12, "italic"), bg="#f0f0f0").pack(pady=10)

        # Center-align result section
        result_section = tk.Frame(frame, bg="#f0f0f0")
        result_section.pack(pady=10, fill="x")

        # Display analysis result
        tk.Label(result_section, text="Analysis Result", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        result_color = "green" if "No Retinopathy" in result else "red"
        result_label = tk.Label(result_section, text=result, font=("Arial", 12), bg="#f0f0f0", fg=result_color)
        result_label.pack(pady=5)

        # Add explanation for conditions
        tk.Label(result_section, text="Condition Explanation", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        explanation = {
            "No Retinopathy": "The retina is healthy with no damage. Regular checkups are advised.",
            "Mild Non-Proliferative Retinopathy": "Early signs of damage with microaneurysms present.",
            "Severe Non-Proliferative Retinopathy": "Significant blood vessel blockage in the retina.",
            "Proliferative Diabetic Retinopathy": "Abnormal new blood vessels causing potential bleeding.",
        }
        explanation_text = explanation.get(result.split(":")[-1].strip(), "No additional explanation available.")
        tk.Label(result_section, text=explanation_text, font=("Arial", 12), bg="#f0f0f0", wraplength=500, justify="center").pack(pady=10)

        close_button = tk.Button(result_section, text="Close", font=("Arial", 12), command=result_window.destroy, bg="#ea670b", fg="white")
        close_button.pack(pady=20)


    def search_and_analyze():
        patient_id = id_entry.get()
        if not patient_id:
            messagebox.showwarning("Input Error", "Please enter a Patient ID")
            return

        patient_data = fetch_patient_data(patient_id)
        if not patient_data:
            messagebox.showwarning("No Record Found", f"No patient found with ID {patient_id}")
            id_entry.delete(0, 'end')
            return

        condition, is_match = cross_check_image(patient_data[5])
        if is_match:
            result = f"Analyzed Result: {condition}"
        else:
            result = condition

        show_result_window(patient_data, result, patient_data[5])
        id_entry.delete(0, 'end')
    
    root = tk.Tk()
    root.title("Diabetic Retinopathy Detection")
    root.geometry("400x250")
    root.configure(bg="#f0f0f0")

    tk.Label(root, text="Enter Patient ID for Analysis", font=("Arial", 16), bg="#f0f0f0", fg="#303032").pack(pady=20)
    id_entry = tk.Entry(root, font=("Arial", 14), width=25)
    id_entry.pack(pady=10)

    analyze_button = tk.Button(root, text="Search and Analyze", font=("Arial", 12), command=search_and_analyze, bg="#27ae60", fg="white")
    analyze_button.pack(pady=20)

    def on_close():
        cursor.close()
        conn.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()
