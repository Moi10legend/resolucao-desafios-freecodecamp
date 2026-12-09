def most_frequent(arr: list):
    element_and_frequency = {}
    for element in arr:
        if element not in element_and_frequency:
            element_and_frequency[element] = 1
        else:
            element_and_frequency[element] += 1
    element_most_frequent = None
    frequence_most_frequent = 0
    for key in element_and_frequency:
        if element_and_frequency[key] > frequence_most_frequent:
            element_most_frequent = key
            frequence_most_frequent = element_and_frequency[key]
    
    return element_most_frequent

print(most_frequent([40, 20, 70, 30, 10, 40, 10, 50, 40, 60]))