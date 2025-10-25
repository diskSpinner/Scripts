import netifaces
import time
import sys

if "-s" in sys.argv:
    print("------------------------ PUBNETSYS ------------------------\n")
    time.sleep(0.5)
    for ifaceName in netifaces.interfaces():
        addresses = netifaces.ifaddresses(ifaceName)
        # make a variable ownip and in the if addr == addr.match(): put that variable in
        for addr in addresses.get(netifaces.AF_INET, []):
            if addr == addr.match():
                print("no")
            print("Interface:", ifaceName, "IP Address:", addr["addr"])
        
            
#elif "-smac" in sys.argv: # in work
    #print("------------------------ PUBNETSYS ------------------------\n")
    #time.sleep(0.5)
    #for enol in netifaces.interfaces():
        #addresses = netifaces.ifaddresses(enol)
        #for addr in addresses[netifaces.AF_LINK][0]['addr']:
            #print("MAC-Address:", enol["addr"])
  
          
elif not "" in sys.argv:
    print("------------------------ PUBNETSYS ------------------------\n\n")
    print("Usage of PUBNET:\n\n")
    print("-s:\t\tSearch for public networks that are available **IMPORTANT: This shows your own IP too (currently)**\n")
    print("-smac:\t\tSearch for MAC address.\n")