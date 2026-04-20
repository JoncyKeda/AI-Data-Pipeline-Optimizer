import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_insights(df):
    sample = df.head(10).to_string()

    prompt = f"""
    Analyze this dataset and provide insights and feature suggestions:

    {sample}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']
