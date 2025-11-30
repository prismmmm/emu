import serial
from Color import Color
import math

class RS232CEmu:

    def __init__(self):
        self.port="COM2"
        self.baudrate=9600
        self.timeout=3

        self._serial = None
        self._recv_buffer = bytearray()
        self._send_buffer = bytearray()

    def com_open(self):

        self._serial = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=self.timeout
            )

    def com_write_ascii(self,content):
        print("%s >> %s %s" % (Color.GREEN, content,Color.RESET))
        self._serial.write(content.encode())

    def com_recv(self,bytesize=1024):

        self._recv_buffer = bytearray()
        
        i = 0
        while True:

            data = self._serial.read(1)

            if not data:
                continue
            
            # print(data.hex())

            if data[0] == 0x0D: #\r
                break
        
            self._recv_buffer += data


            if  i >= bytesize -1:
                break
            
            i+=1
  
        if(len(self._recv_buffer) > 0):
            print("%s << [ASCII]%s [HEX]%s  %s" % (Color.RED,self._recv_buffer.decode('ascii',errors='replace'), self._recv_buffer.hex().upper(),Color.RESET))

        # hisory.append((
        #     datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        #     buffer
        # ))

        # print(buffer.decode())

        return 0

    def com_recv_find(self, find:str):
        
        self._recv_buffer = 0
        
        self.com_recv()

        ascii = self._recv_buffer.decode('ascii',errors='replace')

        if not find in ascii:
            raise Exception("%s vs %s" % (find, ascii))

    # バイナリーデータをコンソール出力   
    def print_binary(self,data:bytearray=bytearray()):

        left =4
        # 56 + 2 = 58
        #00000006 FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF FF
        left_offset = ' '*left
        
        print("%s %sSize%s: %d byte, Checksum: %04X" % (left_offset,Color.GREEN,Color.RESET,len(data),self.calc_checksum(data)))
        # print("%s┃ %sCheckSum%s : %04X" % (left_offset,Color.GREEN,Color.RESET,self.calc_checksum(data)))
        
        print("%s┏%s┓" % (left_offset,'━'*58))
   
        # print("%s┃%s┃" % (left_offset,' '*58))

        print("%s┃ " % (left_offset),end='')
        print(Color.YELLOW,end='')
        print("         ",end='')

        for x in range(16):
            print(('%02X' % x), end=' ')

        print(Color.RESET,end='')
        print('┃\r')


        for y in range(math.ceil(len(data)/16)):
            print(('%s┃ %s%08X%s' % (left_offset,Color.CYAN,y,Color.RESET)), end=' ')
            for x in range(0,16):
                index = (y*16)+x
                if(index < len(data)):
                    print('%02X' % (data[index]), end=' ')
                else:
                    print('  ' , end=' ')
            

            print('┃\r')

        print("%s┗%s┛" % (left_offset,'━'*58))

    def calc_checksum(self,data:bytearray=bytearray()):
        checksum = 0
        for i in range(len(data)):
            checksum += data[i] & 0xFFFF

        return checksum

    def get_buffer_ascii(self):
        return self._recv_buffer.decode('ascii',errors='replace')
    
    def load_binary_file(self,filepath):
        with open(filepath, "rb") as f:
            data = f.read()
            return data
        
    # ASCIIで送信
    def com_write_ascii(self,data):
        print(" %s>> %s %s" % (Color.GREEN, data,Color.RESET))
        return self.com_write_core(data.encode())

    # バイナリー送信
    def com_write_bytes(self,data:bytearray):
        # self.print_binary(data)
        print(" %s>> %s %s" % (Color.GREEN, data.hex().upper(),Color.RESET))
        return self.com_write_core(data)

    #　書き込み本体
    def com_write_core(self,data:str|bytearray) -> int:
        self._serial.write(data)
        self._serial.write("\r".encode())
        return 0