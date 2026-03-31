import pyautogui
import time
import pyperclip
from openai import OpenAI

client = OpenAI(
    api_key = "",
)


def is_last_message_from_sender(chat_log, sender_name="Brownie"):
    # Split the chat log into individual messages
    messages = chat_log.strip().split("/2026] ")[-1]
    if sender_name in messages:
        return True 
    return False
    


#step1 : click on the icon at coorditaes (1254,1056)
pyautogui.click(1254,1056)
time.sleep(1)  # wait for the 1sec to ensure the click is registered

while True:


    

    #step2 : drag the mouse from (589,138) to (1886,933) to select the text
    pyautogui.moveTo(610,167)
    pyautogui.dragTo(1824,914, duration=1, button='left')  # drag for 1 second

    #step3 : copy the selected text to clipboard
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(0.5)  # wait for 1sec to ensure the copy command is registered
    pyautogui.click(1363,784)

    #step4 : retrieve the text from clipboard and print it and store it in a variable
    chat_history = pyperclip.paste()

    #print the retrieved text
    print(chat_history)
    
    print(is_last_message_from_sender(chat_history))
    if is_last_message_from_sender(chat_history):

        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "you are Navya who speaks hindi as well as english. You are from India and you are a coder. You analyze thr chat history and respond like Navya. Output should be next chat response (message only)"},
                {"role": "user", "content":chat_history},
        ])

        response = completion.choices[0].message.content
        pyperclip.copy(response)

        #step5 : click at coordinates (1363,784)
        pyautogui.click(800,975)
        time.sleep(1)  # wait for 1sec to ensure the click is registered

        #step6 : paste the response 
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)  # wait for 1sec to ensure the paste command is completeed

        #step7 : press enter to send the response
        pyautogui.press('enter')

