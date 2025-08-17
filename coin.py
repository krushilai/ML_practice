data = [(1,0), (2,0), (3,0), (4,1), (5,1), (6,1)]
best_threshold = None
best_correct = -1

for threshold in range(1, 7):
    correct = 0

    for hour, result in data:

        if hour > threshold:
            prediction = 1
        else:
            prediction = 0

        if prediction == result:
            correct += 1

    if correct > best_correct:
        best_correct = correct
        best_threshold = threshold

print(f"Best threshold is: {best_threshold} with {best_correct} correct out of {len(data)}")

        