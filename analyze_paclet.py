from scapy.all import sniff, IP

def analyze_packet(packet):

    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst
        proto = packet[IP].proto

        print("Source IP:", src)
        print("Destination IP:", dst)
        print("Protocol:", proto)
        print("---------------------")

sniff(prn=analyze_packet, count=10)