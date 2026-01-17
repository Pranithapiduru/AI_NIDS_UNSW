from google import genai

client = genai.Client(api_key="AIzaSyDoqQxhvM1tj8lYU5gxFSV9ePr6sJfKJzo")

print("Available models:\n")

for model in client.models.list():
    print(model.name)
