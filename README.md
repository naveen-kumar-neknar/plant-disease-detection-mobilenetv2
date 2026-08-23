# Plant-Disease-Detection-Using-Deep-Learning
# 🌿 Efficient Real-Time Plant Disease Detection using MobileNetV2

> An end-to-end AI-powered plant disease detection system that identifies plant diseases from leaf images using **MobileNetV2**, provides prediction confidence and treatment suggestions, stores application data in **MongoDB**, and makes the system accessible through both a **web application and Android mobile application**.

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange?logo=tensorflow)
![Keras](https://img.shields.io/badge/Keras-Model-red?logo=keras)
![MobileNetV2](https://img.shields.io/badge/Model-MobileNetV2-purple)
![Flask](https://img.shields.io/badge/Backend-Flask-black?logo=flask)
![HTML](https://img.shields.io/badge/Frontend-HTML-orange?logo=html5)
![CSS](https://img.shields.io/badge/Frontend-CSS-blue?logo=css3)
![JavaScript](https://img.shields.io/badge/Frontend-JavaScript-yellow?logo=javascript)
![MongoDB](https://img.shields.io/badge/Database-MongoDB-green?logo=mongodb)
![Kotlin](https://img.shields.io/badge/Android-Kotlin-7F52FF?logo=kotlin)
![Android Studio](https://img.shields.io/badge/IDE-Android%20Studio-green?logo=android)
![VS Code](https://img.shields.io/badge/IDE-VS%20Code-blue?logo=visualstudiocode)
![GitHub](https://img.shields.io/badge/Repository-GitHub-black?logo=github)

---

## 📌 Table of Contents

- [🌟 Project Highlights](#-project-highlights)
- [🌱 Project Overview](#-project-overview)
- [🎯 Problem Statement](#-problem-statement)
- [🎯 Objectives](#-objectives)
- [✨ Key Features](#-key-features)
- [👨‍🌾 Use Cases](#-use-cases)
- [🧰 Technology Stack](#-technology-stack)
- [📊 Dataset](#-dataset)
- [🧠 Machine Learning Model](#-machine-learning-model)
- [🔬 Model Training Methodology](#-model-training-methodology)
- [📈 Model Performance](#-model-performance)
- [🔄 Prediction Workflow](#-prediction-workflow)
- [🏗️ System Architecture](#️-system-architecture)
- [🌐 Web Application](#-web-application)
- [📱 Android Application](#-android-application)
- [🗄️ MongoDB Integration](#️-mongodb-integration)
- [🔗 ngrok Integration](#-ngrok-integration)
- [📁 Project Structure](#-project-structure)
- [⚠️ Configuration Before Running](#️-configuration-before-running)
- [💻 Development Environment](#-development-environment)
- [📋 Requirements](#-requirements)
- [🚀 Installation](#-installation)
- [▶️ Running the Web Application](#️-running-the-web-application)
- [📱 Running the Android Application](#-running-the-android-application)
- [🔄 Complete End-to-End Setup](#-complete-end-to-end-setup)
- [🛠️ Troubleshooting](#️-troubleshooting)
- [🔐 Security](#-security)
- [🚀 Future Scope](#-future-scope)
- [👨‍💻 Author](#-author)
- [📄 License](#-license)

---

# 🌟 Project Highlights

| Feature | Details |
|---|---|
| 🤖 AI Model | MobileNetV2 |
| 🌿 Application | Plant Disease Detection |
| 📊 Dataset | New Plant Disease Dataset |
| 🖼️ Dataset Size | Approximately 87,000 images |
| 🏷️ Number of Classes | 38 |
| 🎯 Training Accuracy | **94.91%** |
| ✅ Validation Accuracy | **96.04%** |
| 📉 Training Loss | **0.1581** |
| 📉 Validation Loss | **0.1170** |
| 🧠 Learning Method | Transfer Learning + Fine-Tuning |
| ⚙️ Backend | Flask / Python |
| 🌐 Frontend | HTML + CSS + JavaScript |
| 🔗 Frontend Integration | Flask `app.py` |
| 🗄️ Database | MongoDB |
| 📱 Mobile Application | Android + Kotlin |
| 🔗 Mobile Connectivity | ngrok |
| 💻 Web Development | Visual Studio Code |
| 📓 ML Development | Jupyter Notebook |
| 📱 Android Development | Android Studio |
| 🔧 Version Control | Git + GitHub |

---

# 🌱 Project Overview

Plant diseases are one of the major causes of reduced crop productivity and agricultural losses.

Traditional plant disease identification often depends on manual inspection and expert knowledge. This can be time-consuming and may not always be easily accessible.

This project provides an **AI-powered real-time plant disease detection system** that identifies plant diseases from plant leaf images.

The system allows users to:

- Upload a plant leaf image.
- Capture a plant leaf image using a mobile camera.
- Process the image through the Flask application.
- Use the trained MobileNetV2 model for disease classification.
- Receive the predicted disease.
- View the prediction confidence.
- View a treatment suggestion.
- Store relevant application and scan information in MongoDB.
- Access the system through a web application.
- Access the same system through an Android mobile application.

The project combines:

**Deep Learning + MobileNetV2 + Flask + HTML/CSS/JavaScript + MongoDB + Android + Kotlin + WebView + ngrok**

The goal is to provide an efficient and accessible AI-based plant disease detection solution.

---

# 🎯 Problem Statement

Farmers and other users may not always have immediate access to agricultural experts for identifying plant diseases.

The major problems addressed by this project are:

- Difficulty in identifying plant diseases manually.
- Dependence on expert knowledge.
- Time-consuming disease identification.
- Difficulty accessing AI-based disease detection.
- Need for an efficient image classification model.
- Need for both web and mobile access.
- Need to store user and scan information.

This project addresses these challenges using a Deep Learning-based image classification system.

---

# 🎯 Objectives

The main objectives of the project are:

1. Detect plant diseases automatically from leaf images.
2. Use MobileNetV2 for efficient image classification.
3. Apply image preprocessing.
4. Apply data augmentation.
5. Use transfer learning.
6. Fine-tune the MobileNetV2 model.
7. Generate disease predictions.
8. Provide prediction confidence scores.
9. Provide treatment suggestions.
10. Store user and scan information using MongoDB.
11. Provide a web application.
12. Provide an Android mobile application.
13. Connect the Android application to the locally running Flask application using ngrok during development.

---

# ✨ Key Features

## 🧠 AI-Based Disease Detection

- MobileNetV2-based classification.
- Transfer learning.
- Fine-tuning.
- Image preprocessing.
- Data augmentation.
- 38-class plant disease classification.
- Prediction confidence.
- Treatment suggestions.

## 🌐 Web Application

The web application provides:

- User authentication.
- Plant leaf image upload.
- Disease prediction.
- Confidence score.
- Treatment suggestion.
- Scan history.
- Feedback functionality.

### Frontend Technology

The web frontend is developed using:

- HTML
- CSS
- JavaScript

There is **no separate React or Angular frontend** in this project.

The HTML-based frontend is integrated with the Flask application.

The main application file is:

```text
app.py
```

The Flask application handles the web application and connects the frontend functionality with the machine-learning model and MongoDB.

The general flow is:

```text
Browser
   ↓
Flask Application
   ↓
app.py
   ↓
HTML + CSS + JavaScript
   ↓
MobileNetV2
   ↓
Prediction
   ↓
MongoDB
```

## 📱 Android Application

The Android application provides:

- Kotlin-based Android development.
- Android Studio development.
- WebView integration.
- Camera image capture.
- Gallery image selection.
- Image upload.
- Access to the web application.
- Plant disease detection.

## 🗄️ Database

MongoDB is used for application data such as:

- User information.
- Scan information.
- Scan history.
- Feedback.

## 🔗 Remote Mobile Access

ngrok is used during development to expose the locally running Flask server through an HTTPS URL.

This allows the Android application to access the locally running application.

---

# 👨‍🌾 Use Cases

## Farmers

Farmers can upload or capture a plant leaf image and receive an automated disease prediction.

## Agriculture Experts

Agriculture professionals can use the system as an AI-assisted disease identification tool.

## Agri-Tech Applications

The project can be used as a foundation for smart agriculture applications.

## Mobile Applications

Users can access plant disease detection through an Android application.

## Web Applications

Users can access the system through a browser.

## Research and Education

The project can be used to study:

- Computer Vision.
- Deep Learning.
- Transfer Learning.
- Image Classification.
- MobileNetV2.
- AI-based agriculture systems.

---

# 🧰 Technology Stack

| Category | Technology |
|---|---|
| Programming Languages | Python, Kotlin, JavaScript |
| Machine Learning | TensorFlow / Keras |
| Deep Learning Model | MobileNetV2 |
| Backend | Flask |
| Web Frontend | HTML, CSS, JavaScript |
| Frontend Integration | Flask `app.py` |
| Database | MongoDB |
| Mobile Development | Android Studio + Kotlin |
| Mobile Interface | Android WebView |
| ML Development | Jupyter Notebook |
| Code Editor | Visual Studio Code |
| Remote Access | ngrok |
| Version Control | Git |
| Repository | GitHub |
| Operating System | Windows 10/11 |

---

# 📊 Dataset

## New Plant Disease Dataset

The project uses the **New Plant Disease Dataset** for training and evaluating the plant disease classification model.

### Dataset Information

| Property | Details |
|---|---|
| Dataset | New Plant Disease Dataset |
| Approximate Images | **~87,000** |
| Number of Classes | **38** |
| Image Type | RGB |
| Input Size | **224 × 224 pixels** |
| Training Split | **80%** |
| Validation Split | **20%** |
| Test Data | Separate test folder |
| Organization | Folder-wise classification |
| Categories | Healthy and diseased plant leaves |
| Crop Types | Multiple plant/crop categories |

The dataset contains multiple plant and crop categories with corresponding healthy and diseased leaf images.

---

# 📁 Dataset Structure

The expected local dataset structure is:

```text
plant_dataset/
│
├── train/
│   ├── class_1/
│   ├── class_2/
│   ├── class_3/
│   └── ...
│
├── valid/
│   ├── class_1/
│   ├── class_2/
│   ├── class_3/
│   └── ...
│
└── test/
    ├── class_1/
    ├── class_2/
    ├── class_3/
    └── ...
```

Each class folder contains the corresponding plant leaf images.

## ⚠️ Dataset Availability

The complete dataset is **not included in this GitHub repository** because of its large size.

After cloning the repository, the dataset must be obtained separately and placed in the required local location.

---

# 🧠 Machine Learning Model

## MobileNetV2

The primary Deep Learning architecture used in this project is **MobileNetV2**.

MobileNetV2 was selected because it provides a practical balance between:

- Classification performance.
- Computational efficiency.
- Inference speed.
- Model size.
- Mobile suitability.

This makes MobileNetV2 suitable for a system that needs to support both web-based and mobile-based plant disease detection.

---

# 🔬 Model Training Methodology

The complete machine-learning workflow is:

```text
New Plant Disease Dataset
          ↓
Data Preprocessing
          ↓
Image Resizing
          ↓
Normalization
          ↓
Data Augmentation
          ↓
80/20 Training-Validation Split
          ↓
Pretrained MobileNetV2
          ↓
Transfer Learning
          ↓
Custom Classification Layers
          ↓
Initial Training
          ↓
Fine-Tuning
          ↓
Model Evaluation
          ↓
Model Saving
          ↓
Flask Integration
```

## 1. Dataset Preparation

The New Plant Disease Dataset is used for plant disease classification.

The dataset contains approximately **87,000 images across 38 classes**.

## 2. Image Preprocessing

The images are processed before being passed to the model.

The preprocessing includes:

- Reading images.
- Handling RGB images.
- Resizing images to **224 × 224 pixels**.
- Normalizing image values.

## 3. Data Augmentation

Data augmentation is used to increase the variation of training images.

The training process includes transformations such as:

- Rotation.
- Width shifting.
- Height shifting.
- Shearing.
- Zooming.
- Horizontal flipping.

This helps the model learn more robust visual features.

## 4. Dataset Splitting

The dataset is divided into:

```text
Training   → 80%
Validation → 20%
```

A separate test directory is also maintained.

## 5. Transfer Learning

A pretrained MobileNetV2 network is used as the base model.

Instead of training the complete network from the beginning, pretrained visual features are reused and adapted for plant disease classification.

## 6. Classification Layers

Custom classification layers are added on top of the MobileNetV2 base model.

The final network produces probabilities for the available plant disease classes.

## 7. Initial Training

During the initial training stage, the model learns to classify plant leaf images into the available disease and healthy classes.

## 8. Fine-Tuning

After initial training, selected upper layers of MobileNetV2 are unfrozen.

The model is then fine-tuned using a lower learning rate.

This allows the pretrained features to adapt more specifically to the plant disease dataset.

## 9. Model Evaluation

The model is evaluated using:

- Training accuracy.
- Validation accuracy.
- Training loss.
- Validation loss.
- Prediction confidence.
- Classification performance.

---

# 📈 Model Performance

The trained MobileNetV2 model achieved the following reported results:

| Metric | Result |
|---|---:|
| 🏋️ Training Accuracy | **94.91%** |
| ✅ Validation Accuracy | **96.04%** |
| 📉 Training Loss | **0.1581** |
| 📉 Validation Loss | **0.1170** |
| 🏷️ Number of Classes | **38** |
| 🖼️ Dataset Size | **~87,000 images** |
| 📐 Input Image Size | **224 × 224 pixels** |

## 🏆 Best Reported Accuracy

# **96.04% Validation Accuracy**

The model achieved:

- **94.91% Training Accuracy**
- **96.04% Validation Accuracy**
- **0.1581 Training Loss**
- **0.1170 Validation Loss**

The application uses the trained model to produce:

- Predicted disease.
- Confidence score.
- Treatment suggestion.

---

# 🔄 Prediction Workflow

The complete prediction process is:

```text
User Uploads / Captures Image
              ↓
       Image Preprocessing
              ↓
       Resize to 224 × 224
              ↓
          MobileNetV2
              ↓
      Disease Classification
              ↓
       Prediction Probability
              ↓
        Confidence Score
              ↓
       Treatment Suggestion
              ↓
        Store Scan Data
              ↓
        Display Final Result
```

---

# 🏗️ System Architecture

```text
                         ┌──────────────────┐
                         │       USER       │
                         └────────┬─────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    │                           │
                    ▼                           ▼
          ┌──────────────────┐        ┌──────────────────┐
          │  WEB APPLICATION │        │ ANDROID APP      │
          │                  │        │                  │
          │ HTML/CSS/JS      │        │ Kotlin           │
          │ Flask            │        │ WebView          │
          └────────┬─────────┘        └────────┬─────────┘
                   │                           │
                   └─────────────┬─────────────┘
                                 │
                                 ▼
                       ┌──────────────────┐
                       │   FLASK APP      │
                       │     app.py       │
                       │                  │
                       │ Backend +        │
                       │ Web Frontend     │
                       └────────┬─────────┘
                                │
                  ┌─────────────┴─────────────┐
                  │                           │
                  ▼                           ▼
        ┌──────────────────┐        ┌──────────────────┐
        │    MobileNetV2   │        │     MongoDB      │
        │   Disease Model  │        │                  │
        │                  │        │ User Information │
        │ Classification   │        │ Scan History     │
        │                  │        │ Feedback         │
        └────────┬─────────┘        └──────────────────┘
                 │
                 ▼
        ┌────────────────────┐
        │ Prediction Result  │
        │                    │
        │ Disease            │
        │ Confidence         │
        │ Treatment          │
        └────────────────────┘
```

---

# 🌐 Web Application

The web application is developed using:

- HTML.
- CSS.
- JavaScript.
- Flask.
- Python.

## Important Frontend Architecture

The frontend is **not a separate React or Angular project**.

The frontend is built using:

**HTML + CSS + JavaScript**

and integrated into the Flask application.

The main application file is:

```text
app.py
```

The `app.py` file is the central Flask application where the backend functionality and web frontend integration are handled.

The application flow is:

```text
Browser
   ↓
Flask
   ↓
app.py
   ↓
HTML + CSS + JavaScript
   ↓
Backend Processing
   ↓
MobileNetV2
   ↓
Prediction
   ↓
MongoDB
```

---

# 📱 Android Application

The Android application was developed separately using:

**Android Studio + Kotlin**

The Android project is located inside:

```text
PlantAIApp2/
```

The Android application uses **WebView** to load the web application.

It also provides:

- Camera capture.
- Gallery selection.
- Image upload.
- Web application access.
- Plant disease detection.

---

# 📂 Android Main Activity

The main Android activity is located at:

```text
PlantAIApp2/app/src/main/java/com/example/plantaiapp/MainActivity.kt
```

`MainActivity.kt` handles the Android-side:

- WebView.
- Camera image capture.
- Gallery image selection.
- Image selection functionality.

The WebView loads the URL of the running web application.

---

# 🗄️ MongoDB Integration

MongoDB is used as the database layer of the application.

The system stores application-related information such as:

- User information.
- Scan information.
- Scan history.
- Feedback.

The Flask backend communicates with MongoDB.

The MongoDB connection is configured in:

```text
app.py
```

---

# ⚠️ MongoDB Configuration

If another developer clones this project, they must configure their **own MongoDB connection**.

Do not use another developer's credentials.

## Recommended Configuration

Create a local `.env` file:

```env
MONGO_URI=YOUR_MONGODB_CONNECTION_STRING
```

The actual MongoDB implementation should match the configuration used in `app.py`.

### 🔴 Never upload to GitHub

- MongoDB username.
- MongoDB password.
- MongoDB connection string.
- Database credentials.
- `.env` file.

The `.env` file must remain local.

---

# 🔗 ngrok Integration

## Why is ngrok used?

The Flask application normally runs on the developer's local computer.

For example:

```text
http://localhost:5000
```

The Android phone cannot directly access the developer computer's `localhost`.

ngrok creates an HTTPS tunnel that forwards a public URL to the locally running Flask application.

The communication flow is:

```text
Android Phone
      │
      │ HTTPS
      ▼
   ngrok URL
      │
      ▼
Developer Computer
      │
      ▼
 Flask Application
      │
     app.py
      │
 ┌────┴─────┐
 ▼          ▼
Model     MongoDB
```

---

# ⚠️ Where Should the ngrok URL Be Added?

The ngrok URL is used by the Android application.

Open:

```text
PlantAIApp2/app/src/main/java/com/example/plantaiapp/MainActivity.kt
```

Inside `MainActivity.kt`, the WebView loads the web application URL.

It should look similar to:

```kotlin
webView.loadUrl("YOUR_NGROK_HTTPS_URL")
```

For example:

```kotlin
webView.loadUrl("https://YOUR-NAME.ngrok-free.app")
```

Replace the example URL with the current HTTPS URL generated by ngrok.

---

# 🔄 How to Update the ngrok URL

Every time a new ngrok URL is generated:

### Step 1

Start the Flask application:

```bash
python app.py
```

### Step 2

Keep Flask running.

### Step 3

Open another terminal.

If Flask is running on port `5000`, run:

```bash
ngrok http 5000
```

Use the actual port configured by the Flask application.

### Step 4

Copy the HTTPS URL generated by ngrok.

Example:

```text
https://your-current-url.ngrok-free.app
```

### Step 5

Open:

```text
PlantAIApp2/app/src/main/java/com/example/plantaiapp/MainActivity.kt
```

### Step 6

Find:

```kotlin
webView.loadUrl(...)
```

### Step 7

Replace the old URL with the new ngrok HTTPS URL.

### Step 8

Save the file.

### Step 9

Rebuild and run the Android application.

---

# 🚨 ngrok Security

Never upload:

- ngrok authentication tokens.
- ngrok credentials.
- Private credentials.

Only the temporary public HTTPS URL is used in `MainActivity.kt` during development.

---

# 📁 Complete Project Structure

The repository contains both the machine-learning/web project and the Android project.

```text
plant-disease-detection-mobilenetv2/
│
├── PlantAIApp2/
│   ├── app/
│   │   └── src/
│   │       └── main/
│   │           ├── java/
│   │           │   └── com/
│   │           │       └── example/
│   │           │           └── plantaiapp/
│   │           │               └── MainActivity.kt
│   │           │
│   │           ├── res/
│   │           └── AndroidManifest.xml
│   │
│   ├── gradle/
│   ├── build.gradle.kts
│   ├── gradle.properties
│   ├── gradlew
│   ├── gradlew.bat
│   └── settings.gradle.kts
│
├── app.py
├── class_names.json
├── model_training.ipynb
├── package.json
├── requiremnts.txt
├── training_history.png
├── README.md
└── .gitignore
```

> The complete dataset and sensitive configuration files are not included in the public repository.

---

# ⚠️ Configuration Before Running

If you clone this repository on another computer, configure the following items before running the application.

## 🔴 1. Dataset

Obtain the New Plant Disease Dataset separately.

Place it locally in the required location:

```text
plant_dataset/
├── train/
├── valid/
└── test/
```

The dataset path used in `model_training.ipynb` must match your local dataset location.

---

## 🔴 2. MongoDB

Configure your own MongoDB connection for:

```text
app.py
```

Do not use or upload private database credentials.

---

## 🔴 3. Trained Model

Make sure the trained MobileNetV2 model is available at the path expected by:

```text
app.py
```

If you train the model again, make sure the model-loading path in `app.py` matches the generated model file.

---

## 🔴 4. ngrok

If you want to use the Android application:

1. Start Flask.
2. Start ngrok.
3. Copy the HTTPS URL.
4. Open `MainActivity.kt`.
5. Replace the old URL.
6. Rebuild the Android application.

---

# 💻 Development Environment

## Visual Studio Code

Visual Studio Code was used for:

- Python development.
- Flask development.
- Machine-learning development.
- Jupyter Notebook.
- HTML.
- CSS.
- JavaScript.
- Git and GitHub operations.

The main application file is:

```text
app.py
```

The machine-learning training notebook is:

```text
model_training.ipynb
```

---

## Android Studio

Android Studio was used for:

- Android application development.
- Kotlin development.
- WebView integration.
- Camera integration.
- Gallery integration.
- Android application testing.

The Android project is:

```text
PlantAIApp2/
```

---

# 📋 Requirements

## Software Requirements

- Windows 10/11.
- Python 3.x.
- TensorFlow.
- Keras.
- Flask.
- MongoDB.
- Android Studio.
- Kotlin.
- Visual Studio Code.
- Jupyter Notebook.
- ngrok.
- Git.
- GitHub.

## Hardware Requirements

| Component | Recommended |
|---|---|
| Processor | Intel Core i5 or higher |
| RAM | Minimum 8 GB |
| Recommended RAM | 16 GB |
| Storage | At least 20 GB free |
| Internet | Required for ngrok |
| Android Device | Android 8.0 or above |
| Camera | Required for camera-based image capture |

---

# 🚀 Installation

## Step 1 — Clone the Repository

Open Command Prompt or PowerShell:

```bash
git clone https://github.com/naveen-kumar-neknar/plant-disease-detection-mobilenetv2.git
```

Then:

```bash
cd plant-disease-detection-mobilenetv2
```

---

## Step 2 — Create a Python Virtual Environment

Run:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

---

## Step 3 — Install Python Dependencies

The current repository contains:

```text
requiremnts.txt
```

Install the dependencies:

```bash
pip install -r requiremnts.txt
```

> If the file is renamed to `requirements.txt`, use `pip install -r requirements.txt`.

---

## Step 4 — Add the Dataset

Obtain the New Plant Disease Dataset separately.

Place it inside:

```text
plant_dataset/
```

Make sure the structure is:

```text
plant_dataset/
├── train/
├── valid/
└── test/
```

---

## Step 5 — Train the Model

Open:

```text
model_training.ipynb
```

The notebook can be opened using:

- VS Code with the Jupyter extension.
- Jupyter Notebook.
- JupyterLab.

Run the notebook cells in the required order.

The training pipeline is:

```text
Dataset
   ↓
Preprocessing
   ↓
Data Augmentation
   ↓
MobileNetV2
   ↓
Transfer Learning
   ↓
Initial Training
   ↓
Fine-Tuning
   ↓
Evaluation
   ↓
Model Saving
```

---

## Step 6 — Configure MongoDB

Configure your own MongoDB connection before starting Flask.

Keep the connection credentials private.

---

# ▶️ Running the Web Application

## Step 1 — Activate the Virtual Environment

```bash
venv\Scripts\activate
```

## Step 2 — Start Flask

From the project root:

```bash
python app.py
```

Wait until Flask starts successfully.

The terminal will show the local server address.

For example:

```text
http://127.0.0.1:5000
```

Open the displayed URL in a browser.

---

# 🌐 Test the Web Application

Before running the Android application, test the web application first.

Verify:

1. Application loads correctly.
2. Login/registration works if configured.
3. Plant leaf image upload works.
4. Disease prediction works.
5. Confidence score is displayed.
6. Treatment suggestion is displayed.
7. Scan history works.
8. Feedback works.
9. MongoDB operations work correctly.

Only after the web application works correctly should you connect the Android application.

---

# 📱 Running the Android Application

## Step 1 — Open Android Studio

Open Android Studio.

## Step 2 — Open the Android Project

Open:

```text
PlantAIApp2/
```

## Step 3 — Wait for Gradle Sync

Allow Android Studio to complete Gradle synchronization.

## Step 4 — Connect Android Device

Connect an Android phone or start an Android emulator.

## Step 5 — Start Flask

Keep the Flask application running:

```bash
python app.py
```

## Step 6 — Start ngrok

If Flask is running on port `5000`:

```bash
ngrok http 5000
```

## Step 7 — Copy the HTTPS URL

Copy the HTTPS URL generated by ngrok.

## Step 8 — Open MainActivity.kt

Open:

```text
PlantAIApp2/app/src/main/java/com/example/plantaiapp/MainActivity.kt
```

## Step 9 — Update the WebView URL

Replace the existing URL with the current ngrok HTTPS URL.

Example:

```kotlin
webView.loadUrl("https://YOUR-NAME.ngrok-free.app")
```

## Step 10 — Save

Save `MainActivity.kt`.

## Step 11 — Run

Click **Run ▶** in Android Studio.

## Step 12 — Test

Test:

- Camera.
- Gallery.
- Image selection.
- Image upload.
- Disease prediction.
- Confidence score.
- Treatment suggestion.

---

# 🔄 Complete End-to-End Setup

```text
                 CLONE GITHUB REPOSITORY
                           ↓
                 CREATE PYTHON VENV
                           ↓
                 INSTALL DEPENDENCIES
                           ↓
                    ADD DATASET
                           ↓
                 TRAIN / LOAD MODEL
                           ↓
                  CONFIGURE MONGODB
                           ↓
                     START FLASK
                           ↓
                TEST WEB APPLICATION
                           ↓
                    START NGROK
                           ↓
                 COPY HTTPS URL
                           ↓
             UPDATE MainActivity.kt
                           ↓
                OPEN ANDROID STUDIO
                           ↓
                 RUN ANDROID APP
                           ↓
              CAPTURE / SELECT IMAGE
                           ↓
                   WEBVIEW ACCESS
                           ↓
                  FLASK / app.py
                           ↓
                    MOBILE NETV2
                           ↓
                 DISEASE PREDICTION
                           ↓
              ┌────────────┴────────────┐
              ↓                         ↓
       CONFIDENCE SCORE         TREATMENT SUGGESTION
              │                         │
              └────────────┬────────────┘
                           ↓
                    STORE SCAN DATA
                           ↓
                      SHOW RESULT
```

---

# 📈 Results

The trained MobileNetV2 model achieved:

| Performance Metric | Result |
|---|---:|
| Training Accuracy | **94.91%** |
| Validation Accuracy | **96.04%** |
| Training Loss | **0.1581** |
| Validation Loss | **0.1170** |
| Number of Classes | **38** |
| Dataset Size | **~87,000 images** |
| Input Image Size | **224 × 224 pixels** |

## 🏆 Best Reported Result

### **96.04% Validation Accuracy**

The model successfully performs multi-class plant disease classification and provides a prediction confidence score and treatment suggestion through the application.

---

# 🧪 Example Prediction Flow

```text
Plant Leaf Image
       ↓
Image Preprocessing
       ↓
Resize to 224 × 224
       ↓
MobileNetV2
       ↓
Predicted Disease
       ↓
Confidence Score
       ↓
Treatment Suggestion
       ↓
Final Result
```

---

# 🔐 Security

Security is important when running or deploying this project.

## ❌ Never Commit

- `.env`
- MongoDB passwords.
- MongoDB connection strings.
- API keys.
- ngrok authentication tokens.
- Private credentials.
- Secret keys.

## ✅ Recommended

Use:

- Environment variables.
- `.gitignore`.
- Local configuration files.
- Separate development and production credentials.

Sensitive information should never be published in the public GitHub repository.

---

# 🛠️ Troubleshooting

## ❌ MongoDB Connection Error

Check:

- MongoDB is running or MongoDB Atlas is accessible.
- MongoDB connection string is correct.
- Username is correct.
- Password is correct.
- Network access is configured.
- `app.py` is using the correct configuration.

---

## ❌ Flask Server Not Starting

Check Python:

```bash
python --version
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requiremnts.txt
```

Start Flask:

```bash
python app.py
```

---

## ❌ Android Cannot Connect

Check:

1. Flask is running.
2. ngrok is running.
3. Correct Flask port is exposed.
4. Current ngrok HTTPS URL is being used.
5. `MainActivity.kt` contains the current URL.
6. Android device has internet access.
7. The ngrok URL is active.

---

## ❌ ngrok URL Stopped Working

Start ngrok again:

```bash
ngrok http 5000
```

Copy the new HTTPS URL.

Then update:

```text
PlantAIApp2/app/src/main/java/com/example/plantaiapp/MainActivity.kt
```

Replace the old URL and rebuild the Android application.

---

## ❌ Dataset Not Found

Verify:

```text
plant_dataset/
├── train/
├── valid/
└── test/
```

Also verify the dataset path inside:

```text
model_training.ipynb
```

---

## ❌ Model Not Found

Check the model-loading section inside:

```text
app.py
```

Make sure the trained model exists at the path expected by the application.

---

## ❌ Android Gradle Error

Open:

```text
PlantAIApp2/
```

in Android Studio and allow Gradle synchronization to finish before running the application.

---

# 🚀 Future Scope

The project can be extended with:

- Additional plant disease classes.
- Larger real-world agricultural datasets.
- More advanced Deep Learning architectures.
- Mobile-optimized inference.
- On-device disease detection.
- IoT-based agriculture monitoring.
- Improved treatment recommendations.
- Multilingual support.
- Farmer-focused features.
- Cloud deployment.
- Production API deployment.
- Improved real-time inference.
- Continuous model improvement using newly collected images.

---

# 💡 What This Project Demonstrates

This project combines multiple areas of software development and Artificial Intelligence.

## 🤖 Artificial Intelligence

- Computer Vision.
- Deep Learning.
- Transfer Learning.
- MobileNetV2.
- Image Classification.
- Data Augmentation.
- Fine-Tuning.
- Model Evaluation.

## ⚙️ Backend

- Python.
- Flask.
- Model Inference.
- MongoDB.
- Backend Integration.

## 🌐 Frontend

- HTML.
- CSS.
- JavaScript.
- Flask-based frontend.
- Frontend integrated through `app.py`.

## 📱 Mobile Development

- Android Studio.
- Kotlin.
- WebView.
- Camera.
- Gallery.
- Mobile image upload.

## 🛠️ Development Tools

- Visual Studio Code.
- Jupyter Notebook.
- Android Studio.
- Git.
- GitHub.
- ngrok.

---

# 🌍 End-to-End Technology Flow

```text
                         USER
                          │
               ┌──────────┴──────────┐
               │                     │
               ▼                     ▼
           WEB APP              ANDROID APP
               │                     │
               │                   WebView
               │                     │
               └──────────┬──────────┘
                          │
                          ▼
                    FLASK / app.py
                          │
                 ┌────────┴────────┐
                 │                 │
                 ▼                 ▼
             MobileNetV2        MongoDB
                 │                 │
                 ▼                 ▼
             Prediction      User / Scan /
                 │              Feedback
                 ▼
           Confidence Score
                 │
                 ▼
        Treatment Suggestion
                 │
                 ▼
               RESULT
```

---

# 👨‍💻 Author

## Neknar Naveen Kumar

Computer Science Engineering Student

### 🔗 GitHub

https://github.com/naveen-kumar-neknar

### 🔗 LinkedIn

https://www.linkedin.com/in/neknar-naveen-kumar-2271a23b5

---

# ⭐ Project Repository

### GitHub

https://github.com/naveen-kumar-neknar/plant-disease-detection-mobilenetv2

If you find this project useful, consider giving the repository a ⭐.

---

# 📄 License

No specific open-source license has currently been added to this repository.

If the project is intended to be distributed as open-source software, an appropriate license can be added in the future.
