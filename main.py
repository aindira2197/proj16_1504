contacts = {}

while True:
    print("\n1. Qo‘shish\n2. Ko‘rish\n3. Qidirish\n4. Chiqish")
    t = input("Tanla: ")

    if t == "1":
        name = input("Ism: ")
        phone = input("Tel: ")
        contacts[name] = phone

    elif t == "2":
        print(contacts)

    elif t == "3":
        name = input("Ism: ")
        print(contacts.get(name, "Topilmadi"))

    elif t == "4":
        break
