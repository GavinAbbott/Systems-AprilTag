from dt_apriltags import Detector

# Choose the tag family you need (commonly "tag36h11")
detector = Detector(families="tag36h11")

# Example: detecting tags in a grayscale image
import cv2

image = cv2.imread("mosaic.png", cv2.IMREAD_GRAYSCALE)
results = detector.detect(image)

for r in results:
    print(f"ID: {r.tag_id}, Center: {r.center}, Corners: {r.corners}")