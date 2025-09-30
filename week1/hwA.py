def Sol(n,mush):
    maxMush = 1
    minMush = 1000
    maxPos = 0
    minPos = 0
    sumPos = 0
    sumNeg = 0
    for i in range(n):
        if i % 2 == 0:
            sumPos += mush[i] #Нашли вклад в счастье Вани
        elif i % 2 == 1:
            sumNeg += mush[i] #Нашли суммарное несчастье Вани
	
    beforeMorale = sumPos - sumNeg
    for i in range(0,n,2):
        if mush[i] < minMush:
            minMush = mush[i]
    for i in range(1,n,2):
        if mush[i] > maxMush:
            maxMush = mush[i]   
    afterMorale = (sumPos-minMush + maxMush) - (sumNeg - maxMush + minMush) 
    if beforeMorale > afterMorale:
        return beforeMorale
    else:
        return afterMorale
    
    
           





n = int(input())
mush = list(map(int, input().split()))

print(Sol(n,mush))


