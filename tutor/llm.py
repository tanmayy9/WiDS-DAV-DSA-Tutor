"""A thin wrapper around any OpenAI-compatible chat API.

Every LLM call in this project goes through `chat()`. Keeping it in one place means
that later we can log cost/latency, cache answers or swap providers in one line.
"""
from __future__ import annotations

import time

from tutor import config

_client = None


def get_client():
    """Create the API client once and reuse it."""
    global _client
    if _client is None:
        from openai import OpenAI

        if not config.LLM_API_KEY and "localhost" not in config.LLM_BASE_URL:
            raise RuntimeError(
                "LLM_API_KEY is not set. Copy .env.example to .env and fill it in "
                "(see setup/setup_guide.md)."
            )
        _client = OpenAI(base_url=config.LLM_BASE_URL, api_key=config.LLM_API_KEY or "ollama")
    return _client


##def chat(messages: list[dict], model: str | None = None, temperature: float = 0.0,
   #      max_tokens: int = 800, retries: int = 3) -> str:
    """Send a list of chat messages and return the assistant's reply as a string.

    messages: e.g. [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]
    """
    # TODO (Task 0, Level 1)
    # 1. client = get_client()
    # 2. call client.chat.completions.create(model=..., messages=..., temperature=..., max_tokens=...)
    # 3. return the text of the reply: response.choices[0].message.content (use "" if it is None)
    # Bonus: free tiers sometimes refuse with a "rate limit" error. Wrap the call in a loop that
    #        retries `retries` times, waiting a few seconds (time.sleep) between attempts.
    model = model or config.LLM_MODEL
    if not model:
        raise RuntimeError("LLM_MODEL is not set in your .env")
    #raise NotImplementedError("Task 0: implement chat()")
    client = get_client()
    response = client.chat.completions.create(
       model=model,
       messages=messages,
       temperature=temperature,
       max_tokens=max_tokens,
    )
    return response.choices[0].message.content or ""    


LOG: list[dict] = []   # one dict per successful call


def chat(messages: list[dict], model: str | None = None, temperature: float = 0.0,
         max_tokens: int = 2000, retries: int = 3) -> str:
    """Send chat messages, retry on errors with exponential backoff, log every call."""
    model = model or config.LLM_MODEL
    if not model:
        raise RuntimeError("LLM_MODEL is not set in your .env")
    client = get_client()

    delay = 5
    for attempt in range(retries):
        start = time.perf_counter()
        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
        except Exception:
            if attempt == retries - 1:
                raise                      # last attempt: give up and re-raise
            time.sleep(delay)              # wait 5s, then 10s, then 20s...
            delay *= 2
            continue

        usage = getattr(response, "usage", None)
        LOG.append({
            "model": model,
            "latency_s": time.perf_counter() - start,
            "prompt_tokens": getattr(usage, "prompt_tokens", 0) or 0,
            "completion_tokens": getattr(usage, "completion_tokens", 0) or 0,
        })
        return response.choices[0].message.content or ""


def summary() -> None:
    """Print number of calls, average latency and total tokens."""
    n = len(LOG)
    if n == 0:
        print("No calls logged yet.")
        return
    avg_latency = sum(c["latency_s"] for c in LOG) / n
    prompt = sum(c["prompt_tokens"] for c in LOG)
    completion = sum(c["completion_tokens"] for c in LOG)
    print(f"calls: {n} | avg latency: {avg_latency:.2f}s | "
          f"tokens: {prompt} prompt + {completion} completion = {prompt + completion}")



def ask(question: str, system: str = "You are a helpful tutor for data structures and algorithms.") -> str:
    """Convenience: one question in, one answer out."""
    return chat([{"role": "system", "content": system}, {"role": "user", "content": question}])
