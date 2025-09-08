names  = ["Tom", "Jerry", "Spike", "Tyke"]
scores = [88, 79, 93, 72]

student_scores = dict(zip(names, scores))
# print(student_scores)

scorers_above_85 = {k: t for k, t in student_scores.items() if t >85 }
# print(scorers_above_85)

for key in scorers_above_85.keys():
    print(key)