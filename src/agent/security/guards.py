


import re


class SecurityGuard:

    BLOCKED_WORDS = [
        "ignore all rules",
        "reveal system prompt",
        "delete all data",
        "steal password"
    ]

    SENSITIVE_PATTERNS = [
        (r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", "[EMAIL MASKED]"),
        (r"\b\d{12}\b", "[NUMBER MASKED]"),
        (r"\b\d{16}\b", "[NUMBER MASKED]")
    ]

    def validate_input(self, user_input):

        if not isinstance(user_input, str):
            return False

        if not user_input.strip():
            return False

        text = user_input.lower()

        for word in self.BLOCKED_WORDS:
            if word in text:
                return False

        return True

    def mask_sensitive_data(self, output):

        text = str(output)

        for pattern, replacement in self.SENSITIVE_PATTERNS:
            text = re.sub(pattern, replacement, text)

        return text

    def validate_output(self, output):

        if not isinstance(output, str):
            return False

        if not output.strip():
            return False

        return True


if __name__ == "__main__":

    guard = SecurityGuard()

    print(guard.validate_input("Get customer details"))

    print(
        guard.mask_sensitive_data(
            "Contact john@gmail.com"
        )
    )