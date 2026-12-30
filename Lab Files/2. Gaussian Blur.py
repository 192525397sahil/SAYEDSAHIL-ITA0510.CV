import cv2

# Read the image (keep image.jpg in the same folder as this file)
img = cv2.imread("image.jpg")

# Check whether the image is loaded
if img is None:
    print("Error: Image not found!")
else:
    # Apply Gaussian Blur
    blur = cv2.GaussianBlur(img, (15, 15), 0)

    # Display the original and blurred images
    cv2.imshow("Original Image", img)
    cv2.imshow("Gaussian Blur Image", blur)

    # Wait for a key press and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
