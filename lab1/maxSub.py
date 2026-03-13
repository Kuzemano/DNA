import numpy as np


def max_sub(arr):
    n = len(arr)
    
    dp = [0] * (n)
    dp[0] = arr[0]
    
    maxi = arr[0]
    for i in range(1, n):
        maxi = max(arr[i], dp[i-1] + arr[i]) # sum ending at i       
        
        dp[i] = max(dp[-1], maxi) # max sum
    
    print(dp)
    print(np.max(dp))



if __name__ == '__main__':
    max_sub([2, -7, 9, 3, 1, -1])