## MediaPipe Hand Landmarker
id: mediapipe-hand-landmarker
tags: tracking, mediapipe

What is it?
A model from Google's MediaPipe toolkit that finds a hand in an image and returns 21 landmark points on it, such as fingertips and knuckles.

What does it do in this project?
It turns each webcam frame into 21 points per hand. The cursor, the clicks and the gestures are all calculated from those points.

How does it work?
It runs two models. A palm detector finds where a hand is, then a landmark model places the 21 points. In video and live-stream modes it tracks the hand from frame to frame and only runs the palm detector again when tracking is lost.

Why this and not something else?
It runs in real time on an ordinary CPU, has a Python API, and has an Android version from the same family, which helps later.

Where to look: engine/src/easywork/tracking/hand_landmarker.py

Quick check
Q: How many landmarks does it return for one hand?
A: 21.
Q: What does live-stream mode do when the model is still busy with the previous frame?
A: It drops the new frame so results stay current.

Sources: https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python
