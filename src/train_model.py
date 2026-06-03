from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def train_model(texts):

    vectorizer = TfidfVectorizer()

    X = vectorizer.fit_transform(texts)

    model = KMeans(n_clusters=4)

    model.fit(X)

    return model, vectorizer
