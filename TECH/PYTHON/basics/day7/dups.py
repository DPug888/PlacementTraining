def dupli(*args):
    count = 0
    seen = []
    for i in args:
        if i in seen:
            print(i)
        else:
            seen = seen + [i]
dupli(10,20, 10, 30)



