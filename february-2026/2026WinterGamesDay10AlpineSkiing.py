def get_hill_rating(drop, distance, hill_type):
    rating = drop / distance
    if hill_type == "Downhill":
        rating *= 1.2
    elif hill_type == "Slalom":
        rating *= 0.9

    if rating <= 0.1:
        return "Green"
    elif 0.25 >= rating > 0.1:
        return "Blue"
    else:
        return "Black"


print(get_hill_rating(380, 1500, "Giant Slalom"))