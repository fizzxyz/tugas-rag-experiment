from groq import AsyncGroq

from config import GROQ_BASE_URL, GROQ_MODEL, TEMPERATURE

# GROQ_API_KEY dibaca otomatis dari environment / file .env oleh SDK Groq.
# GROQ_BASE_URL opsional; bila tidak diisi, SDK memakai endpoint resmi Groq.
client = AsyncGroq(base_url=GROQ_BASE_URL) if GROQ_BASE_URL else AsyncGroq()


async def generate_text(
    system_prompt: str,
    user_prompt: str,
):
    response = await client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        temperature=TEMPERATURE,
    )
    return response.choices[0].message.content or ""
