import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Step 1: Get Data
data = pd.read_csv("MarvellousInfosystems_PlayPredictor.csv")

# Step 2: Clean and Prepare Data
le_weather = LabelEncoder()
le_temp = LabelEncoder()
le_play = LabelEncoder()

data['Weather'] = le_weather.fit_transform(data['Weather'])
data['Temperature'] = le_temp.fit_transform(data['Temperature'])
data['Play'] = le_play.fit_transform(data['Play'])

# Step 3: Train Data
X = data[['Weather','Temperature']]
y = data['Play']

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X,y)

# Step 4: Test Data
weather = "Sunny"
temperature = "Cool"

weather_encoded = le_weather.transform([weather])
temp_encoded = le_temp.transform([temperature])

test_data = [[weather_encoded[0], temp_encoded[0]]]

prediction = model.predict(test_data)

result = le_play.inverse_transform(prediction)

print("Prediction :", result[0])

# Step 5: Calculate Accuracy
def CheckAccuracy():

    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.5)

    model = KNeighborsClassifier(n_neighbors=3)
    model.fit(X_train,y_train)

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test,y_pred)

    print("Accuracy :",acc*100,"%")

CheckAccuracy()