import cv2
import numpy as np
import tensorflow as tf
import time
from urllib.request import urlopen

# Set your ESP32-CAM IP
ESP32_CAM_URL = 'http://192.168.1.106/cam-hi.jpg'  # e.g., http://192.168.1.123/cam-hi.jpg

# Load TensorFlow model
model = tf.keras.applications.MobileNetV2(weights='imagenet')
decode_predictions = tf.keras.applications.mobilenet_v2.decode_predictions
preprocess_input = tf.keras.applications.mobilenet_v2.preprocess_input

while True:
    try:
        # Grab JPEG image from ESP32-CAM
        resp = urlopen(ESP32_CAM_URL)
        image_bytes = np.asarray(bytearray(resp.read()), dtype=np.uint8)
        frame = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

        # Show the captured frame
        display_frame = frame.copy()

        # Preprocess for TensorFlow
        resized = cv2.resize(frame, (224, 224))
        img_array = tf.convert_to_tensor(resized, dtype=tf.float32)
        img_array = tf.expand_dims(img_array, 0)
        img_array = preprocess_input(img_array)

        # Run inference
        preds = model(img_array, training=False)
        top_preds = decode_predictions(preds.numpy())[0]

        # Display top prediction
        label, prob = top_preds[0][1], top_preds[0][2]
        print(f"Detected: {label} ({prob * 100:.2f}%)")

        # Annotate image
        cv2.putText(display_frame, f"{label} {prob:.2f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Animal Detection", display_frame)

        if cv2.waitKey(1000) == ord('q'):
            break

    except Exception as e:
        print("Error:", e)
        time.sleep(1)

cv2.destroyAllWindows()
