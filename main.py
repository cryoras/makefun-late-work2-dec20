import os

# The line is framed as a store listing for an excuse app, so it opens
# with the benefit, lists concrete features a shopper can scan, and
# closes with the download invitation, all inside the 160-char limit.
TEXT = "Sorry, Boss! turns one tap into a believable late excuse matched to live traffic: timestamped proof, shamelessness slider, sorry-text. Download free."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
