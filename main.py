import os

LINE = (
    "Bitcoin outperforms AI stocks over the next 12 months: AI must "
    "re-earn its valuation quarterly; Bitcoin's 21-million cap never "
    "dilutes—own scarcity."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
