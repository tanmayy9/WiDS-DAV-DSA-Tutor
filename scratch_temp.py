from tutor import llm

Q = "Explain what a monotonic stack is in 3 sentences."

for temp in (0.0, 1.0):
    print(f"===== temperature {temp} =====")
    for i in range(3):
        answer = llm.chat(
            [{"role": "user", "content": Q}],
            temperature=temp,
        )
        print(f"--- run {i + 1} ---")
        print(answer)

llm.summary()