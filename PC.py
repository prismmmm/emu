from RS232CEmu import RS232CEmu
from time import sleep

emu = RS232CEmu()
emu.port = "COM1"

# keydata = emu.load_binary_file("./files/XXXX.dat")
# emu.print_binary(keydata)

# exit()

emu.com_open()

sleep(0.5)

emu.com_write_ascii("XXXX0001")
emu.com_recv_find("OK")

sleep(0.5)

keydata = emu.load_binary_file("./files/XXXX.dat")
emu.com_write_bytes(keydata)
emu.com_recv_find("OK")

emu.com_write_ascii("XXXX9999")
emu.com_recv_find("OK")

sleep(0.5)

emu.com_write_ascii("ZZZZ2511")
emu.com_recv_find("OK")

sleep(0.5)

emu.com_write_ascii("ZZZZ????")
emu.com_recv_find("2511")

emu.com_write_core(b'\x00\xFF')