import json
with open('chat.json','w+') as f:
    json.dump({'name':'asdf','age':23},f)

with open('chat.json','r+') as f:
    print(json.load(f))
    