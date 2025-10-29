def is_prime(number):
    while i<number:
       if number % i==0:
            return false
        i+=1
    return True
def find_primes(start,end):
    primes=[]
    num=start
    while num<=end:
        if is_prime(num):
            prime.append(num)
        num+=1
    return primes
print(find_primes(1,20))            

