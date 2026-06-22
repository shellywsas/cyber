num = int(input("put number "))
memory = int(input("put size "))
def to_binary2(num,memory,nums2):
    now = ""
    sum = 0
    i = len(nums2)-1
    while i>=0:
        if sum+nums2[i]<=num:
            sum+=nums2[i]
            now+="1"
        else:
            now+= "0"
        i-=1    

    while len(now)<memory:
        now = "0" + now
    return now

def create_list(num):
    nums = []
    i = 0
    while 2**i<=num:
        nums.append(2**i)
        i+=1
    return nums
nums2 = create_list(num)
binary = to_binary2(num,memory,nums2)

def rotut (bin):
    newbin = ""
    i = 0
    while i<len(bin):
        if bin[i]=="1":
            newbin += "0"
        else:
            newbin += "1"
        i+=1
    return newbin    

def to_neg (binary):
    shtime1 = rotut(binary)
    shtime = list(shtime1)
    showtime = ""

    i = len(shtime)-1
    while i>=0:
        if shtime[i]=="1":
            shtime[i] ="0"
            i-=1
        else:
            shtime[i] = "1"
            break
    for h in range (len(shtime)):
        showtime+= shtime[h]
                
    return showtime

print(to_neg(binary))

