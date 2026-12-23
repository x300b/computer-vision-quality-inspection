"""Dependency-free grayscale inspection using thresholding and connected components."""
from collections import deque

def components(image, threshold=100):
    height,width=len(image),len(image[0])
    visited=set();regions=[]
    for y in range(height):
        for x in range(width):
            if (x,y) in visited or image[y][x]>=threshold:continue
            queue=deque([(x,y)]);visited.add((x,y));pixels=[]
            while queue:
                px,py=queue.popleft();pixels.append((px,py))
                for nx,ny in ((px+1,py),(px-1,py),(px,py+1),(px,py-1)):
                    if 0<=nx<width and 0<=ny<height and (nx,ny) not in visited and image[ny][nx]<threshold:
                        visited.add((nx,ny));queue.append((nx,ny))
            xs,ys=zip(*pixels)
            regions.append({"area":len(pixels),"box":(min(xs),min(ys),max(xs),max(ys)),
                            "centroid":(sum(xs)/len(xs),sum(ys)/len(ys))})
    return regions

def inspect(image,min_area=12):
    defects=[r for r in components(image) if r["area"]>=min_area]
    return {"pass":not defects,"defects":defects}

if __name__=="__main__":
    image=[[220]*60 for _ in range(40)]
    for y in range(12,18):
        for x in range(20,29): image[y][x]=20
    result=inspect(image)
    assert result["defects"][0]["area"]==54
    print(result)

