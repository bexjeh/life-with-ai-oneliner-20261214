# A single sentence, filed under domestic arrangements with software.
import os as _os

PUNCHLINE = (
    "My AI knows my sleep, spending, and deepest fears, yet every morning "
    "it greets me with 'How can I help?' like we met at a networking event."
)


# The greeting stays formal; the shared history does not.
def _deliver_the_line() -> None:
    destination_dir = _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _os.makedirs(destination_dir, exist_ok=True)
    target_path = _os.path.join(destination_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(PUNCHLINE)


if __name__ == "__main__":
    _deliver_the_line()
