# 🛡️ Fake Media Detector

An AI-powered web application designed to detect potentially fake or misleading digital content including **Text, Images, Audio, and Videos**.

The project uses Machine Learning and Deep Learning concepts to analyze uploaded content and provide a prediction through a simple web interface.

---

## 📌 Project Overview

With the rapid growth of social media and digital content, fake news and manipulated media have become major challenges.

**Fake Media Detector** aims to provide a single platform where users can submit different types of digital content and receive an AI-based prediction.

The system supports:

- 📝 Text / News Detection
- 🖼️ Image Analysis
- 🎵 Audio Analysis
- 🎥 Video Analysis

The application is developed using **Python and Flask** with Machine Learning/AI-based detection modules.

---

## 🚀 Features

### 📝 Fake News / Text Detection
- Accepts text or news content from the user.
- Processes the input using Natural Language Processing (NLP).
- Uses a trained Machine Learning model for classification.
- Predicts whether the given content is potentially **Fake or Real**.

### 🖼️ Image Detection
- Allows users to upload an image.
- Processes the image using an AI-based detection module.
- Generates a prediction based on the trained model.

### 🎵 Audio Detection
- Supports audio file upload.
- Extracts information/features from the audio.
- Provides an AI-based prediction.

### 🎥 Video Detection
- Allows users to upload video files.
- Processes the uploaded media for analysis.
- Generates a detection result.

### 🌐 Web Interface
- Simple and user-friendly interface.
- Built using Flask, HTML and CSS.
- Supports file uploads.
- Displays prediction results directly on the webpage.

---

## 🧠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Flask | Web application framework |
| Machine Learning | Fake content classification |
| NLP | Text/news processing |
| HTML5 | Webpage structure |
| CSS3 | User interface styling |
| JavaScript | Frontend interaction |
| Scikit-learn | Machine Learning model |
| Pickle | Saving/loading trained models |

---

## 🏗️ Project Architecture

```text
                    ┌─────────────────────┐
                    │       User          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Flask Web App     │
                    └──────────┬──────────┘
                               │
             ┌─────────────────┼─────────────────┐
             │                 │                 │
             ▼                 ▼                 ▼
        Text/News           Image             Audio/Video
             │                 │                 │
             ▼                 ▼                 ▼
        NLP + ML          AI Analysis       Media Analysis
             │                 │                 │
             └─────────────────┼─────────────────┘
                               ▼
                    ┌─────────────────────┐
                    │ Detection Result    │
                    │    Fake / Real       │
                    └─────────────────────┘
