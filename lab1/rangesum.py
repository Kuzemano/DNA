



def sumit(arr, queries):
    
    prefix = [0]
    
    for x in arr:
        prefix.append(prefix[-1] + x)

    results = []
    for l, r in queries:
        results.append(prefix[r+1] - prefix[l])

    return results



if __name__ == '__main__':
    print(sumit([3, 1, 4, 1, 5], [(1, 3), (0, 2)]))