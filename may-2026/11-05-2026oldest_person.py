def get_oldest_person(people: list[dict]):
    oldest_people = []
    oldest_age = people[0].get("age")
    for person in people:
        if person["age"] > oldest_age:
            oldest_age = person["age"]

    for person in people:
        if person["age"] == oldest_age:
            oldest_people.append(person["name"])

    return oldest_people

print(get_oldest_person([{ "name": "George", "age": 50 }, { "name": "Shirley", "age": 42 }, { "name": "Beth", "age": 48 }, { "name": "Holly", "age": 50 }, { "name": "Kevin", "age": 44 }, { "name": "Frank", "age": 47 }, { "name": "Zach", "age": 50 }, { "name": "Jennifer", "age": 43 }]))