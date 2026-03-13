

def min_max_pages(chapters, students):
    left, right = max(chapters), sum(chapters)
    
    while left < right:
        mid = (left + right) // 2
        
        if can_split(chapters, students, mid):
            right = mid
        else:
            left = mid + 1
            
    return left
        
        
    


def can_split(chapters, students, limit):
    curr_student = 1
    total = 0
    for pages in chapters:
        if total + pages > limit:
            curr_student += 1
            total = pages
            if curr_student > students:
                return False
        
        else:
            total += pages
    
    return True
    
    
    
    

if __name__ == '__main__':
   print(min_max_pages([7,2,5,10,8], 2))





