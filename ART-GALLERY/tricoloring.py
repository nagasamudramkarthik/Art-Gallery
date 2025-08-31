##GroupID - 13 (21114063_21114105) - Nagasamudram kathik & Taviti Manikanta
##DATE : 10-10-2024
##this is the  code for extracting dual graph and performing 3-coloring.

import numpy as np
import matplotlib.pyplot as plt
from utils import plot_points


class Coloring(object):
    def __init__(self, dcel, listTriangle):
        
        self.colors = {v.ind: -1 for v in dcel.vertices}

        # Creating Dual Graph
        self.vdual = {i: listTriangle[i] for i in range(len(listTriangle))}
        self.edual = {}
        
        for i in range(len(listTriangle)):
            for j in range(i+1, len(listTriangle)):
                triangle_i = listTriangle[i]
                triangle_j = listTriangle[j]
              
                if len(set(triangle_i) & set(triangle_j)) > 1:
                    if i not in self.edual:
                        self.edual[i] = []
                    if j not in self.edual:
                        self.edual[j] = []
                    if j not in self.edual[i]:
                        self.edual[i].append(j)
                    if i not in self.edual[j]:
                        self.edual[j].append(i)

    def DFS(self, s):
        visited, stack = set(), [s]
        while stack:
            vertex = stack.pop()
            if vertex not in visited:
                colorsum = (self.colors[self.vdual[vertex][0]] + 
                            self.colors[self.vdual[vertex][1]] + 
                            self.colors[self.vdual[vertex][2]])

             
                if colorsum < 3:
                    if self.colors[self.vdual[vertex][0]] == -1:
                        self.colors[self.vdual[vertex][0]] = 3 - self.colors[self.vdual[vertex][1]] - self.colors[self.vdual[vertex][2]]
                    elif self.colors[self.vdual[vertex][1]] == -1:
                        self.colors[self.vdual[vertex][1]] = 3 - self.colors[self.vdual[vertex][0]] - self.colors[self.vdual[vertex][2]]
                    elif self.colors[self.vdual[vertex][2]] == -1:
                        self.colors[self.vdual[vertex][2]] = 3 - self.colors[self.vdual[vertex][0]] - self.colors[self.vdual[vertex][1]]

                visited.add(vertex)
                adj = set(self.edual.get(vertex, []))- visited
               
                stack.extend(set(self.edual.get(vertex, [])) - visited)
    def plot_it(self, v1, v2, dcel):
        x1 = dcel.vertices[self.vdual[v1][0]].x
        x2 = dcel.vertices[self.vdual[v1][1]].x
        x3 = dcel.vertices[self.vdual[v1][2]].x

        y1 = dcel.vertices[self.vdual[v1][0]].y
        y2 = dcel.vertices[self.vdual[v1][1]].y
        y3 = dcel.vertices[self.vdual[v1][2]].y

        cen1 = (x1+x2+x3)/3
        cen2 = (y1+y2+y3)/3

        x11 = dcel.vertices[self.vdual[v2][0]].x
        x22 = dcel.vertices[self.vdual[v2][1]].x
        x33 = dcel.vertices[self.vdual[v2][2]].x

        y11 = dcel.vertices[self.vdual[v2][0]].y
        y22 = dcel.vertices[self.vdual[v2][1]].y
        y33 = dcel.vertices[self.vdual[v2][2]].y

        cen11 = (x11+x22+x33)/3
        cen22 = (y11+y22+y33)/3
       
       
        plt.plot(cen1, cen2, marker='o', linestyle='-', color='lightcoral')
        plt.plot(cen11, cen22, marker='o', linestyle='-', color='lightcoral')
        plt.plot([cen1, cen11], [cen2, cen22], color='yellow', linestyle='-', alpha=0.8)
        

    def plot_dag(self, dcel, diagonals):
        plot_points(dcel.vertices)
        points = dcel.vertices
        for c in diagonals:
            plt.plot([points[c[0]].x, points[c[1]].x], [points[c[0]].y, points[c[1]].y], color='green', linestyle='-', alpha=0.8)
        visited, stack = set(), [0]
        while stack:
            vertex = stack.pop()
            
            if vertex not in visited:
                visited.add(vertex)
                adj = set(self.edual.get(vertex, [])) - visited
                adj = list(adj)
                for c in adj:

                    self.plot_it(vertex, c, dcel)
                stack.extend(set(self.edual.get(vertex, [])) - visited)
        plt.title('DAG of the Polygon')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.show()
    def plot_3color(self,dcel):
        points = dcel.vertices
        plot_points(points)
        for c in points:
           if c.color == 0:
             plt.plot(c.x, c.y, marker='o', color='r',alpha = 0.8)
           if c.color == 1:
             plt.plot(c.x, c.y, marker='o', color='gold')
           if c.color == 2:
            plt.plot(c.x, c.y, marker='o', color='g')
        plt.title('3-Coloring of the Polygon')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.show()
    def plot_guards(self,dcel,points):
    
        plot_points(dcel.vertices)
        for j in points:
            plt.plot(j[0], j[1], marker='o',markersize = 10, color='r',alpha = 0.8)
        plt.title(' vertex guards for the Polygon')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.show()
    def colorize(self, dcel, diags):
        # Start with the first triangle and color its vertices

        self.plot_dag(dcel, diags)
        start = 0
        self.colors[self.vdual[start][0]] = 0
        self.colors[self.vdual[start][1]] = 1
        self.colors[self.vdual[start][2]] = 2
       
        
        self.DFS(start)
        
        
        for l in dcel.vertices:
            l.color = self.colors[l.ind]
        guards,count = self.findMinColor(dcel)
        print("Minimum no. of guards reguired are", count)
        print("guards can be placed at", guards )
        self.plot_3color(dcel)
        self.plot_guards(dcel,guards)
        return guards,count 

    def findMinColor(self,dcel):
        rcount, gcount, bcount = 0, 0, 0
        r, y, g = [], [], []
        out = set()
    
        for t in dcel.vertices:
            
                if t.color == 0:
                    rcount += 1
                    r.append((t.x,t.y))
                elif t.color  == 1:
                    gcount += 1
                    y.append((t.x,t.y))
                elif t.color == 2:
                    bcount += 1
                    g.append((t.x,t.y))
               

        if rcount == gcount == bcount:
            return r, rcount
        if rcount <= gcount and rcount <= bcount:
            return r, rcount
        if gcount <= rcount and gcount <= bcount:
            return y, gcount
        if bcount <= rcount and bcount <= gcount:
            return g, bcount
