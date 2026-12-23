# Multi-Crop Disease Detection System (AI/ML)

A final-year B.Tech team project that uses deep learning and machine learning to help farmers detect crop diseases early and make better crop and fertilizer decisions. The system is delivered as a Flask web application.

## Features

### 1. Crop Disease Detection (Deep Learning)
- Upload a photo of a leaf and the system predicts the crop and disease
- Uses a **ResNet9 convolutional neural network (CNN)** built in **PyTorch**
- Classifies **38 classes across 14 crops**, including apple, corn, grape, potato, tomato, pepper, peach and strawberry, covering both diseased and healthy leaves
- Shows a description of the disease along with prevention and treatment advice

### 2. Crop Recommendation (Machine Learning)
- Recommends the most suitable crop from soil nitrogen (N), phosphorus (P), potassium (K), pH and rainfall
- Uses a **Random Forest classifier** (scikit-learn)
- Fetches **live temperature and humidity** for the user's city from the OpenWeatherMap API

### 3. Fertilizer Suggestion
- Compares the soil's N-P-K values with the ideal values for the chosen crop
- Suggests how to correct the nutrient that is most out of balance

## How the Disease Model Was Trained

- **Data split:** 70% training, 15% validation, 15% test (`splitdataset.py`)
- **Data augmentation:** random resized crop, horizontal flip, rotation and color jitter
- **Training:** Adam optimizer with weight decay, StepLR learning-rate scheduler, cross-entropy loss
- **Checkpointing:** the model with the best validation accuracy is saved
- **Evaluation:** classification report and confusion matrix (`train_model.py`)

## Tech Stack

- **Language:** Python
- **Deep learning:** PyTorch, torchvision
- **Machine learning:** scikit-learn (Random Forest)
- **Data:** pandas, NumPy
- **Visualisation:** Matplotlib, Seaborn
- **Web app:** Flask, HTML, CSS
- **API:** OpenWeatherMap

## Project Files

| File | Purpose |
|---|---|
| `app.py` | Flask web app: routes for disease detection, crop recommendation and fertilizer suggestion |
| `train_model.py` | Trains and evaluates the ResNet9 disease-detection model |
| `splitdataset.py` | Splits the leaf image dataset into train, validation and test sets |
| `model2.py` | Trains the Random Forest crop recommendation model |
| `config.py` | Reads the weather API key from an environment variable |
| `*.html` | Web pages for the app |

## How to Run

1. Install the dependencies:
   ```
   pip install flask torch torchvision scikit-learn pandas numpy pillow requests matplotlib seaborn
   ```
2. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api) and set it as an environment variable:
   ```
   set WEATHER_API_KEY=your_key_here        (Windows)
   export WEATHER_API_KEY=your_key_here     (Mac/Linux)
   ```
3. Run the app:
   ```
   python app.py
   ```

**Note:** the trained model files (`models/`), the helper modules (`utils/`) and the image dataset are not included in this repository because of their size.

## Team

This was a team project for our final year of B.Tech in Computer Science and Engineering (2026).

- **Vansh Singh**: [GitHub](https://github.com/VanshSingh0051) · [LinkedIn](https://www.linkedin.com/in/vanshsingh0051/)
- **Vishal Tiwari**: [GitHub](https://github.com/vishalt07)

Original team repository: [vishalt07/Multi-Crop-Disease-Detection-Python-AI-ML-Project.](https://github.com/vishalt07/Multi-Crop-Disease-Detection-Python-AI-ML-Project./tree/main)
