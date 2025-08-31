class DCELVertex:
    def __init__(self, x, y, index):
        self.x = x
        self.y = y
        self.type = None
        self.ind = index
        self.incident_edge = None  
        self.color = -1
class DCELEdge:
    def __init__(self, origin):
        self.origin = origin        
        self.twin = None            
        self.next = None            
        self.prev = None            
        self.face = None            

class DCELFace:
    def __init__(self, index, edge):
        self.ind = index
        self.edge = edge        

class DCEL:
    def __init__(self):
        self.vertices = []
        self.edges = []
        self.faces = []

    def add_vertex(self, x, y, index):
        vertex = DCELVertex(x, y, index)
        self.vertices.append(vertex)
        return vertex

    def add_edge(self, origin, destination):
        # Create two half-edges for the edge
        edge1 = DCELEdge(origin)
        edge2 = DCELEdge(destination)
        
        edge1.twin = edge2
        edge2.twin = edge1
        
        self.edges.append(edge1)
        self.edges.append(edge2)
        return edge1, edge2
    def add_face(self, index, edg):
        face = DCELFace(index,edg)
    def update(self, edges):
        for edg in edges:
            self.add_edge(self.vertices[edg[0]],self.vertices[edg[1]])

    def print(self):
        print("Vertices:")
        for i, v in enumerate(self.vertices):
            print(f"  Vertex {i}: ({v.x}, {v.y})")

        print("\nEdges:")
        for i, e in enumerate(self.edges):
            print(f"  Edge {i}: From ({e.origin.x}, {e.origin.y})")
