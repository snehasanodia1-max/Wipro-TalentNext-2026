# Project 2: Find the Runner-Up Score

scores = [2, 3, 6, 6, 5]

unique_scores = sorted(set(scores), reverse=True)
runner_up_score = unique_scores[1]

print(runner_up_score)
