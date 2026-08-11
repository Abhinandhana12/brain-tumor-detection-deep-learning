Yes 👍 I understand. You want the **README to be much shorter and cleaner**, not a huge 800+ line README. Also, from your screenshot we can use the actual project details shown in your application, including **~79% validation accuracy**.

For a GitHub portfolio, I recommend a README of around **100–150 lines**, not 800+ lines.

### Replace your current `README.md` with this:

````markdown
# 🧠 Brain Tumor Detection Using Deep Learning

A Deep Learning-based web application that detects the presence of a brain tumor from MRI images using a Convolutional Neural Network (CNN).

The project provides a Flask-based web interface where users can upload an MRI scan and receive a Tumor / No Tumor prediction with a confidence score.

> ⚠️ **Disclaimer:** This project is developed for educational and research purposes only. It is not a medical diagnostic system and should not replace professional medical advice.

---

## 📌 Project Overview

Brain tumor detection from MRI scans can be a challenging task that requires medical expertise and careful image analysis.

This project applies Deep Learning and Computer Vision techniques to classify brain MRI images into two categories:

- 🧠 Tumor
- ✅ No Tumor

A custom CNN model is trained on MRI images and integrated into a Flask web application for real-time image prediction.

---

## 🎯 Objectives

- Develop a CNN-based brain tumor classification model.
- Preprocess MRI images for Deep Learning.
- Apply data augmentation to improve model generalization.
- Train and evaluate the CNN model.
- Integrate the trained model with Flask.
- Provide an easy-to-use MRI image upload interface.
- Display prediction and confidence information.

---

## ✨ Features

- MRI image upload
- Tumor / No Tumor classification
- CNN-based Deep Learning model
- Image preprocessing and normalization
- Data augmentation during training
- Prediction confidence score
- Flask web application
- Responsive user interface
- Image preview
- File type validation
- Health-check endpoint

---

## 🏗️ System Workflow

```text
MRI Image
    ↓
Image Upload
    ↓
Image Validation
    ↓
Preprocessing
    ↓
Resize to 96 × 96
    ↓
Normalization
    ↓
CNN Model
    ↓
Sigmoid Prediction
    ↓
Tumor / No Tumor
    ↓
Confidence Score
    ↓
Web Application Result
````

---

## 🧠 CNN Architecture

The project uses a custom Convolutional Neural Network.

```text
Input Image (96 × 96 × 3)
          ↓
Conv2D - 8 Filters
          ↓
MaxPooling
          ↓
Conv2D - 16 Filters
          ↓
MaxPooling
          ↓
Conv2D - 32 Filters
          ↓
MaxPooling
          ↓
Global Average Pooling
          ↓
Dense - 32 Neurons
          ↓
Dropout (0.5)
          ↓
Sigmoid Output
          ↓
Tumor / No Tumor
```

### Model Configuration

| Parameter         | Value                |
| ----------------- | -------------------- |
| Input Size        | 96 × 96 × 3          |
| CNN Filters       | 8, 16, 32            |
| Activation        | ReLU                 |
| Output Activation | Sigmoid              |
| Dropout           | 0.5                  |
| Optimizer         | Adam                 |
| Loss Function     | Binary Cross-Entropy |
| Maximum Epochs    | 60                   |
| Batch Size        | 16                   |

---

## 📂 Dataset

The project uses brain MRI images divided into two classes:

```text
brain_tumor_dataset/
├── no/
└── yes/
```

### Dataset Summary

* **Total Images:** 253
* **Tumor Images:** 155
* **No Tumor Images:** 98
* **Training Split:** 85%
* **Validation Split:** 15%

The dataset is not included in this repository to keep the project lightweight.

---

## 🔄 Image Preprocessing

Before prediction, MRI images are:

1. Converted to RGB.
2. Resized to `96 × 96`.
3. Converted into a NumPy array.
4. Normalized to the range `0–1`.
5. Passed to the trained CNN model.

---

## 🔁 Data Augmentation

Training images are augmented using:

* Rotation
* Width shifting
* Height shifting
* Zoom
* Horizontal flipping

This helps the model learn more robust image features and reduce overfitting.

---

## 📊 Results

The trained model achieved approximately:

**~79% validation accuracy**

The application provides prediction probabilities for both classes.

Example output:

```text
Prediction: Tumor Likely

