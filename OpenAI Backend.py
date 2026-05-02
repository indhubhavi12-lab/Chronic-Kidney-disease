from openai import OpenAI
client = OpenAI(api_key="YOUR_API_KEY")

def explain_result(result, data):
    prompt = f"""
    Patient data: {data}
    Prediction: {result}
    Explain in simple terms for a patient.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content