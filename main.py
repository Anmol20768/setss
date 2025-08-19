seta={1,2,3,4,5}
setb={1,3,5,7,9}

setc=seta.intersection(setb)
print(setc)

setd=seta.union(setb)
print(setd)

print(seta.difference(setb))
print(seta.symmetric_difference(setb))