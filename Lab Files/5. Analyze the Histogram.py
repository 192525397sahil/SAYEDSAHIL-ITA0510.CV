import cv2
import matplotlib.pyplot as plt


# Function to analyze the histogram based on color levels
def analyze_histogram(img):
    colors = ('b', 'g', 'r')  # OpenCV stores channels as B, G, R
    names = ('Blue', 'Green', 'Red')

    for i, color in enumerate(colors):
        histogram = cv2.calcHist([img], [i], None, [256], [0, 256])
        plt.plot(histogram, color=color, label=names[i])
        print(names[i], "- mean level:", round(float(img[:, :, i].mean()), 2),
              "| most frequent level:", int(histogram.argmax()))

    plt.title("Image Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])
    plt.legend()
    plt.show()


# Read the image (keep image.jpg in the same folder as this file)
img = cv2.imread("image.jpg")

# Check whether the image is loaded
if img is None:
    print("Error: Image not found!")
else:
    analyze_histogram(img)
