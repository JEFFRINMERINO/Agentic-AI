from gemini_client import client

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Introduce yourself in one short sentence."
)

print(response.text)