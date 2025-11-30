from RS232CEmu import RS232CEmu
from Color import Color
import time
import re

emu = RS232CEmu()
emu.port = "COM2"

emu.com_open()

month_str = ""

while True:
    emu.com_recv()

    recv = emu.get_buffer_ascii()

    if(emu._recv_buffer == b"XXXX0001"):
        emu.com_write_ascii("[XXXX]OK")

        print("%s >> Wait receive key data...%s" % (Color.GREEN,Color.RESET))
        emu.com_recv()

        emu.print_binary(emu._recv_buffer)

        checksum = emu.calc_checksum(emu._recv_buffer)

        emu.com_write_ascii("[XXXX]OK")

    elif emu._recv_buffer == b"XXXX9999":
        emu.com_write_ascii("[XXXX]OK")

    elif emu._recv_buffer == b"ZZZZ????":

        emu.com_write_ascii(month_str)

    elif re.match(b"\x5A\x5A\x5A\x5A[\x00-\xFF]{4}",emu._recv_buffer): 
        month_str = emu._recv_buffer.decode('ascii',errors='replace')[-4:]

        emu.com_write_ascii("OK")



    else:
        print("Unknown Command")

    time.sleep(0.1)
