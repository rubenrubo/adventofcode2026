with open('input2.txt') as f:
    input = 'r' + f.readline().strip()
pattern = ['r', 'o', 'y', 'g', 'b', 'v']
longest_travel_pattern = ['r', 'v', 'b', 'g', 'y', 'o']

def travel_robot():
    distanceTraveled = 0
    for x in range(len(input)):
        try:
            if input[x] == input[x + 1]:
                distanceTraveled += 6
                continue
            distanceTraveled += (pattern.index(input[x + 1]) - pattern.index(input[x])) % len(pattern)
        except IndexError:
            print(distanceTraveled)

travel_robot(); # part one
input = "".join(sorted(input, key=longest_travel_pattern.index))
travel_robot(); # part two