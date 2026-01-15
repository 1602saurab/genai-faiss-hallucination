def validate_answer(answer: str, context: str) -> bool:
    """
    Validates whether answer is grounded in context
    """
    if answer == "INSUFFICIENT_CONTEXT":
        return True

    answer_words = set(answer.lower().split())
    context_words = set(context.lower().split())

    overlap = answer_words.intersection(context_words)

    return len(overlap) > 0
