while True:
    H = input("please enter an integer hour, from 0 to 23:")
    M = input("please enter an integer minute, from 0 to 59:")
    try:
        H = int(H)
        M = int(M)
    except:
        print("Invalid time")
        continue
    if H < 0 or H > 23 or M < 0 or M > 59:
        print("Invalid time")
        continue
    if H == 0:
        H = 12
        if M < 10:
            print("The time is:", H,":","0"+str(M),"AM",sep="")
        else:
            print("The time is:", H,":",M,"AM",sep="")
    elif H < 12:
        if M < 10:
            print("The time is:", H,":","0"+str(M),"AM",sep="")
        else:
            print("The time is:", H,":",M,"AM",sep="")
    elif H == 12:
        if M < 10:
            print("The time is:", H,":","0"+str(M),"PM",sep="")
        else:
            print("The time is:", H,":",M,"PM",sep="")
    else:
        if M < 10:
            print("The time is:", H-12,":","0"+str(M),"PM",sep="")
        else:
            print("The time is:", H-12,":",M,"PM",sep="")
    break
