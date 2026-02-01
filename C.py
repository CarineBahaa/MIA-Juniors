def filter_guests(guestlist):
    vowels = 'AEIOU'
    finallist = []
    for guest in guestlist:
        if guest[0].upper() not in vowels :
            finallist.append(guest)
        else:
            continue
    print(finallist)
x = input("Enter guest list : ").split()
filter_guests(x)