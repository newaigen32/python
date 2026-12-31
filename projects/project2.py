maths = 80
science = 75
english = 31
subjects = 3

total = maths + science + english
average = total / subjects
passed = average >= 60 and english >= 35

print("=" * 20)

print("total marks: " + str(total))
print("average marks: " + str(average))
print("passed: " + str(passed))

print("Average ok: " + str(average >= 60))
print("English ok: " + str(english >= 35))