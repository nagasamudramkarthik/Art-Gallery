##GroupID - 13 (21114063_21114105) - Nagasamudram kathik & Taviti Manikanta
##DATE : 10-10-2024
##this contains all the necessary functions which will be invoked for performing art gallery problem 



import matplotlib.pyplot as plt
from DCEL import DCEL
import math, random

class Point:
    
    def __init__(self, x, y):
        self.ind = 0
        self.x = x
        self.y = y
        self.type = None  # Will store the vertex type: start, end, regular, split, merge

def generate_random_points(n, range_min=0, range_max=100):
    y_values = random.sample(range(range_min, range_max), n)  
    
    points = []
    for y in y_values:
        x = random.uniform(range_min, range_max)  
        rounded_x = round(x, 2)
        rounded_y = round(y, 2)
        points.append(Point(rounded_x, rounded_y))
    
    return points

def plot_points(points):
    polygon_points = points + [points[0]]  
    
    xs = [p.x for p in polygon_points]
    ys = [p.y for p in polygon_points]

    plt.figure(figsize=(6, 6))
    plt.plot(xs, ys, marker='o', linestyle='-', color='b')
    plt.fill(xs, ys, 'skyblue', alpha=0.4)
    


def plot_polygon(points):
    plot_points(points)
    plt.title('Simple Polygon')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()

def line_intersection(y_line, p1, p2):
   
    x1 =  p1.x
    y1 =  p1.y
    x2 =  p2.x
    y2 =  p2.y
   
    if (y1 - y_line) * (y2 - y_line) > 0:
        return None  # No intersection, the line doesn't cross the edge
    if y1 == y2:
        return None  # Horizontal edge, no intersection

    # Calculate intersection using line equation
    x_intersect = x1 + (y_line - y1) * (x2 - x1) / (y2 - y1)
    x_intersect = round(x_intersect, 3)
    return x_intersect

def is_convex(p1, p2, p3):
    """
    Check if the turn from p1 -> p2 -> p3 is convex (counterclockwise).
    """
    return (p2.x - p1.x) * (p3.y - p2.y) - (p2.y - p1.y) * (p3.x - p2.x) > 0

def classify_vertex(points):
    """
    Classify each vertex in the polygon as start, end, regular, split, or merge.
    """
    n = len(points)
    for i in range(n):
        p_prev = points[i - 1]
        p_curr = points[i]
        p_next = points[(i + 1) % n]

        if p_curr.y > p_prev.y and p_curr.y > p_next.y:
            if is_convex(p_prev, p_curr, p_next):
                p_curr.type = 'start'
            else:
                p_curr.type = 'split'
        elif p_curr.y < p_prev.y and p_curr.y < p_next.y:
            if is_convex(p_prev, p_curr, p_next):
                p_curr.type = 'end'
            else:
                p_curr.type = 'merge'
        else:
            p_curr.type = 'regular'

def sort_points_for_polygon(points):
   
    cx = sum([p.x for p in points]) / len(points)
    cy = sum([p.y for p in points]) / len(points)

    def polar_angle(p):
        return math.atan2(p.y - cy, p.x - cx)

    sorted_points = sorted(points, key=polar_angle)
    for i,p in enumerate(sorted_points):
        p.ind = i
    return sorted_points

def construct_polygon_dcel(points):
    dcel = DCEL()

    vertices = [dcel.add_vertex(p.x, p.y, i) for i,p in enumerate(points)]

    for i in range(len(vertices)):
        origin = vertices[i]
        destination = vertices[(i + 1) % len(vertices)]
        dcel.add_edge(origin, destination)

    return dcel
