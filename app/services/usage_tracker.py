def estimate_cost(stt_seconds, llm_tokens, tts_characters):
    stt_cost = stt_seconds * 0.0001
    llm_cost = llm_tokens * 0.00002
    tts_cost = tts_characters * 0.000015

    total = stt_cost + llm_cost + tts_cost

    return round(total, 6)
