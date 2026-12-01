# Запуск
Python 3.10+, Ollama, моделі llama3.2:3b та llama3.2:1b. З кореня lab4:

```powershell
python -m pip install openai
python app/bench.py --model llama3.2:3b --label before --concurrency 1 2 --requests 10
python app/bench.py --model llama3.2:1b --label after --concurrency 1 2 --requests 10
python app/main.py llama3.2:3b
```
Після оцінювання якості можна передати llama3.2:1b замість 3b. Контекст 4096 — налаштування Ollama, перевірити ollama ps. Записати відео в demo/.
