# AI Disease Detection App

This project is a simple machine learning-based web application that predicts diseases based on symptoms provided by the user.
It is built using Python, Flask, and basic machine learning techniques.

The user enters symptoms like fever, cough, headache, fatigue, etc., and the system predicts a possible disease based on those inputs.

---

## Features

* Takes symptom inputs from the user
* Predicts diseases such as Flu, Cold, COVID-19, Typhoid, Asthma, etc.
* Displays model accuracy
* Simple and user-friendly interface
* Fast and easy to use

---

## Technologies Used

* Python
* Flask
* Scikit-learn
* Pandas
* HTML and CSS

---

## How It Works

A Decision Tree Classifier is used as the machine learning model.
The model is trained on a dataset generated using Python, where different combinations of symptoms are mapped to diseases.

The dataset is split into training and testing data, and accuracy is calculated to evaluate the model.

---

## How to Run the Project

1. Install required libraries:

```
pip install flask pandas scikit-learn
```

2. Generate dataset:

```
python generate_data.py
```

3. Run the app:

```
python app.py
```

4. Open in browser:

```
http://127.0.0.1:5000/
```

---

## Future Improvements

* Use real medical datasets
* Improve accuracy with advanced models
* Add image-based disease detection
* Convert into a mobile application

---

## Note

This project is created for learning purposes and should not be used for real medical diagnosis.

---

## Author

Nidhi
