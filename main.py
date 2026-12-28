"""Write the whole small-job shift to entry.txt."""

import os

TEXT = """COMPANY: PlainPatch sells plain-English error messages to small software teams.
THE JOB: Rewrite three error messages so a tired user knows what happened and what to do next: "Error 409", "Invalid input", "Session expired".
MY WORK, FIRST TRY: "Something clashed — try again." / "That input is not valid." / "You were signed out; sign in again."
SHIFT LEAD, 58/100: "Clearer, but each line must name the cause and the next step. 'Try again' helps nobody whose work just vanished."
MY WORK, AGAIN: 1) "This file changed while you edited it. Your copy is saved as a draft — open Review to choose which version to keep." 2) "That date is in the past. Pick today or later, and we will keep everything else you typed." 3) "You were signed out after 30 quiet minutes. Sign in again and your unsent message will still be here."
SHIFT LEAD, 91/100: "Cause, consequence, next step, every time — and nobody's work disappears. You start on the next shift. Hired.\""""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
