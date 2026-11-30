def add_two_numbers() -> int:
    int_list = []
    string_list = input().split(",")
    for s in string_list:
        int_list.append(int(s))
    return sum(int_list)

# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
