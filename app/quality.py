import json, urllib.request, csv
prompts = ["Напиши функцію Python для паліндрому", "Поясни SQL JOIN", "Виправ Python: print(1/0)", "Що повертає len([])?", "Напиши тест для додавання", "Поясни Git commit", "Як обробити порожній список?", "Що таке рекурсія?", "Знайди помилку: for i in range(3) print(i)", "Чи можна ділити на нуль?"]
with open("demo/quality.csv","w",encoding="utf-8-sig",newline="") as f:
    w=csv.writer(f); w.writerow(["model","prompt","answer"])
    for model in ["llama3.2:3b","llama3.2:1b"]:
        for prompt in prompts:
            body=dict(model=model,messages=[dict(role="system",content="Ти помічник програміста. Відповідай українською, стисло і точно."),dict(role="user",content=prompt)],temperature=0.2,max_tokens=256)
            req=urllib.request.Request("http://localhost:11434/v1/chat/completions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json"})
            with urllib.request.urlopen(req,timeout=120) as r: answer=json.load(r)["choices"][0]["message"]["content"]
            w.writerow([model,prompt,answer]); f.flush()
