import random as ran

data = [
    (2, 6, 0),  # 2 hours study, 6 sleep → fail
    (4, 5, 1),  # 4 study, 5 sleep → pass
    (3, 8, 1),  # 3 study, 8 sleep → pass
    (5, 4, 1),  # 5 study, 4 sleep → pass
    (1, 7, 0)   # 1 study, 7 sleep → fail
]

w1 = 0
w2 = 0
b = 0

for study, sleep, actual in data:
    score = ((w1 * study) + (w2 * sleep)) + b
    if score >= 0:
        prediction = 1
    else:
        prediction = 0
    error = actual - prediction
    print(f"Error: {error}")
    print(f"Prediction: {prediction}")
    w1 += error * study
    w2 += error * sleep
    b  += error


    
