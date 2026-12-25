def get_marks():
  name = input("enter student name:")

  s1=int(input("enter subject 1 marks:"))
  s2=int(input("enter subject 2 marks :"))
  s3=int(input("enter subject 3 marks:"))
  s4=int(input("enter subject 4 marks:"))
  s5=int(input("enter subject 5 marks:"))

  return name,s1,s2,s3,s4,s5

def calculate_total(s1,s2,s3,s4,s5):
  return s1+s2+s3+s4+s5

def calculate_percentage(total):
  return total/5

def display_result(name,total,percentage):
  print("\n--STUDENT RESULT --")
  print("NAME:", name)
  print("TOTAL_MARKS:",percentage,"%")

  if percentage >=35:
    print("RESULT:PASS")
  else:
    print("RESULT:FAIL")

name,s1,s2,s3,s4,s5=get_marks()

total=calculate_total(s1,s2,s3,s4,s5)

percentage=calculate_percentage(total)

display_result(name,total,percentage)
