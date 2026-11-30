#Write a program to calculate population variance and reject an empty dataset.

import statistics as stats

def population_variance(data):
    if not data:
        raise ValueError("Cannot calculate population variance of an empty" \
        "dataset.")
    return stats.pvariance(data)

try:
    values=[98,65,32,84,52,65,35,26]
    print("Population Variance: ", population_variance(values))
except ValueError as e:
    print("Error: ", e)