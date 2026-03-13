



def sortem(arr, target):
    left, right = 0, len(arr) - 1
    
    while left < right:
        s = arr[left] + arr[right]
        
        if s == target:
            return [left, right]
    
        if s < target:
            left+=1
            
        else:
            right-=1





if __name__ == '__main__':
    pass