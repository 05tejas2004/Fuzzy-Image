import cv2
import numpy as np
import matplotlib.pyplot as plt
import urllib.request
import os

def get_triangular_membership(x, peak, width_left, width_right):
    """
    Creates a simple triangular membership function.
    x: input value (intensity 0-1)
    peak: the center of the triangle
    width_left/right: how far the triangle spreads
    """
    # Clip values to ensure we don't get negative slopes
    y = np.maximum(0, 1 - np.abs(x - peak) / width_right)
    y = np.where(x < peak, np.maximum(0, 1 - (peak - x) / width_left), y)
    return np.clip(y, 0, 1)

def fuzzy_enhance_image(image_path):
    # 1. Load Image (Grayscale for simplicity)
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    if img is None:
        # Download a sample image if not found (for demo purposes)
        print("Image not found locally. Downloading sample...")
        url = 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=500&q=60'
        urllib.request.urlretrieve(url, 'sample.jpg')
        img = cv2.imread('sample.jpg', cv2.IMREAD_GRAYSCALE)

    # Normalize to 0-1 range for fuzzy logic processing
    normalized_img = img.astype(np.float32) / 255.0
    
    h, w = normalized_img.shape
    output_pixels = np.zeros_like(normalized_img)

    # --- FUZZY LOGIC ENGINE ---
    
    # Define Membership Functions ranges (0.0 to 1.0)
    #    Dark    |    Mid    |   Bright
    #    <---0.3---><---0.5---><---0.7--->

    # Iterate through every pixel
    # Note: In a real app, vectorize this. For clarity, we process conceptually here.
    # To make it fast in numpy, we apply vectorized mathematical rules.
    
    membership_dark = get_triangular_membership(normalized_img, 0.3, 0.3, 0.2)
    membership_bright = get_triangular_membership(normalized_img, 0.7, 0.2, 0.3)
    
    # Simple Rule-based Inference:
    # Rule 1: If Dark, Output should be slightly darker (enhance shadow)
    # Rule 2: If Bright, Output should be slightly brighter (enhance highlights)
    # Rule 3: (Implicit) Else normalize
    
    # This is a simple contrast enhancement formula
    # Enhanced = (Input - 0.5)^2 * constant + Input (Pseudo-Log transform)
    # Let's use the Fuzzy variable to control the intensity of the transform
    
    # Calculate fuzzy "decision"
    # If it's dark, multiply by 1.2. If bright, multiply by 1.2. Mid stays same.
    contrast_factor = 1.0 + (membership_dark * 0.2) + (membership_bright * 0.2)
    
    output_pixels = normalized_img * contrast_factor
    
    # Clip back to 0-1
    output_pixels = np.clip(output_pixels, 0, 1)
    
    # Denormalize to 0-255
    final_img = (output_pixels * 255).astype(np.uint8)

    # Visualization
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(img, cmap='gray')
    plt.title("Original")
    plt.axis('off')
    
    plt.subplot(1, 2, 2)
    plt.imshow(final_img, cmap='gray')
    plt.title("Fuzzy Enhanced")
    plt.axis('off')
    plt.show()

if __name__ == "__main__":
    # Put an image named 'test.jpg' in the folder, or it will download one.
    fuzzy_enhance_image('test.jpg')