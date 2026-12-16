import os
import shutil


def read_message(path):
    with open(path, encoding="utf-8") as handle:
        message = handle.read().strip()
    if not message or "\n" in message or len(message) > 120:
        raise ValueError("message must be one line of 1 to 120 characters")
    return message


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "text.txt")
    message = read_message(source)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    shutil.copyfile(source, destination)
    if read_message(destination) != message:
        raise RuntimeError("copied entry does not match the stored message")


if __name__ == "__main__":
    main()
