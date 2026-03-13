




def iniserti(arr, k, x, n):
    for i in range(n, k-1, -1):
        arr[i+1] = arr[i]

    arr[k] = x


if __name__ == '__main__':
    pass