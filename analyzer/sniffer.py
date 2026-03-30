from scapy.all import sniff


def packet_callback(packet):

    print(packet.summary())


print("Sniffing network packets...\n")

sniff(count=20, prn=packet_callback)