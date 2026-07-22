#Routings inspired by google maps
from collections import deque
graph={
    "Hyderabad": ["Vijayawada", "Warangal"],
    "Vijayawada": ["Hyderabad", "Warangal"],
    "Warangal": ["Hyderabad", "Vijayawada"],
    "Secunderabad": ["Hyderabad", "Kukatpally"],
    "Gachibowli": ["Hyderabad", "Jubilee Hills"],
    "Kukatpally": ["Secunderabad", "Jubilee Hills"],
    "Jubilee Hills": ["Gachibowli", "Kukatpally"]
}
def bfs(start,destination):
    visited=[]
    queue=deque()
    queue.append([start])
    while queue:
        path=queue.popleft()
        city=path[-1]
        if city==destination:
            return path
        if city not in visited:
            visited.append(city)
            for neighbor in graph.get(city, []):
                new_path=list(path)
                new_path.append(new_path)
    return None
while True:
    print("\n---google maps route finder----")
    print("1.Display cities")
    print("2.find route")
    print("3.display map")
    print("4.add new route")
    print("5.Exit")
    choice=int(input("enter your choice:"))
    if choice==1:
        print(" Available cities")
        for city in graph:
            print(city)
    elif choice==2:
        start=input("enter source")
        destination=input("enter destination")
        if start not in graph or destination not in graph:
            print("city not found!!!")
        else:
            route=bfs(start,destination)
            if route:
                print("\n shortest route:")
                print("->.join(route)")
            else:
                print("no route available")
    elif choice==3:
        print("Road network")
        for city in graph:
            print(city,":",graph[city])
    elif choice==4:
        city1=input("enter first city:")
        city2=input("enter second city:")
        if city1 not in graph:
            graph[city1]=[]
        if city2 not in graph:
            graph[city2]=[]
        graph[city1].append(city2)
        graph[city2].append(city1)
        print("road added successfully")
    elif choice==5:
        print("navigation closed")
    else:
        print("invaild choice")
        
