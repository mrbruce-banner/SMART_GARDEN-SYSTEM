import subprocess
import webbrowser
import time
import requests
import os
from colorama import Fore, Style, init

init(autoreset=True)

SERVER = "http://127.0.0.1:5000"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# =============================
# BANNER
# =============================
def banner():

    clear()

    print(Fore.CYAN + Style.BRIGHT + r"""
 ███████╗███╗   ███╗ █████╗ ██████╗ ████████╗     ██████╗  █████╗ ██████╗ ██████╗ ███████╗███╗   ██╗
 ██╔════╝████╗ ████║██╔══██╗██╔══██╗╚══██╔══╝    ██╔════╝ ██╔══██╗██╔══██╗██╔══██╗██╔════╝████╗  ██║
 ███████╗██╔████╔██║███████║██████╔╝   ██║       ██║  ███╗███████║██████╔╝██║  ██║█████╗  ██╔██╗ ██║
 ╚════██║██║╚██╔╝██║██╔══██║██╔══██╗   ██║       ██║   ██║██╔══██║██╔══██╗██║  ██║██╔══╝  ██║╚██╗██║
 ███████║██║ ╚═╝ ██║██║  ██║██║  ██║   ██║       ╚██████╔╝██║  ██║██║  ██║██████╔╝███████╗██║ ╚████║
 ╚══════╝╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝        ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═══╝
""")

    print(Fore.GREEN + Style.BRIGHT + "             🌱 SMART GARDEN CONTROL TERMINAL 🌱\n")

    print(Fore.CYAN + "════════════════════════════════════════════════════")
    print(Fore.GREEN + " start      → Launch Web Dashboard")
    print(Fore.YELLOW + " monitor    → Live Garden Monitor")
    print(Fore.BLUE + " motor_on   → Turn Motor ON")
    print(Fore.RED + " motor_off  → Turn Motor OFF")
    print(Fore.MAGENTA + " exit       → Close Tool")
    print(Fore.CYAN + "════════════════════════════════════════════════════\n")


# =============================
# START WEB UI
# =============================
def start_ui():

    print(Fore.GREEN + "[+] Starting Smart Garden System...")

    subprocess.Popen(["python", "server.py"])

    time.sleep(2)

    webbrowser.open("http://127.0.0.1:5000")


# =============================
# MOTOR CONTROL
# =============================
def motor_on():

    try:
        requests.get(SERVER + "/motor/on")
        print(Fore.GREEN + "[✓] Motor Activated")

    except:
        print(Fore.RED + "[X] Server not running")


def motor_off():

    try:
        requests.get(SERVER + "/motor/off")
        print(Fore.YELLOW + "[✓] Motor Stopped")

    except:
        print(Fore.RED + "[X] Server not running")


# =============================
# PIPE WATER ANIMATION
# =============================
def pipe_animation(motor):

    if motor:

        frames = [
            ">>>>>> WATER FLOW >>>>>>",
            " >>>>>> WATER FLOW >>>>",
            "  >>>>>> WATER FLOW >>>",
            "   >>>>>> WATER FLOW >>"
        ]

        return Fore.CYAN + frames[int(time.time()) % len(frames)]

    else:

        return Fore.WHITE + "---- PIPE IDLE ----"


# =============================
# LIVE MONITOR
# =============================
def monitor():

    print(Fore.CYAN + "\n[+] LIVE SENSOR MONITOR")
    print(Fore.YELLOW + "Press CTRL+C to stop monitoring\n")

    try:

        while True:

            r = requests.get(SERVER + "/status").json()

            motor = r["motor"]
            valves = r["valves"]
            soil = r.get("soil", {})

            clear()

            print(Fore.GREEN + Style.BRIGHT + "🌱 SMART GARDEN LIVE MONITOR\n")

            print("Motor Status :", Fore.GREEN + "RUNNING" if motor else Fore.RED + "OFF")

            print("\nPipe System :")
            print(pipe_animation(motor))

            print("\nValve Status")

            for v in valves:

                if valves[v]:
                    print(Fore.GREEN + f"{v.upper()} : OPEN")
                else:
                    print(Fore.RED + f"{v.upper()} : CLOSED")

            print("\nSoil Moisture Sensors")

            for s in soil:
                print(Fore.YELLOW + f"{s.upper()} : {soil[s]} %")

            if motor and not any(valves.values()):
                print(Fore.RED + "\n⚠ SENSOR ALERT: Motor running but ALL VALVES CLOSED!")

            elif motor and any(valves.values()):
                print(Fore.GREEN + "\n✓ Water flowing normally")

            else:
                print(Fore.YELLOW + "\nSystem Idle")

            print(Fore.CYAN + "\nPress CTRL + C to return to menu")

            time.sleep(2)

    except KeyboardInterrupt:

        print(Fore.YELLOW + "\n[Monitor stopped]")


# =============================
# LOADING ANIMATION
# =============================
print(Fore.GREEN + "Initializing Smart Garden AI", end="")

for i in range(5):
    time.sleep(0.4)
    print(".", end="", flush=True)

print("\n")

banner()


# =============================
# MAIN CLI LOOP
# =============================
while True:

    cmd = input(Fore.MAGENTA + "GARDEN CMD > ")

    if cmd == "start":
        start_ui()

    elif cmd == "monitor":
        monitor()
        banner()

    elif cmd == "motor_on":
        motor_on()

    elif cmd == "motor_off":
        motor_off()

    elif cmd == "exit":
        print(Fore.RED + "Exiting Smart Garden...")
        break

    else:
        print(Fore.YELLOW + "Commands: start / monitor / motor_on / motor_off / exit")