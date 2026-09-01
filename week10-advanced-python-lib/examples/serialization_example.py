from advanced_python_lib.serialization.serializer import from_json, to_json


class User:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


if __name__ == "__main__":
    user = User("Vaibhavi", 20)

    json_data = to_json(user)

    print("Serialized:")
    print(json_data)

    restored = from_json(json_data)

    print("\nDeserialized:")
    print(restored)