"""CircuitPython on a Pico, bench only. Verify GRB, GP0 and branch protection first.
Connect momentary switches from GP14 and GP15 to GND. Both pressed = dark.
"""
import board
import digitalio
import neopixel
import time

def key(pin):
    button=digitalio.DigitalInOut(pin)
    button.switch_to_input(pull=digitalio.Pull.UP)
    return button

def pattern(direction):
    # Zigzag viewed through the clear cover, first row starts on viewer left.
    for row in range(7):
        count=7-abs(row-3)
        for j in range(count):
            x=(count-1-j if row%2 else j)-(count-1)/2
            d2=(x-2*direction)**2+.75*(row-3)**2
            yield (96,48,16) if d2<=1.001 else (12,0,0)

def main():
    left,right=key(board.GP14),key(board.GP15)
    eye=neopixel.NeoPixel(board.GP0,37,brightness=1,auto_write=False,pixel_order=neopixel.GRB)
    try:
        while True:
            l,r=not left.value,not right.value
            frame=[(0,0,0)]*37 if l and r else list(pattern(int(r)-int(l)))
            for i,c in enumerate(frame):
                eye[i]=c
            eye.show()
            time.sleep(.05)
    finally:
        eye.fill((0,0,0))
        eye.show()
        eye.deinit()

if __name__=='__main__':
    main()
