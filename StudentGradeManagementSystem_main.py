name = input('Enter your name:')

subjects = int(input('Enter the number of subjects:'))
out_of = int(input('Total number of makrs out of to be calculated: '))

total_marks = 0
for i in range(subjects):
  print('Enter marks for Subject', i+1,':')
  while True:
    marks = float(input())

    if 0 <= marks <= out_of:
        break
    else:
        print("Please enter valid marks.")
  total_marks = marks + total_marks
percentage_of_marks = (total_marks / (subjects*out_of))*100

print('----- RESULT -----')
# the final result..
print('Name: ' + name + '\n' + 'The Total number of Subjects: ' + str(subjects) 
+ '\n' + 'Total marks: ' + str(total_marks) + 
      f'Percentage: {percentage_of_marks:.2f}%')
#grades according to percentage
if percentage_of_marks >= 90: 
  print('grade : A')
elif percentage_of_marks >= 80:
  print('grade : B')
elif percentage_of_marks >= 70:
  print('grade : C')
elif percentage_of_marks >= 60:
  print('grade : D')
elif percentage_of_marks >= 50:
  print('grade : E')
else:
  print('grade : F')
if percentage_of_marks >= 50:
  print('Status : Congratulations you have Passed the exam')
else:
  print('Status : Failed')