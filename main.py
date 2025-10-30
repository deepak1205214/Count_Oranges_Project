from ultralytics import YOLO
import cv2

# Load YOLOv8 model
model = YOLO("yolov8n.pt")  # or yolov8s.pt for better accuracy

# Load image
image_path = "images/oranges_market.jpeg"  # change extension if needed
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError("❌ Could not load image. Check your path and file type.")

# Run detection
results = model(image)

# Count detections
detected = 0
for box in results[0].boxes:
    x1, y1, x2, y2 = map(int, box.xyxy[0])
    conf = float(box.conf[0])
    if conf > 0.3:
        detected += 1
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

print(f"🍊 Total Oranges Detected: {detected}")

cv2.imshow("Detected Oranges", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
