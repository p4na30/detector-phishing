# Phishing URL Detector (ML-Based CLI)

A cybersecurity tool that leverages **Machine Learning (Random Forest)** to detect potential phishing URLs based on feature extraction and pattern recognition.

![Project Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![ML](https://img.shields.io/badge/Sklearn-RandomForest-orange)

## Overview

This project was developed to bridge the gap between **Cybersecurity** principles and **Data Science**. Unlike traditional blacklist-based detectors, this tool uses a probabilistic model to analyze the *structure* of a URL, allowing it to detect new, previously unseen phishing attempts (Zero-Day potential).

It automatically fetches the latest training datasets using `kagglehub`, eliminating the need for manual data management.

## Demo
![Phishing Detection Demo](demo.png)

## Key Features

* **Real-Time Analysis:** Instant classification of URLs via CLI.
* **Feature Engineering:** Extracts critical data points from raw text:
    * IP Address detection (Regex patterns).
    * URL Length & Depth analysis.
    * Suspicious character counting (`@`, `.`, etc.).
* **Automated Pipeline:** Seamless dataset download and model training upon first launch.
* **Model:** Uses `RandomForestClassifier` for high accuracy and robustness against overfitting.

## Tech Stack

* **Language:** Python 3
* **Machine Learning:** Scikit-learn (sklearn)
* **Data Manipulation:** Pandas
* **Data Source:** Kaggle API (`kagglehub`)

## Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/phishing-url-detector.git](https://github.com/YOUR_USERNAME/phishing-url-detector.git)
    cd phishing-url-detector
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the detector:**
    ```bash
    python main.py
    ```
    *Note: The first run will automatically download the dataset from Kaggle (approx. 50MB).*

## How it Works ( The Logic )

The tool transforms a raw URL string into a numerical vector understandable by the machine learning model.

1.  **Input:** `http://192.168.1.1/login`
2.  **Feature Extraction:**
    * `get_url_length` -> Returns integer.
    * `has_ip_address` -> Returns `1` (True).
    * `count_dots` -> Returns count.
3.  **Prediction:** The trained Random Forest model evaluates these features against 200,000+ learned patterns.
4.  **Output:** Returns `PHISHING` or `LEGITIMATE` with a confidence percentage.

## Author

**Diego Barba**
* Student of Cybersecurity Engineering @ UDG
* Passionate about Network Security, Linux Systems, and AI integration.
* [LinkedIn Profile](LINK_A_TU_LINKEDIN)

---
*Educational project for the GlobalLogic Trainee Program application.*