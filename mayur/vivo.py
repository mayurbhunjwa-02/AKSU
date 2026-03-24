import matplotlib.pyplot as plt

subjects = [ " Maths " , " Physics " , " Chemistry " ]
marks = [ 85 , 90 , 70 ]
plt.bar(subjects, marks )
plt.xlabel("subjects")
plt.ylabel("marks")
plt.title("Bar Chart")
plt.show()
