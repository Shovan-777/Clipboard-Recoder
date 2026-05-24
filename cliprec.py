import pyperclip, time

print('Recording clipboard!!!!! \n Ctrl+C on Terminal to end ')
previous_content = ''
try:
    while True:
        content = pyperclip.paste()  
       
        if content != previous_content:
        
            print(content)
            previous_content = content

        time.sleep(0.1)  # avoid hogging the CPU.
except KeyboardInterrupt:
    pass