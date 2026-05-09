def main():
    import pandas as pd
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler

    class CustomerSegmentation:
        def __init__(self, n_clusters=5):
            self.n_clusters = n_clusters
            self.model = KMeans(n_clusters=self.n_clusters)
            self.scaler = StandardScaler()

        def fit(self, data):
            scaled_data = self.scaler.fit_transform(data)
            self.model.fit(scaled_data)

        def predict(self, data):
            scaled_data = self.scaler.transform(data)
            return self.model.predict(scaled_data)

        def get_cluster_centers(self):
            return self.model.cluster_centers_

        def get_labels(self):
            return self.model.labels_

if __name__ == "__main__":
    # Example usage:
    # Load your data here
    # data = pd.read_csv('your_data.csv')
    # segmentation = CustomerSegmentation(n_clusters=5)
    # segmentation.fit(data)
    # labels = segmentation.predict(data)
    pass