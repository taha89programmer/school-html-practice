def scores(count_score):
    scores=[]
    for i in range(count_score):
        score=float(input("Enter score:"))
        scores.append(score)
    return scores
count_score=int(input("Enter count score:"))
list_scores=scores(count_score)
print(list_scores)