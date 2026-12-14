from tutor import llm

print(llm.ask("Explain two pointers", system="You are a tutor for a first-year student. Use one small example. Max 5 sentences."))
print("-----")
print(llm.ask("Explain two pointers", system="You are a pirate."))