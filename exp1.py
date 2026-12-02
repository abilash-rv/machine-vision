
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read downloaded image
frame = cv2.imread(r"D:\abiml\dog.png")

if frame is not None:
    # Save the image
    cv2.imwrite("captured_image.jpg", frame)

    # Find image height and width
    height, width = frame.shape[:2]
    print("Width:", width)
    print("Height:", height)

    # Create Camera Matrix
    camera_matrix = np.array([
        [width, 0, width/2],
        [0, width, height/2],
        [0, 0, 1]
    ])

    print("\nCamera Matrix:")
    print(camera_matrix)

    # Convert BGR to RGB
    image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Display image
    plt.imshow(image_rgb)
    plt.title("Downloaded Image")
    plt.axis("off")
    plt.show()

else:
    print("Unable to load image. Check the image path.")
