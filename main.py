from huggingface_hub import InferenceClient

# Вставь сюда свой токен с https://huggingface.co/settings/tokens

client = InferenceClient(token="hf_твой_токен_сюда")

# Другие бесплатные модели (подставь в model= ниже):
# "Qwen/Qwen2.5-7B-Instruct"          — хорошо пишет по-русски (по умолчанию)
# "meta-llama/Llama-3.1-8B-Instruct"  — быстрая и стабильная
# "microsoft/Phi-3.5-mini-instruct"   — маленькая, экономно тратит лимит
# "mistralai/Mistral-7B-Instruct-v0.3"— простая и популярная
# "google/gemma-2-2b-it"              — очень лёгкая, если лимит кончается быстро
# "HuggingFaceH4/zephyr-7b-beta"      — разговорная модель

response = client.chat.completions.create(
    model="Qwen/Qwen2.5-7B-Instruct",
    messages=[{"role": "user", "content":
    "Напиши короткий гороскоп на сегодня для всех знаков зодиака. Для каждого знака — 1–2 предложения."}],
    max_tokens=1024,
)

print(response.choices[0].message.content)
