users = []

def show_menu():
    print("Please Enter a number 1 to 4")
    print("1: new Register")
    print("2: Report")
    print("3: Uppdate")
    print("4: Exite")
    value = int(input())

    match value:
        case 1:
            user_dict = get_user_info()
            add_to_list(users, user_dict)
            print("Your Registration has done successfully")

        case 2:
            if len(users) == 0:
                print("No users")
            else:
                for u in users:
                    print(u)

        case 3:
            sort_list(users)

        case 4:
            exit()

        case _:
            print("Wrong number")


def get_user_info():
    name = input("name: ")
    lastname = input("lastname: ")
    ncode = input("ncode: ")
    grade = input("grade: ")

    return add_to_disct(name, lastname, ncode, grade)


def add_to_disct(name, lastname, ncode, grade):
    user_dict = {
        "name": name,
        "lastname": lastname,
        "ncode": ncode,
        "grade": grade
    }

    print("dictionery:")
    print(user_dict)

    user_list = list(user_dict.values())

    print("list:")
    print(user_list)

    return user_dict


def add_to_list(user_list, user_dict):
    user_list.append(user_dict)
    return user_list


def sort_list(users):
    if not users:
        print("No records to sort")
        return

    sorted_users = sorted(users, key=lambda x: x["grade"])

    print("\nSorted users by grade:")
    for user in sorted_users:
        print(user)


while True:
    show_menu()
