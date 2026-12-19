
import streamlit as st
import pickle

# Load trained model
with open("spam_model.pkl", "rb") as file:
    model = pickle.load(file)

# Load text vectorizer
with open("vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)

# Application title
st.title("SMS Spam Detection System")

st.write("Check whether an SMS message is Spam or Ham.")

# Message input
message = st.text_area("Enter your SMS message")

# Prediction button
if st.button("Check Message"):

    if message.strip():

        transformed_message = vectorizer.transform([message])

        prediction = model.predict(transformed_message)

        if prediction[0] == 1:
            st.error("This message is SPAM!")

        else:
            st.success("This message is HAM (Legitimate).")

    else:
        st.warning("Please enter a message.")
