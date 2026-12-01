import json, urllib.request, urllib.error, sys
model = sys.argv[1] if len(sys.argv)>1 else "llama3.2:3b"
while True:
    prompt = input("Запит (exit — вихід): ")
    if prompt == "exit": break
    if not prompt.strip(): continue
    body = dict(model=model, messages=[dict(role="system",content="Ти помічник програміста. Відповідай українською, стисло і точно."),dict(role="user",content=prompt)],temperature=0.2,max_tokens=256,stream=True)
    try:
        req=urllib.request.Request("http://localhost:11434/v1/chat/completions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=120) as r:
            for line in r:
                if line.startswith(b"data: "):
                    data=line[6:].strip()
                    if data==b"[DONE]": break
                    choices=json.loads(data).get("choices",[])
                    if choices: print(choices[0]["delta"].get("content") or "",end="",flush=True)
        print()
    except (OSError, ValueError, KeyError) as e: print("Помилка сервера або відповіді:",e)
