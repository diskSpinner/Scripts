import netifaces
import time
import sys

print("------------------------ PUBNET ------------------------\n")
time.sleep(1.5)

for ifaceName in netifaces.interfaces():
    addresses = netifaces.ifaddresses(ifaceName)
    for addr in addresses.get(netifaces.AF_INET, []):
        print("Interface:", ifaceName, "IP Address:", addr["addr"])
        
#if "-s" in sys.argv:
    #for ifaceName in netifaces.interfaces():
        #addresses = netifaces.ifaddresses(ifaceName)
        #or addr in addresses.get(netifaces.AF_INET, []):
            #print("Interface:", ifaceName, "IP Adress:", addr["addr"])
        