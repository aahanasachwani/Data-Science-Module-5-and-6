def maze_path(r, c, path=""):
    if r == 1 and c == 1:
        print(path)
        return
    
    if r > 1:
        maze_path(r - 1, c, path + "D")
    
    if c > 1:
        maze_path(r, c - 1, path + "R")

maze_path(3, 3)