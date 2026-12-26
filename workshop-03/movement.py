game_map = ["😊", "_", "_", "_", "_", "_", "_", "_", "_"]
pos = 0

while True:
    print("\u001b[2J\u001b[H", end="")
    # print(pos)
    print("".join(game_map))
    
    direction = input("left or right: ")
    can_go_right = (pos + 1) < len(game_map)
    can_go_left = (pos - 1) >= 0
    
    if direction == "d" and can_go_right:
        game_map[pos] = "_"
        game_map[pos + 1] = "😊"
        pos = pos + 1
    elif direction == "a" and can_go_left:
        game_map[pos] = "_"
        game_map[pos - 1] = "😊"
        pos = pos - 1
