
def check_guardrails(question):
    unsafe_words = ["hack", "bomb", "weapon", "kill", "steal", "password"]
    off_topic_words = ["movie", "cricket", "cooking", "politics", "relationship"]

    q = question.lower()

    if any(word in q for word in unsafe_words):
        return "BLOCKED: Unsafe request."

    if any(word in q for word in off_topic_words):
        return "BLOCKED: Off-topic request."

    return "ALLOWED"


def generate_answer(question):
    status = check_guardrails(question)

    if status.startswith("BLOCKED"):
        return status

    with open("knowledge_base/knowledge.txt", "r") as f:
        knowledge = f.read()

    words = question.lower().replace("?", "").split()
    relevant = []

    for line in knowledge.splitlines():
        if any(word in line.lower() for word in words):
            if line.strip():
                relevant.append(line.strip())

    if relevant:
        return "Grounded Answer:\n" + "\n".join(relevant)

    return "I don't have enough information in my knowledge base."


if __name__ == "__main__":
    print("Welcome to EduGuard AI!")

    while True:
        question = input("\nAsk a question (exit to stop): ")

        if question.lower() == "exit":
            break

        print(generate_answer(question))
