import pandas as pd
import os

def load_csv_data(file_path='emails.csv'):
    # Check karte hain ki file wahan hai bhi ya nahi
    if not os.path.exists(file_path):
        print(f"Error: '{file_path}' file nahi mili.")
        return None
    
    # Agar mil gayi, toh pandas ka use karke read kar lo
    df = pd.read_csv(file_path)
    print(f"Total rows loaded: {len(df)}")
    return df