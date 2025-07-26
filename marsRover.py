import sys
import json

def marsRover(details):
    
    plateau_map = details["plateau_map"]

    initial_state = details["initial_state"]
    x, y = initial_state["position"]
    direction = initial_state["direction"]

    max_power = details["max_power"]
    power = max_power

    charging_rate = details["charging_rate"]
    command_sequence = details["command_sequence"]

    
    scientificData = 0
    status = "Mission Successful"
    

    W = len(plateau_map)
    H = len(plateau_map[0])

    DIRECTIONS = ['N', 'E', 'S', 'W']
    dirIDX = DIRECTIONS.index(direction)
    
    MOVES = {'N': (0, 1), 'E': (1, 0), 'S': (0, -1), 'W': (-1, 0)}
    MOVE_COSTS = {'E': 1, 'R': 2, 'C': 1, 'A': 1}


    def getCurrentTerrain(cx, cy):
        map_row = H - 1 - cy
        return plateau_map[map_row][cx]

    for cmd in command_sequence:
        cost = 0

        if cmd in ('L', 'R'):
            cost = 1
            if power < cost:
                status = "Mission Failed: Power Depleted During Rotation"
                power -= cost
                break
            power -= cost
            dirIDX = (dirIDX + (1 if cmd == 'R' else -1) + 4) % 4
            direction = DIRECTIONS[dirIDX]

        elif cmd == 'M':
            dx, dy = MOVES[direction]
            nextX, nextY = x + dx, y + dy

            if not (0 <= nextX < W and 0 <= nextY < H):
                status = "Mission Failed: Invalid Move - Moved out of Boundary"
                break

            target_terrain = getCurrentTerrain(nextX, nextY)
            if target_terrain == 'X':
                status = "Mission Failed: Invalid Move - Moving into Obstacle "
                break
            
            cost = MOVE_COSTS.get(target_terrain, 1)
            if power < cost:
                status = "Mission Failed: Power Depleted During Movement"
                power -= cost
                break
            
            power -= cost
            x, y = nextX, nextY

        elif cmd == 'P':
            cost = 1
            if power < cost:
                status = "Mission Failed: Power Depleted During Anomaly Processing"
                power -= cost
                break
            
            power -= cost
            scientificData += 1

        if getCurrentTerrain(x, y) == 'C':
            power = min(max_power, power + charging_rate)

    if status != "Mission Successful":
        scientificData = 0

    final_state = {
        "position": [x, y],
        "direction": direction,
        "power": max(0, power),
        "scientificData": scientificData,
    }

    return {
        "final_state": final_state,
        "status": status
    }

    

def main():
    inputJSON = sys.stdin.read()
    details = json.loads(inputJSON)
    result = marsRover(details)
    print("\n\n") 
    print(json.dumps(result, indent=2))
   

if __name__ == "__main__":
    main()