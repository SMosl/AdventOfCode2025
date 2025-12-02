import os
import time

def main(part):


    dial_val = 50
    instructions = []
    total = 0

    dir_path = os.path.dirname(os.path.realpath(__file__))
    with open(f"{dir_path}/input.txt", "r") as f:
        while(len(line := f.readline()) != 0):
            instructions.append((line[0], int(line[1:])))

    if part == 1:
        for i in instructions:
            if i[0] == 'L':
                dial_val -= i[1]
                dial_val = dial_val % 100
            
            else:
                dial_val += i[1]
                dial_val = dial_val % 100

            if dial_val == 0:
                total += 1

        return total
    
    else:
        for i in instructions:
            simplified = divmod(i[1], 100)
            total += simplified[0]
            
            if i[0] == 'L':
                if (simplified[1] > dial_val) & (dial_val != 0):
                    total += 1
                dial_val -= simplified[1]
                dial_val = dial_val % 100
            
            else:
                if (simplified[1] > (100 - dial_val)) & (dial_val != 0):
                    total += 1
                dial_val += simplified[1]
                dial_val = dial_val % 100
            
            if dial_val == 0:
                total += 1
        
        return total


if __name__ == "__main__":
    start_time = time.time()
    print(f"Part 1 solution: {main(1)}")
    print("Part 1 finished in %s seconds" % (time.time() - start_time))
    mid_time = time.time()
    print(f"Part 2 solution: {main(2)}")
    print("Part 2 finished in %s seconds" % (time.time() - mid_time))