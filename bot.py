
import random
import string

def generate_username(length):
    chars = string.ascii_lowercase + string.digits + "_."
    return ''.join(random.choices(chars, k=length))

def main():
    print("=== TikTok Hunter ===")
    print("1 - ثلاثي")
    print("2 - رباعي")
    print("3 - خماسي")

    choice = input("اختر: ")

    lengths = {"1": 3, "2": 4, "3": 5}
    length = lengths.get(choice)

    if not length:
        print("اختيار غير صحيح")
        return

    print("\nاليوزرات:\n")
    for _ in range(30):
        print("@" + generate_username(length))

main()
