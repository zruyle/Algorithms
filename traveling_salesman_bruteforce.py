import random
from itertools import permutations
import matplotlib.pyplot as plt
from collections import Counter
from time import time

aCity = complex

# The next three functions do distance and tour calculations
def distance_points(first, second):
    return abs(first-second)

def distance_tour(aTour):
    return sum(distance_points(aTour[i - 1], aTour[i])
               for i in range(len(aTour))
               )

def generate_cities(number_of_cities):
    seed = 111
    width = 500
    height = 300
    random.seed(f"{number_of_cities}-{seed}")
    return frozenset(aCity(random.randint(1, width), random.randint(1, height))
                     for c in range(number_of_cities))

# Brute Force Algorithm
def brute_force(cities):
    return shortest_tour(permutations(cities))

def shortest_tour(tours):
    return min(tours, key=distance_tour)

#Visualization
def visualize_tour(tour, style='bo-'):
    if len(tour)>1000:
        plt.figure(figsize=(15,10))
    start = tour[0:1]
    visualize_segment(tour + start, style)
    visualize_segment(start, 'rD')

def visualize_segment(segment, style='bo-'):
    plt.plot([X(c) for c in segment], [Y(c) for c in segment], style, clip_on=False)
    plt.axis('scaled')
    plt.axis('off')

def X(city):
    return city.real

def Y(city):
    return city.imag

# TSP function

def tsp(algorithm, cities):
    t0 = time()
    tour = algorithm(cities)
    t1 = time()
    # Every city appears exactly once in tour
    assert Counter(tour) == Counter(cities)
    visualize_tour(tour)
    print("{}: {} cities => tour length {:.0f} (in {:.3f} sec)".format(name(algorithm), len(tour), distance_tour(tour), t1-t0))

def name(algorithm):
    return algorithm.__name__.replace('_tsp', '')

tsp(brute_force, generate_cities(10))