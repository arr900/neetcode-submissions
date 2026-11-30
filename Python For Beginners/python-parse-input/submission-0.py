from typing import List

def read_integers() -> List[int]:
    result = []
    string_list = input().split(",")
    for letter in string_list:
        result.append(int(letter))
    return result

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
