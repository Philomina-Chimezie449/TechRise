def calculate_mean(numbers):
    """to calculate the average of numbers"""
    average=sum(numbers)/len(numbers)        #addition of numbers
    return average                          #return average

def calculate_median(numbers):
    """to find the median(middle) value of numbers"""
    sorted_nos=sorted(numbers)                      #to sort the numbers
    n=len(sorted_nos)                            #to find the length                                #to find the length
    mid=n//2                                    #gets only the mid

    if n%2==0:
        median=(sorted_nos[mid-1]+ sorted_nos[mid])/2
    else:
        median=sorted_nos[mid]
        return median
    
    def calculate_range(numbers):
        """to find the range of numbers"""
        range=max(numbers)-min(numbers)              #subtracts the minimum numbers from the maximum
        return range                                 #returns range
    
    def calculate_sum(numbers):
        """to add numbers"""
        sum=(numbers)                                   #adds up the numbers
        return sum                                      #returns sum


