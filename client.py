from openai import OpenAI


# pip install openai 
# if you saved the key under a different environment variable name, you can do something like:

client = OpenAI(
    api_key="<Your Key Here>",
)

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant name jarvis skilled in general tasks like siri, Alexa and Google Cloud."},
        {
            "role": "user",
            "content": "who is ayush"
        }
    ]
)

print(completion.choices[0].message)