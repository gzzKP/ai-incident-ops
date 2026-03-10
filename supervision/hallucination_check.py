def detect_hallucination(input_text, output_text):

    input_words = set(input_text.lower().split())
    output_words = set(output_text.lower().split())

    extra = output_words - input_words

    if len(extra) > 15:
        return True

    return False