#rules = {item>=200 -> needs a whole truck}, {item<200 can be paired to sum<=300}, {truck capacity: 300}





def min_trucks(items):
    
    item_list = [item for item in items if item < 200]
    counter = len(items) - len(item_list)
    item_list.sort()
    #[50, 100, 150]
    
    left, right = 0, len(item_list)-1
    while left <= right:
        counter +=1
        
        s = item_list[left] + item_list[right]
        
        if s <= 300:
            left+=1
        
        else:
            right -=1
            
    return counter    

        
    
    


if __name__ == '__main__':
    print(min_trucks([100,150,250,50,300]))