print("Welcome to youtube channel name generator😊😊😊")

nickname = input("what is your nickname?🤔🤔\n")
channel_about = input("what is your channel about?🤔🤔\n")

print(f"would you like this channel name? {channel_about} with {nickname}😏😏")

yes_no = input("yes/no🤔\n")

if yes_no == "yes":
    print("ok, good to see you")

while yes_no == "no":

    nickname = input("what is your nickname?🤔🤔\n")
    channel_about = input("what is your channel about?🤔🤔\n")

    print(f"would you like this channel name? {channel_about} with {nickname}")

    yes_no = input("yes/no🤔\n")

    if yes_no == "yes":
        print("ok, good to see you")
        break