import os
import hashlib
import mysql.connector

def compute_image_hash(image_path):
    """
    Generate a hash for the given image file.
    """
    try:
        with open(image_path, "rb") as img_file:
            img_hash = hashlib.md5(img_file.read()).hexdigest()
        return img_hash
    except Exception as e:
        print(f"Error generating hash for {image_path}: {e}")
        return None

def insert_image_into_database(image_path, disease_condition):
    """
    Insert the image hash and other details into the database.
    """
    image_hash = compute_image_hash(image_path)
    if not image_hash:
        print(f"Failed to generate hash for {image_path}. Skipping.")
        return

    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",  # Replace with your MySQL username
            password="pass123",  # Replace with your MySQL password
            database="retinopathy_db"  # Replace with your database name
        )
        cursor = conn.cursor()

        query = """
            INSERT INTO processed_images (image_hash, image_path, disease_condition)
            VALUES (%s, %s, %s)
        """
        cursor.execute(query, (image_hash, image_path, disease_condition))
        conn.commit()
        print(f"Inserted: {image_path} | Hash: {image_hash} | Condition: {disease_condition}")

    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
    finally:
        cursor.close()
        conn.close()

# Example Usage
images = [
    ("C:/Users/HP/Downloads/diabeticretinopathyproject/diabeticretinopathyproject/sampleimages/eye16.png", "Normal Retina"),
    ("C:/Users/HP/Downloads/diabeticretinopathyproject/diabeticretinopathyproject/sampleimages/eye17.png", "Hemorrhage"),
    ("C:/Users/HP/Downloads/diabeticretinopathyproject/diabeticretinopathyproject/sampleimages/eye18.png", "Cotton Wool Spots"),
    ("C:/Users/HP/Downloads/diabeticretinopathyproject/diabeticretinopathyproject/sampleimages/eye20.png", "No Retinopathy"),
    ("C:/Users/HP/Downloads/diabeticretinopathyproject/diabeticretinopathyproject/sampleimages/eye19.png", "Moderate Non-Proliferative Retinopathy"),

    # # Add more image paths and conditions as needed
]

for image_path, condition in images:
    insert_image_into_database(image_path, condition)
