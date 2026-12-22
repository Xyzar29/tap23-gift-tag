import os

TAG = "To: the neighbor whose Wi-Fi we borrowed all year — password changed, so here's your own router. Fair trade."


def main():
    assert 1 <= len(TAG) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
