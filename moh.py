import base64
import marshal
import gzip

print("""
  ╔═══════════╗
  ║  ▄▄   ▄▄  ║
  ║ █  █ █  █ ║
  ║ █▄▄█ █▄▄█ ║
  ║    ▄▄▄    ║
  ║   █   █   ║
  ╚═══════════╝
   🇩🇿  chakor
""")

print("marshal: 1")
print("gzip: 2")
print("base64: 3")


def moh(a, n):
    a = a.strip()
    n = n.strip()

    if a == "1" and n == "encrypt":
        b = input("Enter text to encrypt: ")
        c = b.encode()
        d = marshal.dumps(c)
        r = base64.b64encode(d).decode()
        print(r)

    elif a == "1" and n == "decrypt":
        raw = input("Enter encrypted text: ")
        d = base64.b64decode(raw)
        c = marshal.loads(d)
        print(c.decode())

    elif a == "2" and n == "encrypt":
        b = input("Enter text to encrypt: ")
        c = b.encode()
        d = gzip.compress(c)
        r = base64.b64encode(d).decode()
        print(r)

    elif a == "2" and n == "decrypt":
        raw = input("Enter encrypted text: ")
        d = base64.b64decode(raw)
        c = gzip.decompress(d)
        print(c.decode())

    elif a == "3" and n == "encrypt":
        b = input("Enter text to encrypt: ")
        c = b.encode()
        r = base64.b64encode(c).decode()
        print(r)

    elif a == "3" and n == "decrypt":
        raw = input("Enter encrypted text: ")
        c = base64.b64decode(raw)
        print(c.decode())

    else:
        print("no")


while True:
    a = input("Choose 1, 2, 3 (or q to quit): ")
    if a.lower() == "q":
        break
    n = input("Type 'encrypt' or 'decrypt': ")
    moh(a, n)
