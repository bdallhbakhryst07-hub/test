from pyDes import des, PAD_PKCS5
import binascii

key = b"12345678"

cipher = des (key,padmode=PAD_PKCS5)
massege = input("enter ur massge:")
f = open ("mas.txt", "w")
f.write(massege)
f.close ()
f = open ("mas.txt")
maes = f.read()
f.close()
# التشفير
encrypt = cipher.encrypt(maes.encode("utf-8"))
f = open ("de.txt","w")
f.write(str(encrypt))
f.close
print ("massge after encrypt:", binascii.hexlify(encrypt))
#فك التشفير
decrypted = cipher.decrypt(encrypt)

print("after decrypt:", decrypted.decode("utf-8"))







