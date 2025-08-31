
import matplotlib.pyplot as plt
from utils import plot_points, line_intersection
def trapezoids_polygon(points):
   
    sorted_points = sorted(points, key=lambda p: p.y,reverse=True)  
    
    plot_points(points)
    
    for p in sorted_points:
        y_line = p.y
        
        ints = []
        if p.type == "start" or p.type  == "end":
            continue
        for i in range(len(points)):
            p1 = points[i]
            p2 = points[(i + 1) % len(points)] 
            x_intersect = line_intersection(y_line, p1, p2)
            if x_intersect is not None:
                ints.append(x_intersect)
               
        if p.type == "regular":
            ints1 = set(ints)
            ints = list(ints1)
        ints.sort()
        
        for i in range(0, len(ints), 2):
            if i + 1 < len(ints):
                
                plt.plot([ints[i], ints[i + 1]], [y_line, y_line], color='orange', linestyle='--', alpha=0.8)
  
def trapezoidalize_polygon(points):
    trapezoids_polygon(points)
    plt.title('Trapezoidalization of the Polygon')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()