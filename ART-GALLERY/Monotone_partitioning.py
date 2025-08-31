##GroupID - 13 (21114063_21114105) - Nagasamudram kathik & Taviti Manikanta
##DATE : 10-10-2024
##this is the  code for performing monotone partitioning using line sweep algorithm.



import matplotlib.pyplot as plt
from trapizoidalization import trapezoids_polygon
from utils import plot_points

def check(c, v1, v2):
    p = False
    q = False
    for j in  c:
        if j == v1:
            p = True
        if j == v2:
            q = True
    return p & q
class MonotonePartition:
    def __init__(self, points):
        self.vertices = points
        self.polygons = [list(range(len(points)))]
        
        self.edges = set()
        self.helpers = {}
        self.sweep_line_status = {}  
         
    def update_polygons(self, v1, v2):
        polys = self.polygons
        if v1 > v2:
            v1, v2 = v2, v1
        find_poly = []
        indi = 0
        for c in polys:
            if check(c,v1,v2):
                find_poly = c
        self.polygons.remove(find_poly)
        list1= []
        list2 = []
        l = False
        for c in find_poly:
            if c == v1:
                list1.append(c)
                l = True
            if c == v2:
                list2.append(c)
                l = False
            if l:
                list2.append(c)
            else:
                list1.append(c)
        self.polygons.append(list1)
        self.polygons.append(list2)
    def plot_line(self,vertex,img):
        yl = vertex.y
        plt.axhline(y=yl, color='r', linestyle='--')
        for c in self.edges:
             plt.plot([self.vertices[c[0]].x, self.vertices[c[1]].x], [self.vertices[c[0]].y, self.vertices[c[1]].y], color='green', linestyle='-', alpha=0.8)
        plt.title('monotone partition of the Polygon')
        plt.savefig(f'line_sweep_{img}.png')
        plt.close()
    def partition(self):
        
        sorted_points = sorted(self.vertices, key=lambda p: p.y,reverse=True) 
        
        img = 0
        for vertex in sorted_points:
            
            if vertex.type == "start":
                
                self._handle_start_vertex(vertex)
            elif vertex.type == "end":
                
                self._handle_end_vertex(vertex)
            elif vertex.type == "split":
                
                self._handle_split_vertex(vertex)
            elif vertex.type == "merge":
                
                self._handle_merge_vertex(vertex)
            elif vertex.type == "regular":
                
                self._handle_regular_vertex(vertex)
            trapezoids_polygon(self.vertices)
            self.plot_line(vertex,img)
            plt.clf()
            plt.close()
            img = img+1
        return list(self.edges), self.polygons

    def _handle_start_vertex(self, vertex):
        # Insert the edge into sweep line status and set helper
        self.sweep_line_status[vertex.ind] = vertex
        self.helpers[vertex.ind] = vertex
        
    def _handle_end_vertex(self, vertex):
        prev_index = (vertex.ind- 1) % len(self.vertices)
        if self.helpers.get(prev_index) and self.helpers[prev_index].type == "merge":
            self.update_polygons(vertex.ind, self.helpers[prev_index].ind)
            self.edges.add((vertex.ind, self.helpers[prev_index].ind))
            
        # Remove the edge from sweep line status
        self.sweep_line_status.pop(prev_index, None)

    def _handle_split_vertex(self, vertex):
        # Find the closest edge to the left of the split vertex
        left_edge = self._find_left_edge(vertex)
        if left_edge is not None:
            self.update_polygons(vertex.ind, self.helpers[left_edge].ind)
            self.edges.add((vertex.ind, self.helpers[left_edge].ind))
            self.helpers[left_edge] = vertex
      
        # Insert the new edge and set its helper
        self.sweep_line_status[vertex.ind] = vertex
        self.helpers[vertex.ind] = vertex

    def _handle_merge_vertex(self, vertex):
        prev_index = (vertex.ind - 1) % len(self.vertices)
        if self.helpers.get(prev_index) and self.helpers[prev_index].type == "merge":
            self.update_polygons(vertex.ind, self.helpers[prev_index].ind)
            self.edges.add((vertex.ind, self.helpers[prev_index].ind))
        self.sweep_line_status.pop(prev_index, None)
        
        left_edge = self._find_left_edge(vertex)
        
        if left_edge is not None and self.helpers[left_edge].type == "merge":
            self.update_polygons(vertex.ind, self.helpers[left_edge].ind)
            self.edges.add((vertex.ind, self.helpers[left_edge].ind))
        if left_edge is not None:
            self.helpers[left_edge] = vertex

    def _handle_regular_vertex(self, vertex):
        # Determine if the interior of the polygon lies to the right or left of the vertex
        next_index = (vertex.ind + 1) % len(self.vertices)
        prev_index = (vertex.ind - 1) % len(self.vertices)
        
        if self.vertices[next_index].y < vertex.y:  # Interior is right
            
            if self.helpers.get(prev_index) and self.helpers[prev_index].type == "merge":
                self.update_polygons(vertex.ind, self.helpers[prev_index].ind)
                self.edges.add((vertex.ind, self.helpers[prev_index].ind))
            self.sweep_line_status.pop(prev_index, None)
            self.sweep_line_status[vertex.ind] = vertex
            self.helpers[vertex.ind] = vertex
        else:  # Interior is left
            left_edge = self._find_left_edge(vertex)
          
            if left_edge is not None and self.helpers[left_edge].type == "merge":
                self.update_polygons(vertex.ind, self.helpers[left_edge].ind)
                self.edges.add((vertex.ind, self.helpers[left_edge].ind))
            if left_edge is not None:
                self.helpers[left_edge] = vertex

    def _find_left_edge(self, current_vertex):
   
        current_y = current_vertex.y
        current_x = current_vertex.x
        
        leftmost_edge = None
        leftmost_x = -1
        
        for edge_index, edge_vertex in self.sweep_line_status.items():
            # Get the endpoints of the edge
            v1 = edge_vertex
            v2_index = (edge_index + 1) % len(self.vertices)
            v2 = self.vertices[v2_index]
            
            # Skip if the edge doesn't intersect the horizontal line
            if (v1.y < current_y and v2.y < current_y) or \
            (v1.y > current_y and v2.y > current_y):
                continue
            
            # Calculate x-intersection of the edge with the horizontal line
            if v1.y == v2.y:
                # Horizontal edge
                x_intersect = max(v1.x, v2.x)
            else:
                # Non-horizontal edge
                t = (current_y - v1.y) / (v2.y - v1.y)
                x_intersect = v1.x + t * (v2.x - v1.x)
            
            # Update leftmost edge if this edge is to the left of current vertex
            # and further right than our current leftmost
            if x_intersect < current_x and x_intersect > leftmost_x:
                leftmost_x = x_intersect
                leftmost_edge = edge_index
        
        return leftmost_edge



def monotone_partition1(points):
    
    trapezoids_polygon(points)
    
    partitioner = MonotonePartition(points)
    diagonals, polys = partitioner.partition()
    # for c in diagonals:
    #     plt.plot([points[c[0]].x, points[c[1]].x], [points[c[0]].y, points[c[1]].y], color='red', linestyle='--', alpha=0.8)
   
    # plt.title('monotone partition of the Polygon')
    # plt.xlabel('X')
    # plt.ylabel('Y')
    # plt.show()
    return diagonals, polys



def monotone_partition(dcel):
    points = dcel.vertices
    diagonals,polys  = monotone_partition1(points)
    
    plot_points(points)
    for c in diagonals:
        plt.plot([points[c[0]].x, points[c[1]].x], [points[c[0]].y, points[c[1]].y], color='red', linestyle='--', alpha=0.8)
    plt.title('monotone polygons')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.show()
    dcel.update(diagonals)
    
    return polys, diagonals
