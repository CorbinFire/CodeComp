"""
ID: cameron24
LANG: PYTHON3
TASK: ride
"""
import sys

sys.stdin = open('ride.in', 'r')
sys.stdout = open('ride.out', 'w')

comet = input()
group = input()

alphabet = dict().fromkeys('abcdefghijklmnopqrstuvwxyz'.upper(),0)
keys = list(alphabet.keys())
for letter in range(len(alphabet)):
    alphabet[keys[letter]] = letter+1

cometnum = 1
groupnum = 1

for l in comet:
    cometnum*=alphabet[l] 
for l in group:
    groupnum*=alphabet[l] 

ans = 'STAY'
if cometnum%47 == groupnum%47:
    ans = 'GO'

print(ans)