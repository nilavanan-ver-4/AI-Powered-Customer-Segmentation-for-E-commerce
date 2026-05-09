def load_data(file_path):
    """Load data from a specified file path."""
    import pandas as pd
    return pd.read_csv(file_path)

def save_results(results, file_path):
    """Save results to a specified file path."""
    import pandas as pd
    results.to_csv(file_path, index=False)

def visualize_data(data, title='Data Visualization'):
    """Visualize data using matplotlib."""
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 6))
    plt.title(title)
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.plot(data)
    plt.show()