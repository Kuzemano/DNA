

def robber(houses):
    n = len(houses)
    
    if n == 0: return 0
    if n == 1: return houses[0]
    
    dp = [0] * n 
    dp[0] = houses[0]
    
    for i in range(1, n):
        dp[i] = max(dp[i], houses[i] + (dp[i-2] if i>1 else 0))   
    
    
    
    print(dp[n-1], end="\n")
    print(dp)




if __name__ == '__main__':
    robber([2, 7, 9, 3, 1, 3])