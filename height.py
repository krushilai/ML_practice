data = [
    (150, 0),
    (155, 0),
    (160, 0),
    (165, 1),
    (170, 1),
    (175, 1)
]

best_threshold = None
best_correct = -1

for threshold in range(150, 176, 5):
    tall = 0
     
    for x, y in data:
       
        if x > threshold:
            predict = 1
        else:
            predict = 0
        if predict == y:
            tall += 1

    if tall > best_correct:
        best_correct = tall
        best_threshold = threshold

print(f"Best threshold {best_threshold} cm with {best_correct} correct predictions")