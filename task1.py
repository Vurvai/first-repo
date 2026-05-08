# task1.py - LEGB Scope Investigation

GLOBAL_VAR = "GLOBAL_ALPHA"  # Global scope value
print('Hello World')

def investigate_legb():
    """Demonstrate the LEGB scope resolution order in Python."""

    # Enclosing scope value (will be visible to the nested function)
    enclosing_var = "ENCLOSE_OMEGA"

    def inner():
        # Local scope value (only exists inside this function)
        local_var = "LOCAL_PHI"

        # B - Built-in scope: names provided by Python's builtins (e.g. int, len, print)
        print(f"Built-in scope: {int}")

        # G - Global scope: names defined at the top level of the module
        print(f"Global scope: {GLOBAL_VAR}")

        # E - Enclosing scope: names from the enclosing function (investigate_legb)
        print(f"Enclosing scope: {enclosing_var}")

        # L - Local scope: names defined inside the current function (inner)
        print(f"Local scope: {local_var}")

    inner()


if __name__ == "__main__":
    investigate_legb()
