# Exercise 1
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for i in range(5):
    Queue.append(-1)

def IsEmpty():
    global HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return True
    else:
        return False

def IsFull():
    global HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return True
    else:
        return False


# Exercise 2
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for i in range(5):
    Queue.append(-1)

def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return False
    if NumberItems == 0:
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True

for x in [10, 20, 30, 40, 50]:
    Enqueue(x)

def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return -1
    Data = Queue[HeadPointer]
    NumberItems -= 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    else:
        HeadPointer += 1
        if HeadPointer == 5:
            HeadPointer = 0
    return Data


# Exercise 3
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for i in range(5):
    Queue.append(-1)

def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return False
    if NumberItems == 0:
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True

def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return -1
    Data = Queue[HeadPointer]
    NumberItems -= 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    else:
        HeadPointer += 1
        if HeadPointer == 5:
            HeadPointer = 0
    return Data


# Exercise 4
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for i in range(5):
    Queue.append(-1)

def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return False
    if NumberItems == 0:
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True

for x in [10, 20, 30, 40, 50]:
    Enqueue(x)

def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return -1
    Data = Queue[HeadPointer]
    NumberItems -= 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    else:
        HeadPointer += 1
        if HeadPointer == 5:
            HeadPointer = 0
    return Data

def Peek():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return -1
    else:
        Data = Queue[HeadPointer]
        return Data

def ShowQueue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return ""
    st = ""
    for k in range(NumberItems):
        st = st + str(Queue[(HeadPointer + k) % 5]) + " "
    return st.strip()


# Exercise 5
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
for i in range(5):
    Queue.append(-1)

def Enqueue(data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return False
    if NumberItems == 0:
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = data
    NumberItems += 1
    return True

def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return -1
    Data = Queue[HeadPointer]
    NumberItems -= 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    else:
        HeadPointer += 1
        if HeadPointer == 5:
            HeadPointer = 0
    return Data

def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    for i in range(5):
        Queue[i] = -1
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
    for song in Songs:
        Enqueue(song)
    played_songs = []
    for j in range(Plays):
        current_song = Dequeue()
        if current_song == -1:
            break
        played_songs.append(current_song)
        Enqueue(current_song)
    return played_songs
