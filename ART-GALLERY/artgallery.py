##GroupID - 13 (21114063_21114105) - Nagasamudram kathik & Taviti Manikanta
##DATE : 10-10-2024
##this is the main code for performing art gallery problem.

import random
import math
from DCEL import DCEL
import matplotlib.pyplot as plt
from utils import plot_polygon, classify_vertex, sort_points_for_polygon, construct_polygon_dcel, Point
from utils import generate_random_points
from trapizoidalization import trapezoidalize_polygon
from Monotone_partitioning import monotone_partition
from triangulation import triangulate
from tricoloring import Coloring



def main():

    n = int(input("Enter the number of vertices for the polygon: "))
    
    points = generate_random_points(n)
   
   
    polygon_points = sort_points_for_polygon(points)
    
   
    dcel = construct_polygon_dcel(polygon_points)

    classify_vertex(dcel.vertices)
    
    plot_polygon(dcel.vertices)
    
    # dcel.print()
    
    trapezoidalize_polygon(dcel.vertices)
    
    polygons, diagonals = monotone_partition(dcel)

    triangles, ndiags = triangulate(polygons, dcel, diagonals)
    col = Coloring(dcel, triangles)
    guards,count = col.colorize(dcel, ndiags)
   

if __name__ == "__main__":
    main()
