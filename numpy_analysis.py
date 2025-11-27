from itertools import count

import numpy as np

np.random.seed(40)

marks=np.random.randint(10,101,size=(20,5))
average_by_subject=np.average(marks,axis=0)
average_by_students=np.average(marks,axis=1)
highest_by_subject=np.max(marks,axis=0)
lowest_by_subject=np.min(marks,axis=0)
total_marks=np.sum(marks,axis=1)
topper=np.argmax(total_marks)
pass_fail=marks>=40
pass_count_by_subject=np.sum(pass_fail,axis=0)
difficult_subject=np.argmin(average_by_subject)
rank=np.argsort(-total_marks)

print(f"MARK_SHEET \n{marks}")
print(f"AVERAGE BY SUBJECT : {average_by_subject}")
print(f"AVERAGE BY STUDENTS : {average_by_students}")
print("HIGHEST BY SUBJECT : ",highest_by_subject)
print("LOWEST BY SUBJECT : ",lowest_by_subject)
print("TOPPER OF THE CLASS : ",topper)
print("PASS COUNT PER SUBJECT : ",pass_count_by_subject)
print("DIFFICULT SUBJECT : ",difficult_subject)
print("TOP MARKS OF THE CLASS : \n",rank[:5])