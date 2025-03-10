import streamlit as st
import cv2
import numpy as np
from deepface import DeepFace
from PIL import Image

st.title("Real-Time Human Emotion Detection")
real_time_treaming = st.checkbox("Open your Webcam")
if real_time_treaming:
    cap = cv2.VideoCapture(0)

    stframe = st.empty()

    stop_button = st.button("Stop Streaming")

    while cap.isOpened() and not stop_button:
        ret, frame = cap.read()
        if not ret:
            st.error("Error: Could not read frame.")
            break

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        try:
            emotion_scores = DeepFace.analyze(frame_rgb, actions=["emotion"], enforce_detection=False)
            detected_emotion = max(emotion_scores[0]["emotion"], key=emotion_scores[0]["emotion"].get)

            text = f"Emotion: {detected_emotion}"
            cv2.putText(frame_rgb, text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

        except Exception as e:
            text = "No face detected"
            cv2.putText(frame_rgb, text, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2, cv2.LINE_AA)

        stframe.image(frame_rgb, channels="RGB")

    cap.release()
    cv2.destroyAllWindows()

upload_file = st.file_uploader("Choose an image file",type=['png','jpg','jpeg'])
if upload_file is not None:
    img = Image.open(upload_file)
    img_np = np.array(img)
    st.image(img_np, channels="RGB")

    emotion_scores = emotion_scores = DeepFace.analyze(img_np, actions=["emotion"], enforce_detection=False)
    detected_emotion = max(emotion_scores[0]["emotion"], key=emotion_scores[0]["emotion"].get)
    st.write(f"**Detected Emotion:** {detected_emotion}")