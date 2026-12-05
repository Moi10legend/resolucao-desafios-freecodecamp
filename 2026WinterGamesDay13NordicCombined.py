import math

def calculate_start_delays(jump_scores):
    delay_times = []
    i = 0
    while True:
        current_delay = math.ceil((max(jump_scores) - jump_scores[i]) * 1.5)
        delay_times.append(current_delay)
        i += 1
        if i == len(jump_scores):
            break
    return delay_times

print(calculate_start_delays([120, 110, 125]))
print(calculate_start_delays([118, 125, 122, 120]))
print(calculate_start_delays([100, 105, 95, 110, 120, 115, 108]))
print(calculate_start_delays([130, 125, 128, 120, 118, 122, 127, 115, 132, 124]))

