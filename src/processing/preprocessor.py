import pandas as pd
import re
from bs4 import BeautifulSoup

def clean_html_tags(text):
    if pd.isna(text):
        return ""
    return BeautifulSoup(str(text), "html.parser").get_text()

def preprocess_emails(df):
    # Missing values fill karo
    df['body'] = df['body'].fillna('')
    df['subject'] = df['subject'].fillna('No Subject')
    
    # HTML clean karo aur extra spaces remove karo
    df['clean_body'] = df['body'].apply(clean_html_tags)
    df['clean_body'] = df['clean_body'].str.replace(r'\s+', ' ', regex=True).str.strip()
    
    # Subject ke basis par conversation threads organize karo
    df['thread_id'] = df['subject'].str.replace(r'^(Re:\s*)+', '', case=False, regex=True).str.strip()
    
    return df