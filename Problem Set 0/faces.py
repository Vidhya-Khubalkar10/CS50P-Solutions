def convert(args):
    args = args.replace(":)", "🙂")
    args = args.replace(":(", "☹️")
    return args

def main():
    text = input("Enter Your Response: ")
    print(convert(text))

main()