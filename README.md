Project Title: Plane Tracker (Computer Vision Object Tracking)
📝 Project Description
An automated target tracking system built with Python and OpenCV that implements advanced real-time computer vision algorithms to track objects across video streams.

The application utilizes a Multi-Instance Learning (MIL) Tracker (TrackerMIL), allowing a user to dynamically select a Region of Interest (ROI) via a graphical interface—such as a specific aircraft or vehicle—and automatically lock onto its movement across variable frames. The system resizes incoming video matrices to maintain processing performance and renders bounding boxes with real-time status overlays ("Locked" vs "LOST!") based on tracker confidence intervals.

🛠️ Tech Stack & Key Concepts Used:
Language: Python

Core Library: OpenCV (cv2)

Algorithms: Multi-Instance Learning Tracking (TrackerMIL_create), Region of Interest (ROI) Matrix Selection

Concepts: Frame resizing, matrix transformation, real-time bounding box rendering, and video stream input/output pipelines.
