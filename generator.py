def generate_answer(question: str, context: str):
    """
    Context-aware generation (LLM-like behavior)
    """
    if not context:
        return "INSUFFICIENT_CONTEXT"

    # Simulated grounded response
    return context
