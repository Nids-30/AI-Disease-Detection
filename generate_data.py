import pandas as pd
import random

data = []

for _ in range(1000):  # bigger dataset
    fever = random.randint(0,1)
    cough = random.randint(0,1)
    headache = random.randint(0,1)
    fatigue = random.randint(0,1)
    body_pain = random.randint(0,1)
    nausea = random.randint(0,1)
    vomiting = random.randint(0,1)
    sore_throat = random.randint(0,1)
    chest_pain = random.randint(0,1)

    # Disease logic
    if fever and cough and fatigue and sore_throat:
        disease = "COVID-19"
    elif nausea and vomiting:
        disease = "Food Poisoning"
    elif fever and body_pain and headache:
        disease = "Malaria"
    elif cough and chest_pain:
        disease = "Pneumonia"
    elif fever and nausea and fatigue:
        disease = "Typhoid"
    elif headache and sore_throat:
        disease = "Sinusitis"
    elif cough and chest_pain and not fever:
        disease = "Asthma"
    elif fever and cough:
        disease = "Flu"
    elif headache and not fever:
        disease = "Migraine"
    elif cough and not fever:
        disease = "Cold"
    else:
        disease = "Allergy"

    data.append([
        fever, cough, headache, fatigue, body_pain,
        nausea, vomiting, sore_throat, chest_pain, disease
    ])

df = pd.DataFrame(data, columns=[
    "fever", "cough", "headache", "fatigue", "body_pain",
    "nausea", "vomiting", "sore_throat", "chest_pain", "disease"
])

df.to_csv("dataset.csv", index=False)

print("Dataset created successfully!")