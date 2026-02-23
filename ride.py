"""
ID: cameron24
LANG: PYTHON3
TASK: ride
"""
import sys

sys.stdin = open('ride.in', 'r')
sys.stdout = open('ride.out', 'w')
comet = 'COMETQ'
group = 'HVNGAT' 

alphabet = dict().fromkeys('abcdefghijklmnopqrstuvwxyz'.upper(),0)
keys = list(alphabet.keys())
for letter in range(len(alphabet)):
    alphabet[keys[letter]] = letter+1

cometnum = 1
groupnum = 1

for n in range(6):
    cometnum*=alphabet[comet[n]] 
    groupnum*=alphabet[group[n]] 


if cometnum%47 == groupnum%47:
    print('GO')
else:
    print('STAY')