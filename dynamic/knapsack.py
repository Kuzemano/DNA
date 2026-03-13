
# W - kapacitet
# weights - poedinecni(soodvetni) tezini
# values  - poedinecni(soodvetni) vrednosti


def knap(weights, values, W):
    n = len(weights)
    dp = [[0] * (W + 1) for _ in range(n+1)]
    
    print('0: ', dp, end="\n\n")
    for i in range(1, n + 1):
        wt, val = weights[i-1], values[i-1]
        
        for w in range(0, W + 1):
            
            dp[i][w] = dp[i-1][w]
            
            if wt <= w:
                dp[i][w] = max(dp[i][w], val + dp[i-1][w-wt])
        print(str(i)+': ', dp, end="\n\n")
    print( dp[n][W])
    
    




if __name__ == '__main__':
    knap([1, 2, 3], [1, 3, 2], 5)