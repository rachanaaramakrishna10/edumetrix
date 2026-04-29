import pandas as pd
from sklearn.linear_model import LinearRegression

# Load data
data = pd.read_csv("data.csv")

X = data[['StudyHours', 'SleepHours', 'PhoneUsage']]
y = data['Marks']

# Train model
model = LinearRegression()
model.fit(X, y)

# Take user input
study = float(input("Enter study hours: "))
sleep = float(input("Enter sleep hours: "))
phone = float(input("Enter phone usage hours: "))

# Predict
input_data = pd.DataFrame([[study, sleep, phone]],
                          columns=['StudyHours','SleepHours','PhoneUsage'])

prediction = model.predict(input_data)

print("\nPredicted Marks:", round(prediction[0], 2))

# Performance category
if prediction[0] >= 85:
    print("Excellent Performance")
elif prediction[0] >= 70:
    print("Good Performance")
else:
    print("Needs Improvement")

# Advice
if study < 5:
    print("Study more")
if sleep < 6:
    print("Sleep more")
if phone > 4:
    print("Reduce phone usage")

# Insights
print("\nInsights:")
if phone > study:
    print("- Phone usage is higher than study time")
if sleep < 6:
    print("- Low sleep may affect performance")
if study >= 7:
    print("- Strong study habits detected")