import requests

BASE_URL = "http://localhost:15000"

def run():
    print("SISTEMA DE COTAÇÕES - CLIENTE HTTP")
    print("Comandos:")
    print(" LIST [BASE]")
    print(" RATE ORIG DEST")
    print(" CONVERT ORIG DEST VALOR")
    print(" QUIT")

    while True:
        cmd = input(">>> ").strip().upper()
        if not cmd:
            continue

        parts = cmd.split()

        if parts[0] == "QUIT":
            break

        elif parts[0] == "LIST":
            base = parts[1] if len(parts) > 1 else "USD"
            r = requests.get(f"{BASE_URL}/rates", params={"base": base})
            print(r.json())

        elif parts[0] == "RATE":
            r = requests.get(f"{BASE_URL}/rate", params={
                "origin": parts[1],
                "destination": parts[2]
            })
            print(r.json())

        elif parts[0] == "CONVERT":
            r = requests.get(f"{BASE_URL}/convert", params={
                "origin": parts[1],
                "destination": parts[2],
                "amount": parts[3]
            })
            print(r.json())

        else:
            print("Comando inválido")

if __name__ == "__main__":
    run()
