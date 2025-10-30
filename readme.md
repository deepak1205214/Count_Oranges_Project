🍊 Count Oranges in Market Image
🎯 Objective

Detect and count the number of oranges present in a market image using object detection with YOLOv8.

🧠 Concept Used

Object Detection – YOLOv8 model to identify and count circular fruit-like objects.

Bounding Box Annotation – Draws rectangles around detected oranges.

Computer Vision – Uses OpenCV for image processing and visualization.

🧩 Algorithm / Steps

Load the pre-trained YOLOv8 model (yolov8n.pt).

Read the input image (oranges_market.jpeg).

Run object detection to identify fruit-like shapes.

Filter out weak detections using a confidence threshold.

Count detected oranges (bounding boxes optional).

Display the total orange count in the console.

⚙️ Requirements

Install the following dependencies before running the project:

pip install ultralytics opencv-python

🗂️ Project Structure
Count_Oranges_Project/
│
├── main.py                 # Main program file
├── requirements.txt        # Required packages
├── README.md               # Documentation file
└── images/
    └── oranges_market.jpeg # Input image

▶️ How to Run

Open the project folder in your terminal.

Run the program:

python main.py


The total number of detected oranges will be displayed in the console.

💡 Output

Displays the total count of oranges in the image.

Bounding boxes (optional) mark detected oranges.

No text overlay is shown on the output image.