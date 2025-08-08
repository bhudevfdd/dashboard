def load_data(source_url):
    import pandas as pd

    # Fetch data from the specified source URL
    data = pd.read_csv(source_url)
    return data

def preprocess_data(data):
    # Clean and format the data for use in the application
    data.dropna(inplace=True)
    data['Date'] = pd.to_datetime(data['Date'])
    data.set_index('Date', inplace=True)
    return data