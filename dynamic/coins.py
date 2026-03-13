import sys




def optiCoin(coins, ammount):
    dp = [sys.maxsize] * (ammount+1)
    dp[0] = 0
    
    for a in range(1, ammount+1):
        for c in coins:
            if c<=a:
                dp[a] = min(dp[a], dp[a-c] + 1)

    print(dp[ammount]) 




if __name__ == '__main__':
    optiCoin([1, 2, 5], 11)