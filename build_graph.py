# build_graph.py
import numpy as np
from collections import deque

def build_graph(components, terminals, skeleton):
    H, W = skeleton.shape
    visited = np.zeros_like(skeleton, dtype=bool)
    net_id_map = -np.ones_like(skeleton, dtype=int)

    nets = []
    next_net_id = 0
    offsets = [(1,0),(-1,0),(0,1),(0,-1)]

    # Flood-fill wire nets
    for y in range(H):
        for x in range(W):
            if skeleton[y,x] == 1 and not visited[y,x]:
                q = deque([(y,x)])
                visited[y,x] = True
                net_pixels = [(y,x)]
                net_id_map[y,x] = next_net_id

                while q:
                    cy,cx = q.popleft()
                    for dy,dx in offsets:
                        ny,nx = cy+dy, cx+dx
                        if 0<=ny<H and 0<=nx<W:
                            if skeleton[ny,nx]==1 and not visited[ny,nx]:
                                visited[ny,nx] = True
                                net_id_map[ny,nx] = next_net_id
                                q.append((ny,nx))
                                net_pixels.append((ny,nx))

                nets.append({"net_id": next_net_id, "pixels": net_pixels, "terminals": []})
                next_net_id += 1

    # Assign terminals → nearest net
    def closest_net(y, x):
        y = int(round(y))
        x = int(round(x))
        for r in range(5):
            for dy in range(-r, r+1):
                for dx in range(-r, r+1):
                    ny = int(round(y + dy))
                    nx = int(round(x + dx))
                    if 0 <= ny < H and 0 <= nx < W:
                        nid = net_id_map[ny, nx]
                        if nid >= 0:
                            return nid
        return None


    components_list = []
    for comp, termlist in zip(components, terminals):
        components_list.append({
            "component_id": comp["component_id"],
            "class_name": comp["class_name"],
            "terminals": list(range(len(termlist)))
        })

        for tid,(x,y) in enumerate(termlist):
            nid = closest_net(int(y), int(x))

            if nid is not None:
                nets[nid]["terminals"].append({
                    "component_id": comp["component_id"],
                    "terminal_id": tid
                })

    nets = [n for n in nets if len(n["terminals"])>0]

    return {
        "components": components_list,
        "nets": nets
    }
