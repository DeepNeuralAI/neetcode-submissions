class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1

    def count(self, point: List[int]) -> int:
        qx, qy = point
        res = 0
        
        for (px, py) in self.points.keys():
            # Filter diagonal points
            if px == qx or qy == py or abs(px - qx) != abs(py - qy):
                continue
            
            res += (
                self.points.get((px, py), 0) *
                self.points.get((px, qy), 0) * 
                self.points.get((qx, py), 0) 
            )
        return res
            



        
