import sys



def jumpin(arr):
    n  = len(arr)
    
    dp = [sys.maxsize] * n
    
    dp[0] = 0
    
    for i in range(1, n):
        dp[i] = min(dp[i-1] + 1, )
        
    




if __name__ == '__main__':
    pass