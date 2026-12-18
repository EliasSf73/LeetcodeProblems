"""keep only characters that occur exactly once in the input."""

# def character_frequency(string):
#     store=dict()
#     for i in range(len(string)):
#         current=string[i]
#         if current in store:
#             store[current]+=1
#         else: store[current]=1
#     return store






def characters_appearing_once(text: str) -> str:
    """Return the characters that occur exactly once, in their input order."""
    #1. first make dictionary of characters with their count
    store=dict()
    for i in range(len(text)):
        current= text[i]
        if current in store:store[current]+=1
        else:
            store[current]=1
    return "".join([x for x in store if store[x]==1])



   

    # raise NotImplementedError
