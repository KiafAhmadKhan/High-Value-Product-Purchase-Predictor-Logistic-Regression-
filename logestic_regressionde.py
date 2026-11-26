##________________________problem statement___________________________##
###'''In an e-comerce company, mangement wants to predict whether a customer will purchase a high
### value poduct based on their age,time spent on the website,
### And weather they have added item to their cart.
### The goal is to optimize marketing strategies by targeting potential coustomer more effectively,
### thereby incresing sales and revenue.'''
import numpy as np 
import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
x= np.array([[10,5, 0], [15,10, 0], [20,15, 1], [25, 30, 0], [30, 40, 1], [20, 35, 0], [35,45, 1]])
y= np.array([1, 0, 1, 0, 1, 0, 1])
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
model2 = LogisticRegression()
model2.fit(x_train, y_train)
accuracy = model2.score(x_test, y_test)
print(accuracy)  
coustomer_name = input("enter coustomer name: ")
coustomer_age = float(input("enter your age: "))
time_spent_on_website = float(input("enter time spent:"))
added_to_cart = float(input("""added to cart 0 or 1('0 for no, 1 for yes'): """))
user_data = np.array([[coustomer_age, time_spent_on_website, added_to_cart]])
prediction = model2.predict(user_data)
if prediction[0] == 1:
    print("coustomer wants to buy the product")
else:
    print("coustomer does not want to buy the product")
    