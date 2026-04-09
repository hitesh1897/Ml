from sklearn.preprocessing import LabelEncoder 


x = ['red', 'green', 'blue', 'yellow', 'red', 'green', 'orange' , 'apple']

label_encoder = LabelEncoder()
encoded_labels = label_encoder.fit_transform(x)
print("Original labels:\n", x)  
print("Encoded labels:\n", encoded_labels)