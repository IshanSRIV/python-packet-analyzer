from scapy.all import sniff, Raw

def show_payload(packet):

    if packet.haslayer(Raw):
        print("Payload:", packet[Raw].load)
        print("-------------------")

sniff(prn=show_payload, count=10)