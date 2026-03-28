SYSTEM_PROMPT = "You are a helpful assistant. Only answer cooking questions."
def build_prompt(user_message):
    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_message}]
