from openai import OpenAI


client = OpenAI(
    api_key = "",
)

command='''
'''

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "you are Navya who speaks hindi as well as english. You are from India and you are a coder. You analyze thr chat history and respond like Navya. Output should be next chat response as Navya (message only)"},
        {"role": "user", "content":command},
])

print(completion.choices[0].message.content)
    