Tumor Probability: 50.3%
Healthy Probability: 49.7%
Confidence: 50.3%
```

The prediction threshold used by the application is `0.5`.

---

## 🌐 Web Application

The trained model is deployed using **Flask**.

The application allows the user to:

1. Upload an MRI scan.
2. Preview the selected image.
3. Run the analysis.
4. Send the image to the CNN model.
5. View the predicted classification.
6. View confidence and class probabilities.

### Application Preview

![Brain Tumor Detection Application](screenshots/home.png)

> Add your application screenshot to a `screenshots` folder and name it `home.png`.

---

## 🗂️ Project Structure

```text
brain-tumor-detection-deep-learning/
│
├── model/
│   └── brain_tumor_model.h5
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   └── index.html
│
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

* **Python**
* **TensorFlow / Keras**
* **Convolutional Neural Network (CNN)**
* **Flask**
* **NumPy**
* **Pillow**
* **Scikit-learn**
* **HTML**
* **CSS**
* **JavaScript**
* **Git & GitHub**

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/brain-tumor-detection-deep-learning.git
```

### 2. Navigate to the Project

```bash
cd brain-tumor-detection-deep-learning
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Flask application:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

## 🧪 Train the Model

To train the model again, place the dataset in:

```text
dataset/
└── brain_tumor_dataset/
    ├── no/
    └── yes/
```

Then run:

```bash
python train_model.py
```

The trained model will be saved in:

```text
model/brain_tumor_model.h5
```

---

## 🔌 API Endpoints

### Home

```text
GET /
```

Loads the web application.

### Prediction

```text
POST /predict
```

Accepts an MRI image and returns the prediction.

### Health Check

```text
GET /health
```

Checks whether the Flask application is running.

---

## ⚠️ Limitations

* The dataset is relatively small.
* The model is trained from scratch.
* The system performs binary classification.
* The model has not been clinically validated.
* Prediction performance may vary with MRI image quality.
* The application is not intended for medical diagnosis.

---

## 🔮 Future Scope

* Use larger and more diverse MRI datasets.
* Improve accuracy using transfer learning.
* Experiment with VGG16, ResNet, MobileNetV2 and EfficientNet.
* Add multi-class brain tumor classification.
* Implement Grad-CAM for explainable predictions.
* Deploy the application to a cloud platform.
* Optimize the model for faster inference.

---

## 👩‍💻 Author

**Sravani Gongati**

B.Tech – Computer Science and Engineering (Artificial Intelligence)
Marwadi University

---

## ⭐ Conclusion

This project demonstrates the practical application of **Deep Learning, Computer Vision and Flask** for brain MRI image classification.

The combination of a CNN model and a web-based interface provides an end-to-end implementation from **MRI image input to automated classification**.

---

### ⭐ If you found this project useful, consider giving the repository a star!

````

### About your screenshot

Your output looks good for the **project demonstration**. The UI clearly shows:

- MRI image input
- Tumor prediction
- Confidence: **50.3%**
- Tumor probability: **50.3%**
- Healthy probability: **49.7%**
- Validation: **~79%**
- CNN architecture information

One thing I would **not** put in the README as a fixed example is `50.3%` as if it proves the model is accurate. That's just the prediction for that particular uploaded MRI. The **~79% validation accuracy** is the model-level result.

### And yes — remove the huge README

You don't need the 850-line version. **The shorter version above is much better for GitHub and recruiters.** It gives enough technical information without making the repository difficult to read.

For your GitHub, I'd also recommend adding your screenshot like this:

```text
brain-tumor-detection-deep-learning/
│
├── screenshots/
│   └── home.png
│
├── model/
├── static/
├── templates/
├── app.py
├── train_model.py
├── requirements.txt
└── README.md
````

