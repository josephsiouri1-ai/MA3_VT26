""" MA3.py

Student: Joseph Siouri
Mail: joseph.siouri1@gmail.com
Reviewed by:
Date reviewed:

"""
import random
import matplotlib.pyplot as plt
import math as m
import concurrent.futures as future
from statistics import mean 
from time import perf_counter as pc

def approximate_pi(n): # Ex1
    #n is the number of points
    # Write your code here
    x_coord_in = []
    y_coord_in = []
    x_coord_out = []
    y_coord_out = []
    number_points_inside = 0

    for i in range(n):
         x = random.uniform(-1,1)
         y = random.uniform(-1,1)
         if ( x**2 + y**2 ) <= 1:
              x_coord_in.append(x)
              y_coord_in.append(y)
              number_points_inside+=1
         else:
              x_coord_out.append(x)
              y_coord_out.append(y)
    plt.figure()
    plt.scatter(x_coord_in, y_coord_in, color="red")
    plt.scatter(x_coord_out, y_coord_out, color="blue")
    plt.text(0.5, 1.2, f"pi approx: {4*(number_points_inside/n)}")

    plt.savefig(f"pi_{n}.png")
    plt.show()
    return 4*(number_points_inside/n)


def sphere_volume(n, d): #Ex2, approximation
    #n is the number of points
    # d is the number of dimensions of the sphere 

    number_points_inside = 0

    points = [[(random.uniform(-1,1)) for j in range(d)] for i in range(n)]

    squard_points = [list(map(lambda x:x**2, i)) for i in points]

    sum_of_squares = [sum(i) for i in squard_points]

    number_points_inside = len(list(filter(lambda s: s <= 1, sum_of_squares)))

    return (2**d) * (number_points_inside/n)
         


def hypersphere_exact(n,d): #Ex2, real value
     #n is the number of points
    # d is the number of dimensions of the sphere 

    # Using the formula from pdf: 

    exact_vol = (m.pi ** (d / 2)) / m.gamma(d / 2 + 1)

    return exact_vol


#Ex3: parallel code - parallelize for loop
def sphere_volume_parallel1(n,d,np=10):
      #n is the number of points 
    # d is the number of dimensions of the sphere
      with future.ProcessPoolExecutor() as ex:
           #because we have to inputs to sphere_volume we need to lists of inputs so map function call function 
           #for every (n,d) = (10^5,11)
           result = list(ex.map(sphere_volume, [n]*np,[d]*np))
    #np is the number of processes
      average = sum(result)/len(result)
      return average

#Ex4: parallel code - parallelize actual computations by splitting data
def sphere_volume_parallel2(n,d,np=10):
    #n is the number of points
    # d is the number of dimensions of the sphere
    #np is the number of processes
    n_per_process = n//np #we do integer division because n is number of points which can never be a decimal

    with future.ProcessPoolExecutor() as ex:
         
         result = list(ex.map(sphere_volume, [n_per_process]*np, [d]*np))
         n_insidePoints = list(map(lambda x: (x/(2**d))*n_per_process, result))

    return (2**d) * (sum(n_insidePoints)/n)

def main():
    #Ex1
    dots = [1000, 10000, 100000]
    for n in dots:
        approximate_pi(n)
    #Ex2
    n = 100000
    d = 2
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    n = 100000
    d = 11
    sphere_volume(n,d)
    print(f"Actual volume of {d} dimentional sphere = {hypersphere_exact(n,d)}")

    #Ex3
    n = 100000
    d = 11
    start = pc()
    for y in range (10):
        sphere_volume(n,d)
    stop = pc()
    print(f"Ex3: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    #Ex4
    n = 1000000
    d = 11
    start = pc()
    sphere_volume(n,d)
    stop = pc()
    print(f"Ex4: Sequential time of {d} and {n}: {stop-start}")
    print("What is parallel time?")

    
    

if __name__ == '__main__':
	main()
