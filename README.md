Problem Statement

Digestive problems—such as bloating, reflux, indigestion, and food sensitivities—are extremely common.
However:

Most people struggle to identify which foods or habits cause their symptoms.

There is no simple system that connects daily habits to digestive outcomes.

Early prediction can prevent discomfort, but users rarely track patterns manually.

Gutsense solves this by providing smart, data-driven predictions.


GUTSENSE PROJECT
 What Is Gutsense?

Gutsense is an AI-powered digestive wellness platform that:

Tracks food intake, hydration, sleep, activity, and symptoms

Learns user patterns over time

Predicts possible digestive issues before they occur

Suggests personalized lifestyle and diet improvements


GUTSENSE PROJECT

 System Overview
1. User Inputs

Food

Meal timing

Portion size

Hydration

Sleep hours

Activity level


GUTSENSE PROJECT

2. Machine Learning Model

A Random Forest Classifier trained on a synthetic dataset to predict symptoms.
Why Random Forest?

High accuracy

Good interpretability

Handles both categorical and numerical features

3. Output

Predicted digestive symptom

Custom recommendations for prevention


GUTSENSE PROJECT
 Dataset Design

Gutsense uses a synthetic dataset of 2000+ records containing:

Meal type

Meal time

Portion size

Hydration (liters)

Sleep hours

Activity level

Symptom

Balanced symptom distribution ensures reliable model predictions.


GUTSENSE PROJECT
 Machine Learning Pipeline

Label Encoding for categorical variables

Random Forest Classifier

Train-test split (80/20)

Model predicts symptoms based on lifestyle + food patterns


GUTSENSE PROJECT

 Streamlit App

The project includes a simple, interactive Streamlit web app.

Features:

User-friendly input fields

Instant prediction

Real-time advice

Display of model results and recommendations

Screenshot section included in PPT.


GUTSENSE PROJECT

 Results & Recommendations

Based on user entries, Gutsense:

Predicts potential digestive symptoms

Provides actionable tips such as:

Reduce trigger foods

Improve hydration

Increase sleep

Adjust meal timing


GUTSENSE PROJECT

 Future Enhancements

Integrating real user data

NLP-based food recognition from images

Wearable device integration (hydration, sleep, activity)

Mobile application version


GUTSENSE PROJECT

 Conclusion

Gutsense empowers individuals with data-driven digestive insights.
By tracking daily habits and predicting issues early, the system helps users maintain better gut health and prevent discomfort before it begins.