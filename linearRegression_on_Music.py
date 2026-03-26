# -*- coding: utf-8 -*-
"""
Created on Sun Mar 15 17:20:59 2026

@author: ar509
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split


#load dataset 

df = pd.read_csv(r"C:\Users\ar509\OneDrive\Desktop\New folder\DA_project\spotify.2.csv")

#print top 5 rows 

print(df.head())

#info of dataset type,total rows, and column

print(df.info())

#print top 10 songs 

top_songs = df.sort_values(by="Streams", ascending=False)

print(top_songs.head(10))

#find most popular artist

artist_streams = df.groupby("Artist")["Streams"].sum().sort_values(ascending=False)

print(artist_streams.head(10))

#Streams by Genre

genre_streams = df.groupby("Genre")["Streams"].sum()

print(genre_streams)

#lable incoder

encoder = LabelEncoder()

df["Genre"] = encoder.fit_transform(df["Genre"])
df["Artist"] = encoder.fit_transform(df["Artist"])

#Feature selection 

X = df[["Genre","Artist","Duration_Min","Streams","Release_Year"]]
y = df["Popularity"]


# Train test split 

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


model = LinearRegression()

model.fit(X_train, y_train)

#predict model 

predictions = model.predict(X_test)

print(predictions[:10])

#cheaking accuracy
score = r2_score(y_test, predictions)

print("Model Accuracy:", score)

#visualization


genre_streams.plot(kind="bar")

plt.title("Total Streams by Genre")
plt.xlabel("Genre")
plt.ylabel("Streams")

plt.show()
































