# settings.py
# 
# A module for storing data in non-volatile memory, using the nvm module built into circuit python.
# 
# Stores data in a set number of slots, each with a fixed length. Any type of data can be stored, ASCII-encoded.
# 
# You can run len(microcontroller.nvm) to determine the amount of non-volatile memory in your micro controller.
# Set the size of each slot using SLOT_SIZE; the number of slots will be determined automatically.
# 
# load() returns the full set of saved data as a dictionary.
# read_slot(num) returns the data saved at index num
# write_slot(num, data) writes data to the index num

import microcontroller
import json

nvm = microcontroller.nvm # simple alias
NVM_SIZE = len(nvm) # number of bytes available in memory


SLOT_SIZE = 128                              # the size of each slot
NUM_SLOTS = (NVM_SIZE - NVM_SIZE // SLOT_SIZE) // SLOT_SIZE         # the number of slots

def write_slot(i, value):
    payload = json.dumps(value).encode("utf-8")
    data_length = len(payload)
    if data_length > SLOT_SIZE:
        raise ValueError("value too large for slot. Only {SLOT_SIZE} bytes per slot.")
    start = NUM_SLOTS + i * SLOT_SIZE
    nvm[start:start + data_length] = payload   # data first
    nvm[i] = data_length                      # length last
    print(f"Data stored: {value}, {data_length} bytes written out of a max {SLOT_SIZE}")

def read_slot(i):
    n = nvm[i]
    if n == 0 or n > NUM_SLOTS:
        return None
    start = NUM_SLOTS + i * SLOT_SIZE
#     print(i, n, start, nvm[start:start+n])
    try:
        return json.loads(bytes(nvm[start:start+n]).decode("utf-8"))
    except Exception:                           # corrupted data
        return None # ValueError("Error Reading slot")
    
def load():
    """Call once at boot. Fills the global settings dict from nvm."""
    stored_lengths = nvm[0:NUM_SLOTS]
    num_settings = 0
    
    val = {}
    for i in range(NUM_SLOTS):
        slot_length = stored_lengths[i]
        if slot_length > 0:
            temp = read_slot(i)
            if temp:
                val[i] = temp
                num_settings+=1
    print(f"Loaded {num_settings} settings, max of {NUM_SLOTS} slots of size {SLOT_SIZE} bytes.")
    return val
