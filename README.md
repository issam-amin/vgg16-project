# Visual Product Search using VGG16

This project is a web-based application that allows users to search for products by uploading an image. It utilizes the VGG16 deep learning model to extract features from images and finds the most similar products from a dataset using cosine similarity.

## Features

*   **Image Upload**: Users can upload an image of a product they are looking for.
*   **Deep Learning Feature Extraction**: Uses the pre-trained VGG16 model (on ImageNet) to extract high-level feature vectors from images.
*   **Similarity Search**: Computes cosine similarity between the uploaded image's features and a database of pre-computed product features.
*   **Visual Results**: Displays the top most similar products found in the database.

## Tech Stack

*   **Backend**: Python, Flask
*   **Machine Learning**: TensorFlow/Keras (VGG16), Scikit-learn (Cosine Similarity), NumPy
*   **Image Processing**: PIL (Python Imaging Library)
*   **Frontend**: HTML, CSS, JavaScript

## Project Structure

*   `app.py`: The main Flask application file handling routes and logic.
*   `templates/index.html`: The frontend HTML template.
*   `static/`: Contains CSS and JavaScript files.
*   `id_and_image_features1.json`: (Large file) Contains pre-computed feature vectors for the product catalog.
*   `formatted_products.json`: Contains detailed product information (names, prices, images, etc.).
*   `uploads/`: Temporary storage for uploaded images.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/issam-amin/vgg16-project.git
    cd vgg16-project
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install flask tensorflow numpy pillow scikit-learn requests
    ```

## Usage

1.  **Run the application:**
    ```bash
    python app.py
    ```

2.  **Open your browser:**
    Go to `http://127.0.0.1:5000/`

3.  **Search:**
    *   Click "Choose File" to upload an image of a product (e.g., a shoe, a bag, etc.).
    *   Click "Search".
    *   The application will display visually similar products from the database.

## How It Works

1.  **Preprocessing**: The uploaded image is resized to 224x224 pixels (required by VGG16).
2.  **Feature Extraction**: The image is passed through the VGG16 model (excluding the top classification layers) to obtain a feature vector.
3.  **Comparison**: This vector is compared against thousands of pre-computed vectors in `id_and_image_features1.json` using cosine similarity.
4.  **Ranking**: The products with the highest similarity scores are retrieved and displayed.

## License

This project is open source and available under the [MIT License](LICENSE).
