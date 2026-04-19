import shutil
import os
import time
import requests
import cv2
import pwinput
import pyaudio
import wave
from bs4 import BeautifulSoup
from scapy.all import *
import sys

def w(x):
    for i in x:
        sys.stdout.write(i)
        sys.stdout.flush()
        time.sleep(0.005)

def t(x):
    y = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(x))
    return y


Version = ("-----update-----\n"
           "name:Zmo English python\n"
           "language:english\n"
           "usage:pycharm\n"
           "version:1.3.0\n"
           "update time:2026-2-23 15:02\n"
           "update thing:add zmo GP module in webs\n"
           "             add zmo root\n"
           "             change some bug\n"
           "----------------\n")

English = ("--Version 0.1--\n"
           "already:已经  add:增加\n"
           "create:创建  copy:复制  console:控制台  change:改变 contents:目录  choose:选择\n"
           "develop:开发  delete:删除\n"
           "information:信息  instruction:指令\n"
           "modify:修改  move:移动  module:模块\n"
           "language:语言\n"
           "program:程序\n"
           "update:更新\n"
           "size:大小\n"
           "version:版本\n"
           "wait:等待\n"
           "visit:访问")

Use = ("?:     see how to help you\n"
       "ls:    see these file name\n"
       "lss:   see these file all information\n"
       "exit:  exit the console\n"
       "back:  back some program or choose\n"
       "cd:    change now contents\n"
       "pwd:   see now contents\n"
       "now:   see now information\n"
       "see:   see the version\n"
       "cat:   see file\n"
       "rm:    remove file\n"
       "mv:    move file\n"
       "cp:    copy file\n"
       "mkdir: create file\n"
       "whereis:foud file\n"
       "\n"
       "extension module:\n"
       "scapy:\n"
       "    scapy:  enter scapy module\n"
       "webs:\n"
       "    webs:  enter webs module\n")
if os.path.exists("C:/py/zmo"):
    os.chdir("C:/py/zmo")

