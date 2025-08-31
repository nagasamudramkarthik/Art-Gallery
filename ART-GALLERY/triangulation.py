
##GroupID - 13 (21114063_21114105) - Nagasamudram kathik & Taviti Manikanta
##DATE : 10-10-2024
##this is the  code for performing triangulation of each monotone polygon using line sweep algorithm 
## and ear removal algorithm.



import matplotlib.pyplot as plt
from utils import plot_points

class Triangulation:
    def __init__(self, polygon, vertices):
        self.polygon = polygon
        self.vertices = vertices
        self.triangles = []

    def triangulate(self):
        for poly in self.polygon:
            self._triangulate_monotone(poly)
        return self.triangles

    def _triangulate_monotone(self, poly):
      
        sorted_vertices = sorted(poly, key=lambda v: self.vertices[v].y, reverse=True)
        
        
        stack = [sorted_vertices[0], sorted_vertices[1]]
        
        for i in range(2, len(sorted_vertices)):
            current_vertex = sorted_vertices[i]
            
            if self._is_different_chain(current_vertex, stack[-1]):
                
                while len(stack) > 1:
                    self._add_triangle(stack.pop(), stack[-1], current_vertex)
                stack = [sorted_vertices[i-1], current_vertex]
            else:
             
                while len(stack) > 1:
                    top_vertex = stack.pop()
                    self._add_triangle(top_vertex, stack[-1], current_vertex)
                stack.append(current_vertex)
    
    def _is_different_chain(self, v1, v2):
       
        return (v1 < v2) if v1 % 2 == 0 else (v1 > v2)

    def _add_triangle(self, v1, v2, v3):
 
        self.triangles.append((v1, v2, v3))
def is_point_in_triangle(p, a, b, c):
    def sign(p1, p2, p3):
        return (p1.x - p3.x) * (p2.y - p3.y) - (p2.x - p3.x) * (p1.y - p3.y)
    
    d1 = sign(p, a, b)
    d2 = sign(p, b, c)
    d3 = sign(p, c, a)
    
    has_neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
    has_pos = (d1 > 0) or (d2 > 0) or (d3 > 0)

    return not (has_neg and has_pos)


def is_ear(polygon, i, dcel):
    n = len(polygon)
    prev = dcel.vertices[polygon[(i-1)% n]]
    curr = dcel.vertices[polygon[i]]
    next = dcel.vertices[polygon[(i+1) % n]]

    def cross(o, a, b):
        return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x)
    
    if cross(prev, curr, next) <= 0:
        return False  

    for j in range(n):
        if j == i or j == (i-1) % n or j == (i+1) % n:
            continue
        if is_point_in_triangle(dcel.vertices[polygon[j]], prev, curr, next):
            return False  
    
    return True


def triangulate_polygon(points, dcel):
    polygon = points
    n = len(polygon)
    triangles = []
    diag = []
    while n > 3:
        for i in range(n):
            if is_ear(polygon, i, dcel):
                prev = polygon[(i-1)% n]
                curr = polygon[i]
                next = polygon[(i+1) % n]
                
           
                diag.append([prev,next])
                dcel.add_edge(dcel.vertices[prev],dcel.vertices[prev])
                triangles.append([prev, curr, next])
                
             
                polygon.pop(i)  
                n -= 1
                break

    
    triangles.append(polygon)
    return triangles, diag

def triangulate(polygons, dcel, diago):
    triangles = []
    diagonals = diago
    points = dcel.vertices
    for poly in polygons:
        
        trai, diag =triangulate_polygon(poly, dcel)
        for c in trai:
            triangles.append(c)
        for j in diag:
             diagonals.append(j)
    
    
    plot_points(points)
    for c in diagonals:
        plt.plot([points[c[0]].x, points[c[1]].x], [points[c[0]].y, points[c[1]].y], color='green', linestyle='-', alpha=0.8)

    plt.title('triangulation of the Polygon')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()
    return triangles, diagonals