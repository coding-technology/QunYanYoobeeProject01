# input
user_input = input("Enter scores in format [score1,score2,score3,...]: ")

# Convert into list
score_list = eval(user_input)

# Iterate
for score in score_list:
    if score >= 90:
        grade = "A"
    elif 80 <= score <= 89:
        grade = "b"
    elif 70 <= score <= 79:
        grade = "C"
    elif 60 <= score <= 69:
        grade = "D"
    else:
        grade = "F"

    print(f"Score: {score:.1f}, Grade: {grade}")
