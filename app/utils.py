# utils.py

def _write_or_print(text, redirect_file):
    """
    Writes the text to a file if redirect_file is provided, otherwise prints it to the console.
    """
    if redirect_file:
        with open(redirect_file, "w") as f:
            f.write(text)
    else:
        if text[-1] != "\n":
            text += "\n"
        print(text, end="")