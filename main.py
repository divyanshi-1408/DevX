from src.processing.loader import load_csv_data

df = load_csv_data('emails.csv')
print(df.head())
from src.processing.loader import load_csv_data
from src.processing.preprocessor import preprocess_emails

# 1. Load CSV
df = load_csv_data('emails.csv')

if df is not None:
    # 2. Preprocess data
    df_cleaned = preprocess_emails(df)
    print("Data successfully preprocess ho gaya!")
    print(df_cleaned[['subject', 'clean_body', 'thread_id']].head())
   