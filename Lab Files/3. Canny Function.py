import cv2

# Read the image (keep image.jpg in the same folder as this file)
img = cv2.imread("image.jpg")

# Check whether the image is loaded
if img is None:
    print("Error: Image not found!")
else:
    # Convert the image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect the outline using the Canny function
    edges = cv2.Canny(gray, 100, 200)

    # Display the original and outline images
    cv2.imshow("Original Image", img)
    cv2.imshow("Outline Image", edges)

    # Wait for a key press and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
