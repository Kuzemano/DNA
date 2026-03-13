



def dupli1(arr):
    
    n = len(arr)
    dp = [0] * (n+1)
    result = []
    for i in arr:
        if dp[i] == 1:
            result.append(i)
        else:
            dp[i]+=1
    
    print(result, end="\n")








if __name__ == '__main__':
    dupli1([1, 3, 4, 1, 4, 9, 4, 6, 9])





