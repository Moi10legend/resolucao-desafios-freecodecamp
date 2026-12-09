def avalanche_risk(snow_depth, slope):
    if snow_depth == "Deep" and (slope == "Steep" or slope == "Very Steep"):
        return "Risky"
    elif snow_depth == "Moderate" and (slope == "Steep" or slope == "Very Steep"):
        return "Risky"
    else:
        return "Safe"
    
print(avalanche_risk("Moderate", "Very Steep"))