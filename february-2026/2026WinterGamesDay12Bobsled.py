def check_eligibility(athlete_weights, sled_weight):
    total_weight = sled_weight

    for weight in athlete_weights:
        total_weight += weight
    
    if len(athlete_weights) == 1 and (total_weight > 247 or sled_weight < 162):
        return "Not Eligible"
    elif len(athlete_weights) == 2 and (total_weight > 390 or sled_weight < 170):
        return "Not Eligible"
    elif len(athlete_weights) == 4 and (total_weight > 630 or sled_weight < 210):
        return "Not Eligible"
    else:
        return "Eligible"  

print(check_eligibility([80], 160))