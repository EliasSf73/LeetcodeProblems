def character_frequency(string):
    store=dict()
    for i in range(len(string)):
        current=string[i]
        if current in store:
            store[current]+=1
        else: store[current]=1
    return store
