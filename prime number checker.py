def check_prime(check, show_factor = False):
    prime = True
    for i in range(2, check//2 + 1):
        if check % i == 0:
            prime = False
            if show_factor:
                print(f"{i} is a factor!")
            else:
                break
    return prime
        
def find_primes(Range):
    primes = []
    for i in range(Range[0], Range[1] + 1):
        if check_prime(i):
            primes.append(i)
    print(primes)

#check = int(input("Check: "))

#if check_prime(check, True):
#    print(f"{check} is a prime number.")
#else:
#    print(f"{check} is not a prime number.")

Range = int(input("Check up from: ")), int(input("Check up to:   "))

find_primes(Range)
