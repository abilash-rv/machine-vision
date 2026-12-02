
import cv2
import matplotlib.pyplot as plt
import os

# Get image from current folder
image_path = os.path.join(os.getcwd(), "dog.png")

print("Image path:", image_path)

img = cv2.imread(image_path)

if img is None:
    print("Image not loaded. Check dog.png filename.")
else:
    print("Image loaded successfully!")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    equalized = cv2.equalizeHist(gray)

    gaussian = cv2.GaussianBlur(equalized, (5, 5), 0)

    median = cv2.medianBlur(equalized, 5)

    plt.figure(figsize=(10, 8))

    plt.subplot(2, 2, 1)
    plt.imshow(gray, cmap='gray')
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(equalized, cmap='gray')
    plt.title("Histogram Equalization")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.imshow(gaussian, cmap='gray')
    plt.title("Gaussian Filter")
    plt.axis("off")

    plt.subplot(2, 2, 4)
    plt.imshow(median, cmap='gray')
    plt.title("Median Filter")
    plt.axis("off")

    plt.tight_layout()
    plt.show()
