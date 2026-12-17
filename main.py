import os

# Just One More Dependency: the funniest one-line excuse an AI agent can give for needing just one more dependency (1 to 200 characters),
# written to /output/entry.txt for the judge.
ENTRY = (
    "I just need one tiny is-odd helper; the other 412 packages in the lockfile are its emotional support transitive dependencies."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
