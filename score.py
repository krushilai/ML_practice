data = [
    (15, 0),  # low mpg, not efficient
    (18, 0),  # borderline low
    (20, 1),  # efficient
    (22, 0),  # odd case: not efficient even though mpg is decent
    (25, 1),
    (30, 1)
]

best_threshold = None
best_score = -1


for threshold in range(15, 31, 2):
    score = 0
     
    for x, y in data:
       
        if x > threshold:
            predict = 1
        else:
            predict = 0
        if predict == y:
            score += 1

    if score > best_score:
        best_score = score
        best_threshold = threshold

print(f"Best threshold: {best_threshold} mpg with score {best_score}/{len(data)}")

