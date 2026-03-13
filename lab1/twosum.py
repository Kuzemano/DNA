


def sum1(arr, target):
    seen = {}
    
    for i, x in enumerate(arr):
        complement = target - x
        if complement in seen:
            return [seen[complement], i]
        seen[x] = i





if __name__ == '__main__':
    print(sum1([2, 6, 9, 3, 1], 10))