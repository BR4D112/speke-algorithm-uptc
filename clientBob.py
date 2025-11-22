import socket
import secrets
p= 32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389647960126939249806625440700685819469589938384356951833568218188663
p2= 0xFFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DDEF9519B3CD3A431B

def generate_private_key():
    hex_p = hex(p)
    print(f"Decimal representation of p2: {int(p2)}")
    print(f"decimal of p: {p}")
    print(f"Hexadecimal representation of p: {hex_p}")
    print(f"length of p in bytes: {len(hex_p) // 2 - 1}")
    print(f"length of p2 in bytes: {(p2.bit_length() + 7) // 8}")
    private_key = secrets.token_hex(len(hex_p) // 2 - 1)
    return int(private_key, 16)
def main():
    print(f"private key {generate_private_key()}")
    print("Hello from clientBob.py")
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = ('localhost', 8080)
    client.connect(server_address)
    try:
        message = "Hello, Server! This is clientBob."
        print(f"Sending: {message}")
        client.sendall(message.encode())
        data = client.recv(1024)
        print(f"Received from server: {data.decode()}")
    finally:
        client.close()
if __name__ == "__main__":
    main()