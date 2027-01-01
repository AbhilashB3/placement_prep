f=open("name.txt","a+")
f.write('''
janaaaa
ganaaa
''')
print(f.readlines())
f.seek(0)
f.tell()