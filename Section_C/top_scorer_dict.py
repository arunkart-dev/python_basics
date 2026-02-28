j = {"a":1,"b":2,"c":5,"d":78}
top_student = None
highrst_marks = -1
for k,v in j.items():
    if v > highrst_marks:
        highrst_marks = v
        top_student = k
print("Top Scorer is : ",top_student, " and marks is : ",highrst_marks)