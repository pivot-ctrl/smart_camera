# Smart Camera

A Python application that detects and tracks objects in live video using the YOLO model, saves the detections in a table, and shows the results on a web page.

## What it does

- Detects objects (people, phones, bottles and more) in photos and live webcam video
- Tracks each object with its own ID number
- Saves every detection (time, ID, object) in a CSV file
- Shows the detection log and a bar chart on a Streamlit web page

## Tools used

- Python
- YOLO (Ultralytics), a pretrained model
- OpenCV, for the webcam and the video window
- Pandas, for the data table
- Streamlit, for the web page
- Git and GitHub, for the code

## Files

- `detect.py`: detects objects in a photo
- `webcam.py`: detects objects live from the webcam
- `track.py`: detects and tracks objects with IDs
- `count.py`: tracks objects and saves the log in a CSV file
- `app.py`: the Streamlit web page

## How to run

1. Install the libraries: `python -m pip install ultralytics opencv-python pandas streamlit`
2. Run the live camera: `python count.py` (press Q to stop and save)
3. Show the web page: `python -m streamlit run app.py`

## Live demo

The online page shows the saved detection results:streamlit.app

## Limits

The online page shows saved data because it cannot access a webcam.