f = open ("feer.txt", "a")
f.write(" \nsamooo ya")
f.close()

f = open ("feer.txt")
print (f.read())
f.close()

f = open ("hi there!.txt", "w")
f.write ("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-=[]{}|;:',.<>?/`~")
f.close()

f = open ("hi there!.txt")
print (f.read())
g = f
f.close()



