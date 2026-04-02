# ESP32-CAM-based-animal-recognation
# 🐾 Animal Recognition using ESP32-CAM

## 📖 Overview

Hello, how are you today? Are you an animal lover? If so, you will find this project very interesting.

This project implements a **real-time animal recognition system** using an ESP32-CAM. It combines **Embedded Systems** with **Artificial Intelligence** to create a smart vision-based application.

The ESP32-CAM captures images and streams them over Wi-Fi, while a Python application processes these images using **OpenCV** and **TensorFlow**. A pre-trained deep learning model (**MobileNetV2**) is used to classify animals in real time.

---

## 🚀 Applications

- 🐾 Wildlife monitoring and protection  
- 🚜 Farm automation  
- 🐶 Pet monitoring  
- 🌾 Crop protection  

---

## 🧩 System Architecture

This system is designed for lightweight, real-time animal recognition using embedded hardware and deep learning.

### 🔹 1. Image Capture Layer
- ESP32-CAM captures live images  
- Streams JPEG images over HTTP  
- Endpoint example:
  http://<ESP32_IP>/cam-hi.jpg
  
### 🔹 2. Communication Layer
- Python script fetches images over Wi-Fi  
- Uses HTTP requests to retrieve frames  
- Acts as a bridge between hardware and processing system  

### 🔹 3. Processing Layer
- OpenCV decodes images into arrays  
- Images are resized and preprocessed  
- Prepared for deep learning model input  

### 🔹 4. Inference Layer
- TensorFlow MobileNetV2 performs classification  
- Outputs prediction labels with confidence scores  

### 🔹 5. Display & Output Layer
- Results displayed on live video feed  
- Predictions printed in terminal  
- Optional filtering for animal categories  

---

## 🔄 Workflow

### 1. ESP32-CAM Setup
- Connects to Wi-Fi  
- Starts web server  
- Streams images via HTTP  

### 2. Image Retrieval
- Python script continuously fetches images  
- Converts them into processable format  

### 3. Image Processing
- Resizing and preprocessing  
- Preparing input for the model  

### 4. Animal Recognition
- Model predicts object class  
- Outputs most probable animal label  

### 5. Output Display
- Displays annotated video feed  
- Shows detected animal in terminal  

---

## 🧰 Hardware Requirements

| Component | Quantity |
|----------|--------|
| ESP32-CAM Module | 1 |
| FTDI USB-to-Serial Converter | 1 |
| Jumper Wires | ~5 |
| Micro USB Cable | 1 |

---

## 🔌 Circuit Connections

| ESP32-CAM | FTDI |
|----------|------|
| VCC | 5V |
| GND | GND |
| U0R | TX |
| U0T | RX |
| IO0 | GND (for flashing) |

> ⚠️ After uploading, disconnect IO0 from GND and reset the board.

---

## 💻 Project Files

- `esp32_cam_basic.ino` → ESP32-CAM firmware  
- `animal_recognition.py` → Python detection script  

---

## ⚙️ Setup Instructions

### 1. ESP32-CAM
- Install ESP32 board in Arduino IDE  
- Upload firmware (`esp32_cam_basic.ino`)  
- Open Serial Monitor  
- Copy the IP address  

---

### 2. Python Environment
- Install Python (recommended: Python 3.8 / 3.9)  
- Create a virtual environment  
- Install required libraries (TensorFlow, OpenCV, NumPy)  

---

### 3. Run the Project
- Update ESP32-CAM IP in Python script  
- Run `animal_recognition.py`  
- Ensure both devices are on the same network  

---

## 📸 Results

### Sample Detections

<img width="1201" height="935" alt="Screenshot 2025-10-31 195806" src="https://github.com/user-attachments/assets/f657dac7-f7a3-4712-a4ec-45997bdf842f" />
<img width="1191" height="930" alt="Screenshot 2025-10-31 200451" src="https://github.com/user-attachments/assets/57e0202c-5cea-4e12-a852-f0b0fffc553b" />
<img width="1209" height="942" alt="Screenshot 2025-10-31 200758" src="https://github.com/user-attachments/assets/c73fa1f4-8514-4305-bb95-0bc0526f26e9" />
<img width="1202" height="932" alt="Screenshot 2025-10-31 201105" src="https://github.com/user-attachments/assets/3794fd66-7a69-4d26-ba7f-6a53a9f3d5f0" />
<img width="1188" height="940" alt="Screenshot 2025-10-31 201441" src="https://github.com/user-attachments/assets/3b6866a3-99d9-4de9-89ef-2f49e9f1588f" />

---

## ⚡ Performance Tips

- Ensure good lighting conditions  
- Keep camera stable for better accuracy  
- Use proper resolution for performance balance  
- Run on a system with sufficient processing power  

---

## 🔧 Limitations

- Detection depends heavily on lighting conditions  
- Only recognizes animals present in ImageNet dataset  
- May detect non-animal objects if confidence is high  
- Accuracy depends on image clarity and angle  

---

## 🧪 Testing

- Power up the ESP32-CAM  
- Run the Python script  
- Place animals or images in front of the camera  
- Observe real-time detection  

---

## 🛠️ Troubleshooting

- Check Wi-Fi credentials if ESP32 fails to connect  
- Ensure correct camera model if initialization fails  
- Verify IP address matches between ESP32 and Python script  
- Improve lighting if detection is inaccurate  

---

## 📌 Summary

This project combines **ESP32-CAM**, **OpenCV**, and **TensorFlow MobileNetV2** to create a real-time animal recognition system. It demonstrates how IoT and AI can work together to build intelligent, cost-effective solutions.

---

## 📚 References

- https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers  
- https://github.com/yoursunny/esp32cam  
- https://ftdichip.com/drivers/  
- https://www.theengineeringprojects.com/2020/12/esp32-pinout-datasheet-features-applications.html  

---

## 🤝 Contributing

Contributions are welcome! Feel free to improve performance, add features, or enhance usability.
