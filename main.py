
from machine import Pin, ADC
from time import sleep

ldr = ADC(Pin(26))
led = Pin(15, Pin.OUT)

while True:
    light = ldr.read_u16()

    if light < 30000:
        led.value(1)
    else:
        led.value(0)

    sleep(0.5)

