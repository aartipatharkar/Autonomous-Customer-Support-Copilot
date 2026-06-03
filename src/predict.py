def predict_intent(model, vectorizer, message):

    X = vectorizer.transform([message])

    intent = model.predict(X)

    return intent[0]
