def factorial(n):
  if n < 0:
    return "Factorials of negative no.s do not exist"
  else :
    f = 1
    for i in range(1,n+1):
      f*=i
    print(f)

if __name__ == "__main__":
  factorial(6)
# output : 720