while True:
    try:
        print("---zmo--{", os.getcwd(), "}")
        zmo_w = input("#zmo>")
        if zmo_w == "exit":  # 退出操作台
            time.sleep(0.5)
            print("[*]已退出控制台")
            break
        elif zmo_w == "ls":  # 查看当前目录文件
            time.sleep(0.5)
            print("these files is:")
            print("name:")
            for i in os.listdir():
                print(i)
            print("")
        elif zmo_w == "lss":  # 查看当前目录文件详细信息
            time.sleep(0.5)
            print("these files all is:")
            print("name:    size:    visit time:    create time:    modify time:")
            for i in os.listdir():
                print(os.path.abspath(i), "   ", os.path.getsize(i), "   ", t(os.path.getatime(i)), "   ",
                      t(os.path.getctime(i)), "   ", t(os.path.getmtime(i)))
            print("")
        elif zmo_w == "?":  # 帮助
            time.sleep(0.5)
            print("-----help-----")
            print("zmo>help>what help:")
            print("    [1] Chinese of English\n"
                  "    [2] what can you use\n")
            while True:
                zmo_help = input("zmo>help>you need:")
                if zmo_help == "1":
                    print("-" * 10)
                    print(English)
                    print("-" * 10)
                elif zmo_help == "2":
                    print("-" * 10)
                    print("you can use:")
                    print(Use)
                    print("-" * 10)
                elif zmo_help == "back":
                    print("[*]exit help\n")
                    break
                else:
                    print("[!]not know about:'", zmo_help, "'\n")
        elif zmo_w == "pwd":  # 返回当前目录
            print("now file:" + str(os.getcwd()) + "\n")
        elif zmo_w == "cd":  # 切换当前目录
            cd = input("[*]change contents to:")
            if cd == "back":
                print("[*]exit cd\n")
                continue
            elif cd == "~":
                os.chdir("C:/py/zmo")
            else:
                os.chdir(cd)
        elif zmo_w == "cat":  # 查看文件
            cat = input("[*]see file:")
            if cat == "back":
                print("[*]exit cat\n")
                continue
            else:
                cat_see = open(cat, "r", encoding="utf-8")
                print(cat_see.read())
                cat_see.close()
        elif zmo_w == "rm":  # 删除文件或文件夹
            rm = input("[*]delete file:")
            rm_a = os.path.splitext(rm)
            if rm_a[1] == "":
                os.rmdir(rm)
                print("[+]the '" + str(rm) + "' already delete\n")
            else:
                os.remove(rm)
                print("[+]the '" + str(rm) + "' already delete\n")
        elif zmo_w == "mv":  # 移动文件或文件夹
            mv_src = input("src:")
            mv_dst = input("dst:")
            if mv_src == "back":
                print("[*]exit mv\n")
                continue
            elif mv_dst == "back":
                print("[*]exit mv\n")
                continue
            else:
                shutil.move(mv_src, mv_dst)
                print("[+]the file '" + str(mv_src) + "' already move\n")
        elif zmo_w == "cp":  # 移动文件
            cp_src = input("src:")
            cp_dst = input("dst:")
            if cp_src == "back":
                print("[*]exit cp\n")
                continue
            elif cp_dst == "back":
                print("[*]exit cp\n")
                continue
            else:
                shutil.copy(cp_src, cp_dst)
                print("[+]the file '" + str(cp_src) + "' already copy\n")
        elif zmo_w == "mkdir":  # 创建文件夹
            mkdir_name = input("file name:")
            os.mkdir(mkdir_name)
            print("[+]the file '" + mkdir_name + "' already create\n")
        elif zmo_w == "whereis":  # 查找文件
            whereis_name = input("the find file name:")
            print("[+]the file '" + whereis_name + "' are in:" + str(os.path.abspath(whereis_name)) + "\n")
        elif zmo_w == "now":  # 查看当前(未完善)
            print("[-]the 'now' are wait develop")
        elif zmo_w == "see":  # 查看控制台信息
            print(Version + "\n")

        elif zmo_w == "scapy":  # scapy模块
            print("[*] Open scapy......")
            time.sleep(3)
            print("[+] open succeed!")
            time.sleep(0.5)
            zmo_scapy_data_packet = []
            while True:
                try:
                    print("-" * 10 + "welcome zmo scapy module" + "-" * 10)
                    print("version:1.0.0\n")
                    print("now you can:\n"  # 介绍
                          "    [1] create a data packet\n"
                          "    [2] show now data packet list\n"
                          "    [3] remove the data packet from list\n"
                          "    [4] send data packet\n"
                          "    [5] use 'sniff()' capture data packet\n"
                          "    [99] exit zmo scapy module\n")
                    zmo_scapy_w = input("please option:")
                    if zmo_scapy_w == "1":  # 创建数据包
                        print("what data packet you are want create?\n"
                              "    [1] Ether\n"
                              "    [2] Ether/IP\n"
                              "    [3] Ether/IP/TCP\n"
                              "    [4] Ether/IP/UDP\n")
                        zmo_scapy_w_1 = input("[*]please option:")
                        if zmo_scapy_w_1 == "1":
                            data_packet_m = Ether()
                        elif zmo_scapy_w_1 == "2":
                            data_packet_m = Ether() / IP()
                        elif zmo_scapy_w_1 == "4":
                            data_packet_m = Ether() / IP() / UDP()
                        elif zmo_scapy_w_1 == "3":
                            data_packet_m = Ether() / IP() / TCP()
                        else:
                            print("[!]Don't know the option or there not have the data packet")
                        print("[+]you option the data packet is:", data_packet_m.command())
                        while True:
                            data_packet_use = input("You can:\n"  # 数据包处理
                                                    "    [1] show the data packet information\n"
                                                    "    [2] modify the data packet information\n"
                                                    "    [3] add the data packet and exit create data packet\n"
                                                    "    [4] show now the data packet list\n"
                                                    "    [5] remove the data packet from list\n"
                                                    "    [6] not add the data packet and exit create data packet\n"
                                                    "[*]What do you want to do:")
                            if data_packet_use == "1":  # 查看数据包
                                print(data_packet_m.show())
                            elif data_packet_use == "2":  # 设置数据包数据
                                if zmo_scapy_w_1 == "1":
                                    src_set = str(input("[*] src:"))
                                    dst_set = str(input("[*] dst:"))
                                    if src_set == (""
                                                   ""):
                                        src_set = "None"
                                    if dst_set == (""
                                                   ""):
                                        dst_set = "00:00:00:00:00:00"
                                    data_packet_m = Ether(src=src_set, dst=dst_set)
                                    print("[+] modify succeed!\n")
                                elif zmo_scapy_w_1 == "2":
                                    src_set_Ether = str(input("[*] Ether src:"))
                                    dst_set_Ether = str(input("[*] Ether dst:"))
                                    type_set_Ether = str(input("[*] Ether type"))
                                    version_set_IP = str(input("[*] IP version:"))
                                    ihl_set_IP = str(input("[*] IP ihl:"))
                                    len_set_IP = str(input("[*] IP len:"))
                                    id_set_IP = str(input("[*] IP id:"))
                                    flags_set_IP = str(input("[*] IP flags:"))
                                    frag_set_IP = str(input("[*] IP frag:"))
                                    ttl_set_IP = str(input("[*] IP ttl:"))
                                    proto_set_IP = str(input("[*] IP proto:"))
                                    chksum_set_IP = str(input("[*] IP chksum:"))
                                    src_set_IP = str(input("[*] IP src:"))
                                    dst_set_IP = str(input("[*] IP dst:"))
                                    if type_set_Ether == (""
                                                          ""):
                                        type_set_Ether = "IPv4"
                                    if src_set_Ether == (""
                                                         ""):
                                        src_set_Ether = "00:00:00:00:00:00"
                                    if dst_set_Ether == (""
                                                         ""):
                                        dst_set_Ether = "None"
                                    if version_set_IP == (""
                                                          ""):
                                        version_set_IP = 4
                                    if ihl_set_IP == (""
                                                      ""):
                                        ihl_set_IP = None
                                    if len_set_IP == (""
                                                      ""):
                                        len_set_IP = None
                                    if id_set_IP == (""
                                                     ""):
                                        id_set_IP = 1
                                    if flags_set_IP == (""
                                                        ""):
                                        flags_set_IP = ""
                                    if frag_set_IP == (""
                                                       ""):
                                        frag_set_IP = 0
                                    if ttl_set_IP == (""
                                                      ""):
                                        ttl_set_IP = 64
                                    if proto_set_IP == (""
                                                        ""):
                                        proto_set_IP = "ip"
                                    if chksum_set_IP == (""
                                                         ""):
                                        chksum_set_IP = None
                                    if src_set_IP == (""
                                                      ""):
                                        src_set_IP = "127.0.0.1"
                                    if dst_set_IP == (""
                                                      ""):
                                        dst_set_IP = "127.0.0.1"
                                    data_packet_m = (Ether(src=src_set_Ether, dst=dst_set_Ether) /
                                                     IP(src=src_set_IP, dst=dst_set_IP))
                                    print("[+] modify succeed!\n")
                                elif zmo_scapy_w_1 == "3":
                                    src_set_Ether = str(input("[*] Ether src:"))
                                    dst_set_Ether = str(input("[*] Ether dst:"))
                                    type_set_Ether = str(input("[*] Ether type"))
                                    version_set_IP = str(input("[*] IP version:"))
                                    ihl_set_IP = str(input("[*] IP ihl:"))
                                    len_set_IP = str(input("[*] IP len:"))
                                    id_set_IP = str(input("[*] IP id:"))
                                    flags_set_IP = str(input("[*] IP flags:"))
                                    frag_set_IP = str(input("[*] IP frag:"))
                                    ttl_set_IP = str(input("[*] IP ttl:"))
                                    proto_set_IP = str(input("[*] IP proto:"))
                                    chksum_set_IP = str(input("[*] IP chksum:"))
                                    src_set_IP = str(input("[*] IP src:"))
                                    dst_set_IP = str(input("[*] IP dst:"))
                                    sport_set_TCP = str(input("[*] TCP sport:"))
                                    dport_set_TCP = str(input("[*] TCP dport:"))
                                    seq_set_TCP = input("[*] TCP seq:")
                                    ack_set_TCP = input("[*] TCP ack:")
                                    dataofs_set_TCP = input("[*] TCP dataofs:")
                                    reserved_set_TCP = input("[*] TCP reserved:")
                                    flags_set_TCP = str(input("[*] TCP flags:"))
                                    window_set_TCP = input("[*] TCP window:")
                                    chksum_set_TCP = input("[*] TCP chksum:")
                                    urgptr_set_TCP = input("[*] TCP urgptr:")
                                    options_set_TCP = str(input("[*] TCP options:"))
                                    if type_set_Ether == (""
                                                          ""):
                                        type_set_Ether = "IPv4"
                                    if src_set_Ether == (""
                                                         ""):
                                        src_set_Ether = "00:00:00:00:00:00"
                                    if dst_set_Ether == (""
                                                         ""):
                                        dst_set_Ether = None
                                    if version_set_IP == (""
                                                          ""):
                                        version_set_IP = 4
                                    if ihl_set_IP == (""
                                                      ""):
                                        ihl_set_IP = None
                                    if len_set_IP == (""
                                                      ""):
                                        len_set_IP = None
                                    if id_set_IP == (""
                                                     ""):
                                        id_set_IP = 1
                                    if flags_set_IP == (""
                                                        ""):
                                        flags_set_IP = ""
                                    if frag_set_IP == (""
                                                       ""):
                                        frag_set_IP = 0
                                    if ttl_set_IP == (""
                                                      ""):
                                        ttl_set_IP = 64
                                    if proto_set_IP == (""
                                                        ""):
                                        proto_set_IP = "tcp"
                                    if chksum_set_IP == (""
                                                         ""):
                                        chksum_set_IP = None
                                    if src_set_IP == (""
                                                      ""):
                                        src_set_IP = "127.0.0.1"
                                    if dst_set_IP == (""
                                                      ""):
                                        dst_set_IP = "127.0.0.1"
                                    if sport_set_TCP == (""
                                                         ""):
                                        sport_set_TCP = "ftp_data"
                                    if dport_set_TCP == (""
                                                         ""):
                                        dport_set_TCP = "http"
                                    if seq_set_TCP == (""
                                                       ""):
                                        seq_set_TCP = 0
                                    if ack_set_TCP == (""
                                                       ""):
                                        ack_set_TCP = 0
                                    if dataofs_set_TCP == (""
                                                           ""):
                                        dataofs_set_TCP = None
                                    if reserved_set_TCP == (""
                                                            ""):
                                        reserved_set_TCP = 0
                                    if flags_set_TCP == (""
                                                         ""):
                                        flags_set_TCP = "S"
                                    if window_set_TCP == (""
                                                          ""):
                                        window_set_TCP = 8192
                                    if chksum_set_TCP == (""
                                                          ""):
                                        chksum_set_TCP = None
                                    if urgptr_set_TCP == (""
                                                          ""):
                                        urgptr_set_TCP = 0
                                    if options_set_TCP == (""
                                                           ""):
                                        options_set_TCP = ""
                                    data_packet_m = (Ether(src=src_set_Ether, dst=dst_set_Ether, type=type_set_Ether) /
                                                     IP(src=src_set_IP, dst=dst_set_IP, version=version_set_IP,
                                                        ihl=ihl_set_IP,
                                                        len=len_set_IP, id=id_set_IP, flags=flags_set_IP,
                                                        frag=frag_set_IP,
                                                        ttl=ttl_set_IP, proto=proto_set_IP, chksum=chksum_set_IP) /
                                                     TCP(sport=sport_set_TCP, dport=dport_set_TCP, seq=seq_set_TCP,
                                                         ack=ack_set_TCP,
                                                         dataofs=dataofs_set_TCP, reserved=reserved_set_TCP,
                                                         flags=flags_set_TCP, window=window_set_TCP,
                                                         chksum=chksum_set_TCP, urgptr=urgptr_set_TCP,
                                                         options=options_set_TCP))
                                    print("[+] modify succeed!\n")
                                elif zmo_scapy_w_1 == "4":
                                    src_set_Ether = str(input("[*] Ether src:"))
                                    dst_set_Ether = str(input("[*] Ether dst:"))
                                    type_set_Ether = str(input("[*] Ether type"))
                                    version_set_IP = str(input("[*] IP version:"))
                                    ihl_set_IP = str(input("[*] IP ihl:"))
                                    len_set_IP = str(input("[*] IP len:"))
                                    id_set_IP = str(input("[*] IP id:"))
                                    flags_set_IP = str(input("[*] IP flags:"))
                                    frag_set_IP = str(input("[*] IP frag:"))
                                    ttl_set_IP = str(input("[*] IP ttl:"))
                                    proto_set_IP = str(input("[*] IP proto:"))
                                    chksum_set_IP = str(input("[*] IP chksum:"))
                                    src_set_IP = str(input("[*] IP src:"))
                                    dst_set_IP = str(input("[*] IP dst:"))
                                    sport_set_UDP = str(input("[*] UDP sport:"))
                                    dport_set_UDP = str(input("[*] UDP dport:"))
                                    len_set_UDP = str(input("[*] UDP len:"))
                                    chksum_set_UDP = str(input("[*] UDP chksum:"))
                                    if type_set_Ether == (""
                                                          ""):
                                        type_set_Ether = "IPv4"
                                    if src_set_Ether == (""
                                                         ""):
                                        src_set_Ether = "00:00:00:00:00:00"
                                    if dst_set_Ether == (""
                                                         ""):
                                        dst_set_Ether = None
                                    if version_set_IP == (""
                                                          ""):
                                        version_set_IP = 4
                                    if ihl_set_IP == (""
                                                      ""):
                                        ihl_set_IP = None
                                    if len_set_IP == (""
                                                      ""):
                                        len_set_IP = None
                                    if id_set_IP == (""
                                                     ""):
                                        id_set_IP = 1
                                    if flags_set_IP == (""
                                                        ""):
                                        flags_set_IP = ""
                                    if frag_set_IP == (""
                                                       ""):
                                        frag_set_IP = 0
                                    if ttl_set_IP == (""
                                                      ""):
                                        ttl_set_IP = 64
                                    if proto_set_IP == (""
                                                        ""):
                                        proto_set_IP = "udp"
                                    if chksum_set_IP == (""
                                                         ""):
                                        chksum_set_IP = None
                                    if src_set_IP == (""
                                                      ""):
                                        src_set_IP = "127.0.0.1"
                                    if dst_set_IP == (""
                                                      ""):
                                        dst_set_IP = "127.0.0.1"

                                    if sport_set_UDP == (""
                                                         ""):
                                        sport_set_UDP = "domain"
                                    if chksum_set_UDP == (""
                                                          ""):
                                        chksum_set_UDP = None
                                    if dport_set_UDP == (""
                                                         ""):
                                        dport_set_UDP = "domain"
                                    if len_set_UDP == (""
                                                       ""):
                                        len_set_UDP = None
                                    data_packet_m = (Ether(src=src_set_Ether, dst=dst_set_Ether, type=type_set_Ether) /
                                                     IP(src=src_set_IP, dst=dst_set_IP, version=version_set_IP,
                                                        ihl=ihl_set_IP,
                                                        len=len_set_IP, id=id_set_IP, flags=flags_set_IP,
                                                        frag=frag_set_IP,
                                                        ttl=ttl_set_IP, proto=proto_set_IP, chksum=chksum_set_IP) /
                                                     UDP(sport=sport_set_UDP, dport=dport_set_UDP, len=len_set_UDP,
                                                         chksum=chksum_set_UDP))
                                    print("[+] modify succeed!\n")
                            elif data_packet_use == "3":  # 保存数据包并退出
                                zmo_scapy_data_packet.append(data_packet_m)
                                print("Now you have the data packet:\n")
                                for i in zmo_scapy_data_packet:
                                    print(i)
                                print("")
                                break
                            elif data_packet_use == "4":  # 查看数据包列表
                                print("Now you have the data packet:\n")
                                for i in zmo_scapy_data_packet:
                                    print(i)
                                print("")
                            elif data_packet_use == "6":  # 不保存并退出
                                if data_packet_m in zmo_scapy_data_packet:
                                    zmo_scapy_data_packet.remove(data_packet_m)
                                    print("[+] already remove the data packet from list")
                                else:
                                    print("[-] the data packet not in list")
                                print("[*] exit the create data packet option")
                                break
                            elif data_packet_use == "5":  # 从数据包列表中删除数据包
                                if data_packet_m in zmo_scapy_data_packet:
                                    zmo_scapy_data_packet.remove(data_packet_m)
                                    print("[+] already remove the data packet from list")
                                else:
                                    print("[-] the data packet not in list")
                    elif zmo_scapy_w == "2":  # 查看数据包列表
                        print("now your data packet list:")
                        data_packet_list_len = len(zmo_scapy_data_packet)
                        for i in range(0, data_packet_list_len):
                            print(i + 1, "、  ", zmo_scapy_data_packet[i])
                        print("")
                    elif zmo_scapy_w == "3":  # 从数据包列表中删除数据包
                        data_packet_list_len = len(zmo_scapy_data_packet)
                        if data_packet_list_len == 0:
                            print("[!] not have data packet in list!")
                            continue
                        for i in range(0, data_packet_list_len):
                            print(i + 1, "、  ", zmo_scapy_data_packet[i])
                        data_packet_list_remove = input("please input you want remove data packet ordinal number:")
                        if data_packet_list_remove == "back":
                            print("[-] exit the remove data packet from list")
                            continue
                        else:
                            zmo_scapy_data_packet.pop(int(data_packet_list_remove) - 1)
                            print("[+] the data packet already remove")
                            continue
                    elif zmo_scapy_w == "4":  # 发送数据包
                        print("the data packet list:")
                        data_packet_list_len = len(zmo_scapy_data_packet)
                        for i in range(0, data_packet_list_len):
                            print(i + 1, "、  ", zmo_scapy_data_packet[i])
                        zmo_scapy_send = input("please option you want to send data packet:")
                        if zmo_scapy_send == "back":
                            print("[-] exit the send data packet")
                            continue
                        zmo_scapy_send_option = input("send option:\n"
                                                      "    [1] send (IP)\n"
                                                      "    [2] sendp (MAC)\n"
                                                      "    [3] sr (IP)\n"
                                                      "    [4] sr1 (IP)\n"
                                                      "    [5] srp (MAC)\n"
                                                      "    [99] exit\n"
                                                      "please choose send option:")
                        if zmo_scapy_send_option == "1":
                            send(zmo_scapy_data_packet[int(zmo_scapy_send) - 1])
                            print("[+] Succeed!")
                        elif zmo_scapy_send_option == "2":
                            sendp(zmo_scapy_data_packet[int(zmo_scapy_send) - 1])
                            print("[+] Succeed!")
                        elif zmo_scapy_send_option == "3":
                            y, n = sr(zmo_scapy_data_packet[int(zmo_scapy_send) - 1])
                            print("[+] Succeed!")
                            print("the response data packet:\n", y.summary(), "\nthe not response data packet:\n",
                                  n.summary())
                        elif zmo_scapy_send_option == "4":
                            y = sr1(zmo_scapy_data_packet[int(zmo_scapy_send) - 1])
                            print("[+] Succeed!")
                            print("the response data packet:\n", y.summary())
                        elif zmo_scapy_send_option == "5":
                            y, n = srp(zmo_scapy_data_packet[int(zmo_scapy_send) - 1])
                            print("[+] Succeed!")
                            print("the response data packet:\n", y.summary(), "\nthe not response data packet:\n",
                                  n.summary())
                        elif zmo_scapy_send_option == "99":
                            print("[-] exit the send data packet!")
                            continue
                        else:
                            print("[!] don't know about '", zmo_scapy_send_option, "' instruction!")
                    elif zmo_scapy_w == "5":  # 使用sniff()函数捕获数据包
                        print("please input sniff set:")
                        scapy_sniff_filter = input("[*] set filter(any):")
                        scapy_sniff_iface = input("[*] set iface(frist):")
                        scapy_sniff_count = input("[*] set count<must!>:")
                        if scapy_sniff_filter=="back" or scapy_sniff_iface=="back" or scapy_sniff_count == "back":
                            print("[-] exit the use 'sniff' capture data packet!")
                            continue
                        print("[*] set prn is print")
                        print("[*] capture data packet:")
                        zmo_scapy_sniff = sniff(filter=str(scapy_sniff_filter), prn=print, iface=scapy_sniff_iface,
                                                count=int(scapy_sniff_count))
                        while True:
                            zmo_scapy_sniff_handle = input("[*] whether keep they?(y/n)")
                            if zmo_scapy_sniff_handle == "y":
                                zmo_scapy_sniff_handle_keep_name = input("[*] file name(.cap):")
                                wrpcap(zmo_scapy_sniff_handle_keep_name + ".cap", zmo_scapy_sniff)
                                print("[+] keep success!")
                                break
                            elif zmo_scapy_sniff_handle == "n":
                                print("[*] Don't keep")
                                break
                            else:
                                print("[!] Don't know '", zmo_scapy_sniff_handle, "' mean")
                    elif zmo_scapy_w == "99":  # 退出模块
                        print("[*] start exit scapy......")
                        time.sleep(3)
                        print("[!] already exit zmo scapy module!")
                        break
                    else:  # 未知报错
                        print("[!] don't know about '", zmo_scapy_w, "' instruction!")
                except BaseException as e:
                    print(e)


        elif zmo_w == "webs":
            print("[*] start open webs...")
            time.sleep(3)
            print("[+] open succeed!")
            time.sleep(0.5)
            while True:
                try:
                    print("version:1.1.0")
                    print("Introduce:The zmo webs is web tool,if you need to do some thing about web,it maybe can help you.")
                    print("-"*10)
                    print("what do you want to do?\n"
                          "    \n"
                          "    [1] use zmo pachong\n"
                          "    [2] use zmo GP\n"
                          "    [99] exit webs\n")

                    zmo_webs_w=input("please option:")
                    if zmo_webs_w=="1":
                        print("[*]open zmo GP")
                        time.sleep(0.1)
                        print("-" * 10 + "welcome zmo pachong module" + "-" * 10)
                        print("version:1.0.0")
                        print("Introduce:The zmo pachong is a crawler tool,you can use it to get Web source code or other information.")
                        print("-" * 10)
                        print("now you can:\n"
                              "    \n"
                              "    [1] get Web source code\n"
                              "    [99] exit zmo pachong module\n")
                        zmo_pachong_w = input("please option:")
                        if zmo_pachong_w == "1":
                            print("[*] Get Web source code")
                            zmo_pachong_get_url_w = input("[*] set URL:")
                            zmo_pachong_get_params = {"a": "python"}
                            zmo_pachong_get_headers_w = input("[*] set headers:")
                            if zmo_pachong_get_headers_w == (""
                                                             ""):
                                zmo_pachong_get_headers = {
                                    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36"}
                            else:
                                zmo_pachong_get_headers = {"User-Agent": zmo_pachong_get_headers_w}
                            print("[+] information are set success:")
                            print("URL:", zmo_pachong_get_url_w)
                            print("headers:", zmo_pachong_get_headers)
                            while True:
                                zmo_pachong_get_send_w = input("[*] Are you send?(y/n)")
                                if zmo_pachong_get_send_w == "y":
                                    zmo_pachong_get_send = requests.get(zmo_pachong_get_url_w,
                                                                        params=zmo_pachong_get_params,
                                                                        headers=zmo_pachong_get_headers)
                                    print("[*] please wait some time...")
                                    time.sleep(1)
                                    if int(zmo_pachong_get_send.status_code) == 200:
                                        print("[+] get success!")
                                        zmo_pachong_get_handle_see_w = input("[*] Do you want to see?(y/n):")
                                        while True:
                                            if zmo_pachong_get_handle_see_w == "y":
                                                print("[+] The Web source code is:")
                                                print(zmo_pachong_get_send.text)
                                                break
                                            if zmo_pachong_get_handle_see_w == "n":
                                                print("[-] Don't see")
                                                break
                                            else:
                                                print("[!] not know the'", zmo_pachong_get_send_w, "' what mean")
                                        zmo_pachong_get_handle_keep_w = input("[*] Do you want to keep?(y/n):")
                                        while True:
                                            if zmo_pachong_get_handle_keep_w == "y":
                                                zmo_pachong_get_handle_keep_name_w = input("[*] what name file keep it:")
                                                zmo_pachong_get_handle_keep_file = open(zmo_pachong_get_handle_keep_name_w,
                                                                                        "+w",
                                                                                        encoding="utf-8")
                                                zmo_pachong_get_handle_keep_file.write(zmo_pachong_get_send.text)
                                                zmo_pachong_get_handle_keep_file.close()
                                                print("[+] Keep success!")
                                                break
                                            elif zmo_pachong_get_handle_keep_w == "n":
                                                print("[-] Don't keep")
                                                break
                                            else:
                                                print("[!] not know the'", zmo_pachong_get_send_w, "' what mean")
                                    elif int(zmo_pachong_get_send.status_code) == 418:
                                        print("[-] get fail because prohibit")
                                    else:
                                        print("[-] unknown:", int(zmo_pachong_get_send.status_code))
                                    break
                                elif zmo_pachong_get_send_w == "n":
                                    print("[-] already exit get Web source code")
                                    break
                                else:
                                    print("[!] not know the'", zmo_pachong_get_send_w, "' what mean")
                        elif zmo_pachong_w == "99":
                            print("[*] start exit zmo pachong...")
                            time.sleep(2)
                            print("[+] already exit zmo pachong")
                            break
                        else:
                            print("[!] not know the'", zmo_pachong_w, "' what mean")
                    elif zmo_webs_w=="2":
                        print("[+]open zmo GP")
                        time.sleep(0.1)
                        print("Welcome use zmo GP")
                        print("You can input 'help' to know how to use and information for it")
                        while True:
                            print("-"*20)
                            zmo_webs_GP_choose=str(input("you cat choose:\n"
                                                         "\n"
                                             "[1] use GET or POST send request\n"
                                             "[99] exit\n"
                                             "\n" 
                                             "what are you want to do?"))
                            if zmo_webs_GP_choose=="1":
                                zmo_webs_GP_input_url = str(input("[*]url:"))
                                zmo_webs_GP_choose_send = str(input("[*]Do you want use GET or POST?[g/p/a]"))
                                if zmo_webs_GP_choose_send == "g":
                                    print("[GET]")
                                    print("made one dictionary")
                                    zmo_webs_GP_get_data_x = input("[*]the x:")
                                    zmo_webs_GP_get_data_y = input("[*]the y:")
                                    zmo_webs_GP_get_data = dict([(zmo_webs_GP_get_data_x, zmo_webs_GP_get_data_y)])
                                    print("[+]succeed made dictionary:", zmo_webs_GP_get_data)
                                    zmo_webs_GP_get_send = input("[*]do you will send it?[y/n]")
                                    if zmo_webs_GP_get_send == "y":
                                        try:
                                            zmo_webs_GP_get_response = requests.get(zmo_webs_GP_input_url, params=zmo_webs_GP_get_data)
                                            print("[+]condition:", zmo_webs_GP_get_response.status_code)
                                            print("-" * 20, "the content", "-" * 20)
                                            print(zmo_webs_GP_get_response.text)
                                            print("=" * 20, "end", "=" * 20)
                                        except BaseException as f:
                                            print("[!]Warning!!:",f)
                                    elif zmo_webs_GP_get_send == "n":
                                        print("[-}exit send")
                                    else:
                                        print("[-]no find")
                                elif zmo_webs_GP_choose_send == "p":
                                    print("[POST]")
                                    print("made one dictionary")
                                    zmo_webs_GP_post_data_x = input("[*]the x:")
                                    zmo_webs_GP_post_data_y = input("[*]the y:")
                                    zmo_webs_GP_post_data = dict([(zmo_webs_GP_post_data_x, zmo_webs_GP_post_data_y)])
                                    print("[+]succeed made dictionary:", zmo_webs_GP_post_data)
                                    zmo_webs_GP_post_send = input("[*]do you will send it?[y/n]")
                                    if zmo_webs_GP_post_send == "y":
                                        try:
                                            zmo_webs_GP_post_response = requests.post(zmo_webs_GP_input_url, data=zmo_webs_GP_post_data)
                                            print("[+]condition:", zmo_webs_GP_post_response.status_code)
                                            print("-" * 20, "the content", "-" * 20)
                                            print(zmo_webs_GP_post_response.text)
                                            print("=" * 20, "end", "=" * 20)
                                        except BaseException as f:  
                                            print("[!]Warning!!:",f)
                                    elif zmo_webs_GP_post_send == "n":
                                        print("[-]exit send")
                                    else:
                                        print("[-]no find")
                                elif zmo_webs_GP_choose_send == "a":
                                    print("[GET and POST]")
                                    print("made one get dictionary")
                                    zmo_webs_GP_getpost_get_data_x = input("[*]the x:")
                                    zmo_webs_GP_getpost_get_data_y = input("[*]the y:")
                                    zmo_webs_GP_getpost_get_data = dict([(zmo_webs_GP_getpost_get_data_x, zmo_webs_GP_getpost_get_data_y)])
                                    print("[+]succeed made get dictionary:", zmo_webs_GP_getpost_get_data)
                                    print("made one post dictionary")
                                    zmo_webs_GP_getpost_post_data_x = input("[*]the x:")
                                    zmo_webs_GP_getpost_post_data_y = input("[*]the y:")
                                    zmo_webs_GP_getpost_post_data = dict([(zmo_webs_GP_getpost_post_data_x, zmo_webs_GP_getpost_post_data_y)])
                                    print("[+]succeed made post dictionary:", zmo_webs_GP_getpost_post_data)
                                    zmo_webs_GP_getpost_send = input("[*]do you will send it?[y/n]")
                                    if zmo_webs_GP_getpost_send == "y":
                                        try:
                                            zmo_webs_GP_getpost_response = requests.post(zmo_webs_GP_input_url, data=zmo_webs_GP_getpost_post_data, params=zmo_webs_GP_getpost_get_data)
                                            print("[+]condition:", zmo_webs_GP_getpost_response.status_code)
                                            print("-" * 20, "the content", "-" * 20)
                                            print(zmo_webs_GP_getpost_response.text)
                                            print("=" * 20, "end", "=" * 20)
                                        except BaseException as f:
                                            print("[!]Warning!!:",f)
                                    elif zmo_webs_GP_getpost_send == "n":
                                        print("[-]exit send")
                                    else:
                                        print("[-]no find")
                                else:
                                    print("[-]not find!")
                            elif zmo_webs_GP_choose=="99":
                                print("[-]exit")
                                break
                            elif zmo_webs_GP-choose=="help":
                                print("help:"
                                      "The zmo GP is a web tool to send HTTP request,it have three choose send request:GET,POST and GET with POST."
                                      "You can choose send kind and input set for it.He can acquire web come back as zmo pachong")
                            else:
                                print("[-]not find")
                    elif zmo_webs_w=="99":
                        print("[-]exit zmo webs")
                        break
                except BaseException as e:
                    print("[!] abnormal:", e)


        elif zmo_w=="sudo":
            i=0
            for i in range(0,3):
                zmo_root_password=pwinput.pwinput("password:",mask="*")
                if zmo_root_password=="zmnb":
                    w("[WARNING!]You already into root right now.\n")
                    w("please input serial number\n")
                    while True:
                        try:
                            zmo_root = input(":")
                            if zmo_root == "50":
                                zmo_root_50_cap = cv2.VideoCapture(0)
                                if not zmo_root_50_cap.isOpened():
                                    w("Can't find!")
                                    exit()
                                zmo_root_50_save_name = str(input("set n:"))
                                ret, frame = zmo_root_50_cap.read()
                                if ret:
                                    cv2.imwrite(zmo_root_50_save_name + ".jpg", frame)
                                    w("done")
                                else:
                                    w("none")
                                zmo_root_50_cap.release()
                                cv2.destroyAllWindows()
                            elif zmo_root == "51":
                                def record_video(output_path="phnon.mp4", duration=10):
                                    zmo_root_51_cap = cv2.VideoCapture(0)
                                    if not zmo_root_51_cap.isOpened():
                                        w("Can't find!")
                                        return
                                    fps = int(zmo_root_51_cap.get(cv2.CAP_PROP_FPS))
                                    width = int(zmo_root_51_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                                    height = int(zmo_root_51_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                                    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                                    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
                                    w(f"please wait some time...")
                                    start_time = time.time()
                                    while True:
                                        ret, frame = zmo_root_51_cap.read()
                                        if not ret:
                                            w("none")
                                            break
                                        out.write(frame)
                                        ##cv2.imshow('Recording (input q exit)', frame)
                                        if time.time() - start_time >= duration or cv2.waitKey(1) & 0xFF == ord('q'):
                                            break
                                    zmo_root_51_cap.release()
                                    out.release()
                                    cv2.destroyAllWindows()
                                    w(f"done")


                                if __name__ == "__main__":
                                    zmo_root_51_save_name = str(input("set n:"))
                                    if zmo_root_51_save_name == (""
                                                                 ""):
                                        zmo_root_51_save_name = "phnon"
                                    zmo_root_51_save_time = float(input("set t:"))
                                    if zmo_root_51_save_time == (""
                                                                 ""):
                                        zmo_root_51_save_time = 10
                                    record_video(output_path=zmo_root_51_save_name + ".mp4",
                                                 duration=zmo_root_51_save_time)
                            elif zmo_root == "52":
                                def record_audio(output_path, duration, sample_rate, channels):
                                    chunk = 1024
                                    zmo_root_52_format = pyaudio.paInt16
                                    zmo_root_52_p = pyaudio.PyAudio()
                                    zmo_root_52_stream = zmo_root_52_p.open(format=zmo_root_52_format,
                                                                            channels=channels,
                                                                            rate=sample_rate,
                                                                            input=True,
                                                                            frames_per_buffer=chunk)
                                    w("please wait some time...")
                                    frames = []
                                    for _ in range(0, int(sample_rate / chunk * duration)):
                                        zmo_root_52_data = zmo_root_52_stream.read(chunk)
                                        frames.append(zmo_root_52_data)
                                    zmo_root_52_stream.stop_stream()
                                    zmo_root_52_stream.close()
                                    zmo_root_52_p.terminate()
                                    zmo_root_52_wf = wave.open(output_path, 'wb')
                                    zmo_root_52_wf.setnchannels(channels)
                                    zmo_root_52_wf.setsampwidth(zmo_root_52_p.get_sample_size(zmo_root_52_format))
                                    zmo_root_52_wf.setframerate(sample_rate)
                                    zmo_root_52_wf.writeframes(b''.join(frames))
                                    zmo_root_52_wf.close()
                                    w("done")


                                if __name__ == "__main__":
                                    zmo_root_52_save_name = str(input("n:"))
                                    if zmo_root_52_save_name == (""
                                                                 ""):
                                        zmo_root_52_save_name = "recording"
                                    zmo_root_52_save_time = input("t:")
                                    if zmo_root_52_save_time == (""
                                                                 ""):
                                        zmo_root_52_save_time = 10
                                    zmo_root_52_save_sample_rate = input("r:")
                                    if zmo_root_52_save_sample_rate == (""
                                                                        ""):
                                        zmo_root_52_save_sample_rate = 44100
                                    zmo_root_52_run_channels = input("c:")
                                    if zmo_root_52_run_channels == (""
                                                                    ""):
                                        zmo_root_52_run_channels = 1
                                    record_audio(output_path=zmo_root_52_save_name + ".wav",
                                                 duration=float(zmo_root_52_save_time),
                                                 sample_rate=int(zmo_root_52_save_sample_rate),
                                                 channels=int(zmo_root_52_run_channels))
                            elif zmo_root == "back":
                                break
                        except BaseException as e:
                            print("[!]" + str(e))
                    break
                elif zmo_root_password=="back":
                    w("[-]exit root")
                    break
                else:
                    w("[-]Error")
                    i=i+1
                    if i==3:
                        w("[!]sorry you use too many times")






                        
                        

                    













        else:  # 指令错误
            print("[!]not know about:'", zmo_w, "'\n")



    except BaseException as e:
        print("[!]" + str(e) + "\n")

