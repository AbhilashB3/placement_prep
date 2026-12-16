def marriageprocess():
    yield "Bride Groom meeting"
    yield "Engagement"
    yield "Marriage"
    yield "Reception"
a=marriageprocess()
print(next(a))
print(next(a))
print(next(a))
print(next(a)) #After iterating all items it stops iterating and throws a error showing stop iterating