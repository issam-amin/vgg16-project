from flask import Flask, request, render_template, jsonify
import numpy as np
import json
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.vgg16 import VGG16, preprocess_input
from PIL import Image
import io
import os
import requests
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load the pre-trained VGG16 model
base_model = VGG16(weights='imagenet', include_top=False)
model = tf.keras.Model(inputs=base_model.input, outputs=base_model.output)

# Load the product image features data
with open('id_and_image_features.json', 'r') as file:
    id_and_features = json.load(file)

# Convert features into a NumPy array for fast comparison
product_ids = [item["id"] for item in id_and_features]
product_features = np.array([item["image_features"] for item in id_and_features])

# Load the detailed product information
with open('formatted_products.json', 'r') as file:
    product_details = json.load(file)

# Ensure the uploads directory exists
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Function to load and preprocess image from URL
def load_image_from_url(img_url):
    try:
        response = requests.get(img_url, stream=True)
        if response.status_code == 200:
            img = Image.open(io.BytesIO(response.content))
            img = img.resize((224, 224))  # VGG16 expects 224x224 images
            img_array = np.array(img)
            return img_array
    except Exception as e:
        print(f"Failed to load image: {e}")
    return None

# Function to extract image features using VGG16
def extract_image_features(img):
    img_array = np.expand_dims(img, axis=0)  # Add batch dimension
    img_array = preprocess_input(img_array)
    features = model.predict(img_array)
    return features.flatten()

# Function to compute similarity between input features and stored product features
def find_similar_products(input_features):
    # Compute cosine similarity between the input image features and stored product features
    similarities = cosine_similarity([input_features], product_features)
    # Get the indices of the most similar products (top 5 in this case)
    similar_indices = similarities[0].argsort()[-20:][::-1]
    similar_products = [{"id": product_ids[i], "similarity": float(similarities[0][i])} for i in similar_indices]
    return similar_products

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    if 'file' not in request.files:
        print("No file part in the request")
        return jsonify({"error": "No file part"})
    
    file = request.files['file']
    
    if file.filename == '':
        print("No selected file")
        return jsonify({"error": "No selected file"})
    
    try:
        # Save the file to the uploads directory
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)
        print(f"File saved to {file_path}")

        # Read the image and extract features
        img = Image.open(file_path)
        img = img.resize((224, 224))  # Resize image to 224x224
        img_array = np.array(img)
        features = extract_image_features(img_array)
        print(f"Extracted features: {features[:10]}...")  # Debug: print first 5 features

        # Find similar products
        similar_products = find_similar_products(features)
        print(f"Similar products: {similar_products}")  # Debug: print similar products

        # Get detailed product information for similar products
        detailed_similar_products = [prod for prod in product_details if prod['id'] in [sp['id'] for sp in similar_products]]

        return jsonify(detailed_similar_products)
    except Exception as e:
        print(f"Error processing image: {e}")
        return jsonify({"error": "Error processing image"})

if __name__ == '__main__':
    app.run(debug=True)
