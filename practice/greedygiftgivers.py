"""
ID: cameron24
LANG: PYTHON3
TASK: gift1
"""
import sys

sys.stdin = open('gift1.in', 'r')
sys.stdout = open('gift1.out', 'w')

givers = {}
people = int(input())
for i in range(people):
    givers[input()] = 0

for i in range(people):
    person = input()
    money, howmanypeople = map(int,input().split())
    givers[person] -= money
    if howmanypeople == 0:
        continue
    amount = money//howmanypeople
    extra = money - (amount*howmanypeople)
    for j in range(howmanypeople):
        givers[input()] += amount

    givers[person] += extra

for person in givers:
    print(person,givers[person])
