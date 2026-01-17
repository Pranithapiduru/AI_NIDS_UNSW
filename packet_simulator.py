import random

def generate_packet(features):
    packet = {}
    for f in features:
        packet[f] = random.uniform(0, 1000)
    return packet
