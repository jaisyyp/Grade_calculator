def letter_grade(score):
    if score >= 90:
        l= "A"
    elif score>=80 :
        l="B"
    elif score>=70:
        l="C"
    elif score>=60:
        l="D"
    else:
        l="F"
    return l

def is_passing(score):
    if score>=60:
        return True
    else:
        return False

def main():
    score =int(input("Enter your score : "))
    print(f"Score: {score}")
    print(f"Grade: {letter_grade(score)}")
    if is_passing(score):
      print("You passed!")
    else:
      print("You did not pass.")

main()
