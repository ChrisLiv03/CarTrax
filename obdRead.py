import time

# dict of PID codes, may use '01' pre if needed (live service mode)
pids = {
    '0C' : {
        'name':'Engine RPM',
        'unit' : 'RPM',
        'formula' : lambda a,b: (a * 256 + b) / 4,
        'bytes' : 2
    },
    '11' : {
        'name':'Throttle Position',
        'unit' : '%',
        'formula' : lambda a: a * 100 / 255,
        'bytes' : 1
    },
    '5C' : {
        'name':'Engine Oil Temperature',
        'unit' : 'F',
        'formula' : lambda a: ((a - 40) * 9/5) + 32,
        'bytes' : 1
    },
    '05' : {
        'name':'Engine Coolant Temperature',
        'unit' : 'F',
        'formula' : lambda a: ((a - 40) * 9/5) + 32,
        'bytes' : 1
    },
    '0D' : {
        'name': 'Speed',
        'unit' : 'mph',
        'formula': lambda a: round(a * 0.621371,0),
        'bytes': 1
    }
}

latestData = {
    '0C': 0,
    '11': 0,
    '5C': 0,
    '05': 0,
    '0D':0
}

def pidRead(can):

    data = can.split()
    pid = data[5]
    req = data[1]

    raw = bytes.fromhex("".join(data[6:]))

    if pid not in pids:
        return f'Unsupported PID {pid}'
    
    definition = pids[pid]

    value = definition['formula'](*raw[:definition['bytes']])

    if req == '7DF':
        return None
    
    
    latestData[pid] = round(value,2)

    return latestData


def readFile():
    with open('data/cayman_cap.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()

        if not lines:
            return None

        line = lines[-1].strip()
        
        if not line or line.startswith('#'):
            return None

        return (pidRead(line))

def dataUp():
    while True:
        result = readFile()
        if result is not None:
            return(result)

        time.sleep(0.01)

dataUp()