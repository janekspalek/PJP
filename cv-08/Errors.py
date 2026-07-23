class Errors:
    _errors = []

    @classmethod
    def report(cls, token, message):
        cls._errors.append(f"{token.line}:{token.column} - {message}")

    @classmethod
    def print_and_clear(cls):
        for e in cls._errors:
            print(e)
        cls._errors.clear()

    @classmethod
    def count(cls):
        return len(cls._errors)
