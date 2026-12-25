from app.db import init
from app.services.llm import respond

response = respond("you are helpful assistant","who is elon musk")
print(response)
