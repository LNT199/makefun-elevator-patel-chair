ENTRY = "I stopped between floors 6 and 7—Mr. Patel has pressed both buttons every morning for 9 years; his wife just unfolded a chair for him."


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
