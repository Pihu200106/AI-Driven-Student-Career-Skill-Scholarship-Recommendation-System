class ContextMemory:

    def __init__(self):
        self.context = {}

    def update_context(self, text):

        text = text.lower()

        if "bca" in text:
            self.context["education"] = "bca"

        elif "btech" in text:
            self.context["education"] = "btech"

        elif "bba" in text:
            self.context["education"] = "bba"

        if "data science" in text:
            self.context["interest"] = "data science"

        elif "ai" in text or "artificial intelligence" in text:
            self.context["interest"] = "ai"

        elif "web development" in text:
            self.context["interest"] = "web development"

    def get_context(self):
        return self.context