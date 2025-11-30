import requests , os , psutil , sys , jwt , pickle , json , binascii , time , urllib3 , base64 , datetime , re , socket , threading , ssl , pytz , aiohttp
from flask import Flask, request, jsonify
from protobuf_decoder.protobuf_decoder import Parser
from xC4 import * ; from xHeaders import *
from datetime import datetime
from google.protobuf.timestamp_pb2 import Timestamp
from concurrent.futures import ThreadPoolExecutor
from threading import Thread
from Pb2 import DEcwHisPErMsG_pb2 , MajoRLoGinrEs_pb2 , PorTs_pb2 , MajoRLoGinrEq_pb2 , sQ_pb2 , Team_msg_pb2
from cfonts import render, say


#EMOTES BY PARAHEX X CODEX



urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)  

# VariabLes dyli 
#------------------------------------------#
online_writer = None
whisper_writer = None
spam_room = False
spammer_uid = None
spam_chat_id = None
spam_uid = None
Spy = False
Chat_Leave = False
# Account switching variables
current_account_index = 0
account_list = []
#------------------------------------------#

app = Flask(__name__)

Hr = {
    'User-Agent': "Dalvik/2.1.0 (Linux; U; Android 11; ASUS_Z01QD Build/PI)",
    'Connection': "Keep-Alive",
    'Accept-Encoding': "gzip",
    'Content-Type': "application/x-www-form-urlencoded",
    'Expect': "100-continue",
    'X-Unity-Version': "2018.4.11f1",
    'X-GA': "v1 1",
    'ReleaseVersion': "OB51"}

# ---- Random Colores ----
def get_random_color():
    colors = [
        "[FF0000]", "[00FF00]", "[0000FF]", "[FFFF00]", "[FF00FF]", "[00FFFF]", "[FFFFFF]", "[FFA500]",
        "[A52A2A]", "[800080]", "[000000]", "[808080]", "[C0C0C0]", "[FFC0CB]", "[FFD700]", "[ADD8E6]",
        "[90EE90]", "[D2691E]", "[DC143C]", "[00CED1]", "[9400D3]", "[F08080]", "[20B2AA]", "[FF1493]",
        "[7CFC00]", "[B22222]", "[FF4500]", "[DAA520]", "[00BFFF]", "[00FF7F]", "[4682B4]", "[6495ED]",
        "[5F9EA0]", "[DDA0DD]", "[E6E6FA]", "[B0C4DE]", "[556B2F]", "[8FBC8F]", "[2E8B57]", "[3CB371]",
        "[6B8E23]", "[808000]", "[B8860B]", "[CD5C5C]", "[8B0000]", "[FF6347]", "[FF8C00]", "[BDB76B]",
        "[9932CC]", "[8A2BE2]", "[4B0082]", "[6A5ACD]", "[7B68EE]", "[4169E1]", "[1E90FF]", "[191970]",
        "[00008B]", "[000080]", "[008080]", "[008B8B]", "[B0E0E6]", "[AFEEEE]", "[E0FFFF]", "[F5F5DC]",
        "[FAEBD7]"
    ]
    return random.choice(colors)

async def encrypted_proto(encoded_hex):
    key = b'Yg&tc%DEuh6%Zc^8'
    iv = b'6oyZDr22E3ychjM%'
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_message = pad(encoded_hex, AES.block_size)
    encrypted_payload = cipher.encrypt(padded_message)
    return encrypted_payload
    
async def GeNeRaTeAccEss(uid , password):
    url = "https://100067.connect.garena.com/oauth/guest/token/grant"
    headers = {
        "Host": "100067.connect.garena.com",
        "User-Agent": (await Ua()),
        "Content-Type": "application/x-www-form-urlencoded",
        "Accept-Encoding": "gzip, deflate, br",
        "Connection": "close"}
    data = {
        "uid": uid,
        "password": password,
        "response_type": "token",
        "client_type": "2",
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_id": "100067"}
    async with aiohttp.ClientSession() as session:
        async with session.post(url, headers=Hr, data=data) as response:
            if response.status != 200: return "Failed to get access token"
            data = await response.json()
            open_id = data.get("open_id")
            access_token = data.get("access_token")
            return (open_id, access_token) if open_id and access_token else (None, None)

async def EncRypTMajoRLoGin(open_id, access_token):
    major_login = MajoRLoGinrEq_pb2.MajorLogin()
    major_login.event_time = str(datetime.now())[:-7]
    major_login.game_name = "free fire"
    major_login.platform_id = 1
    major_login.client_version = "1.118.1"
    major_login.system_software = "Android OS 9 / API-28 (PQ3B.190801.10101846/G9650ZHU2ARC6)"
    major_login.system_hardware = "Handheld"
    major_login.telecom_operator = "Verizon"
    major_login.network_type = "WIFI"
    major_login.screen_width = 1920
    major_login.screen_height = 1080
    major_login.screen_dpi = "280"
    major_login.processor_details = "ARM64 FP ASIMD AES VMH | 2865 | 4"
    major_login.memory = 3003
    major_login.gpu_renderer = "Adreno (TM) 640"
    major_login.gpu_version = "OpenGL ES 3.1 v1.46"
    major_login.unique_device_id = "Google|34a7dcdf-a7d5-4cb6-8d7e-3b0e448a0c57"
    major_login.client_ip = "223.191.51.89"
    major_login.language = "en"
    major_login.open_id = open_id
    major_login.open_id_type = "4"
    major_login.device_type = "Handheld"
    memory_available = major_login.memory_available
    memory_available.version = 55
    memory_available.hidden_value = 81
    major_login.access_token = access_token
    major_login.platform_sdk_id = 1
    major_login.network_operator_a = "Verizon"
    major_login.network_type_a = "WIFI"
    major_login.client_using_version = "7428b253defc164018c604a1ebbfebdf"
    major_login.external_storage_total = 36235
    major_login.external_storage_available = 31335
    major_login.internal_storage_total = 2519
    major_login.internal_storage_available = 703
    major_login.game_disk_storage_available = 25010
    major_login.game_disk_storage_total = 26628
    major_login.external_sdcard_avail_storage = 32992
    major_login.external_sdcard_total_storage = 36235
    major_login.login_by = 3
    major_login.library_path = "/data/app/com.dts.freefireth-YPKM8jHEwAJlhpmhDhv5MQ==/lib/arm64"
    major_login.reg_avatar = 1
    major_login.library_token = "5b892aaabd688e571f688053118a162b|/data/app/com.dts.freefireth-YPKM8jHEwAJlhpmhDhv5MQ==/base.apk"
    major_login.channel_type = 3
    major_login.cpu_type = 2
    major_login.cpu_architecture = "64"
    major_login.client_version_code = "2019118695"
    major_login.graphics_api = "OpenGLES2"
    major_login.supported_astc_bitset = 16383
    major_login.login_open_id_type = 4
    major_login.analytics_detail = b"FwQVTgUPX1UaUllDDwcWCRBpWAUOUgsvA1snWlBaO1kFYg=="
    major_login.loading_time = 13564
    major_login.release_channel = "android"
    major_login.extra_info = "KqsHTymw5/5GB23YGniUYN2/q47GATrq7eFeRatf0NkwLKEMQ0PK5BKEk72dPflAxUlEBir6Vtey83XqF593qsl8hwY="
    major_login.android_engine_init_flag = 110009
    major_login.if_push = 1
    major_login.is_vpn = 1
    major_login.origin_platform_type = "4"
    major_login.primary_platform_type = "4"
    string = major_login.SerializeToString()
    return  await encrypted_proto(string)

async def MajorLogin(payload):
    url = "https://loginbp.ggblueshark.com/MajorLogin"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    async with aiohttp.ClientSession() as session:
        async with session.post(url, data=payload, headers=Hr, ssl=ssl_context) as response:
            if response.status == 200: return await response.read()
            return None

async def GetLoginData(base_url, payload, token):
    url = f"{base_url}/GetLoginData"
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    Hr['Authorization']= f"Bearer {token}"
    async with aiohttp.ClientSession() as session:
        async with session.post(url, data=payload, headers=Hr, ssl=ssl_context) as response:
            if response.status == 200: return await response.read()
            return None

async def DecRypTMajoRLoGin(MajoRLoGinResPonsE):
    proto = MajoRLoGinrEs_pb2.MajorLoginRes()
    proto.ParseFromString(MajoRLoGinResPonsE)
    return proto

async def DecRypTLoGinDaTa(LoGinDaTa):
    proto = PorTs_pb2.GetLoginData()
    proto.ParseFromString(LoGinDaTa)
    return proto

async def DecodeWhisperMessage(hex_packet):
    packet = bytes.fromhex(hex_packet)
    proto = DEcwHisPErMsG_pb2.DecodeWhisper()
    proto.ParseFromString(packet)
    return proto
    
async def decode_team_packet(hex_packet):
    packet = bytes.fromhex(hex_packet)
    proto = sQ_pb2.recieved_chat()
    proto.ParseFromString(packet)
    return proto
    
async def xAuThSTarTuP(TarGeT, token, timestamp, key, iv):
    uid_hex = hex(TarGeT)[2:]
    uid_length = len(uid_hex)
    encrypted_timestamp = await DecodE_HeX(timestamp)
    encrypted_account_token = token.encode().hex()
    encrypted_packet = await EnC_PacKeT(encrypted_account_token, key, iv)
    encrypted_packet_length = hex(len(encrypted_packet) // 2)[2:]
    if uid_length == 9: headers = '0000000'
    elif uid_length == 8: headers = '00000000'
    elif uid_length == 10: headers = '000000'
    elif uid_length == 7: headers = '000000000'
    else: print('Unexpected length') ; headers = '0000000'
    return f"0115{headers}{uid_hex}{encrypted_timestamp}00000{encrypted_packet_length}{encrypted_packet}"
     
async def cHTypE(H):
    if not H: return 'Squid'
    elif H == 1: return 'CLan'
    elif H == 2: return 'PrivaTe'
    
async def SEndMsG(H , message , Uid , chat_id , key , iv):
    TypE = await cHTypE(H)
    if TypE == 'Squid': msg_packet = await xSEndMsgsQ(message , chat_id , key , iv)
    elif TypE == 'CLan': msg_packet = await xSEndMsg(message , 1 , chat_id , chat_id , key , iv)
    elif TypE == 'PrivaTe': msg_packet = await xSEndMsg(message , 2 , Uid , Uid , key , iv)
    return msg_packet

async def SEndPacKeT(OnLinE , ChaT , TypE , PacKeT):
    if TypE == 'ChaT' and ChaT: whisper_writer.write(PacKeT) ; await whisper_writer.drain()
    elif TypE == 'OnLine': online_writer.write(PacKeT) ; await online_writer.drain()
    else: return 'UnsoPorTed TypE ! >> ErrrroR (:():)' 
           
async def TcPOnLine(ip, port, key, iv, AutHToKen, reconnect_delay=0.5):
    global online_writer , spam_room , whisper_writer , spammer_uid , spam_chat_id , spam_uid , XX , uid , Spy,data2, Chat_Leave
    while True:
        try:
            reader , writer = await asyncio.open_connection(ip, int(port))
            online_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen)
            online_writer.write(bytes_payload)
            await online_writer.drain()
            while True:
                data2 = await reader.read(9999)
                if not data2: break
                
                if data2.hex().startswith('0500') and len(data2.hex()) > 1000:
                    try:
                        print(data2.hex()[10:])
                        packet = await DeCode_PackEt(data2.hex()[10:])
                        print(packet)
                        packet = json.loads(packet)
                        OwNer_UiD , CHaT_CoDe , SQuAD_CoDe = await GeTSQDaTa(packet)

                        JoinCHaT = await AutH_Chat(3 , OwNer_UiD , CHaT_CoDe, key,iv)
                        await SEndPacKeT(whisper_writer , online_writer , 'ChaT' , JoinCHaT)


                        message = f'[B][C]{get_random_color()}\n- WeLComE To Emote Bot ! '
                        P = await SEndMsG(0 , message , OwNer_UiD , OwNer_UiD , key , iv)
                        await SEndPacKeT(whisper_writer , online_writer , 'ChaT' , P)

                    except:
                        if data2.hex().startswith('0500') and len(data2.hex()) > 1000:
                            try:
                                print(data2.hex()[10:])
                                packet = await DeCode_PackEt(data2.hex()[10:])
                                print(packet)
                                packet = json.loads(packet)
                                OwNer_UiD , CHaT_CoDe , SQuAD_CoDe = await GeTSQDaTa(packet)

                                JoinCHaT = await AutH_Chat(3 , OwNer_UiD , CHaT_CoDe, key,iv)
                                await SEndPacKeT(whisper_writer , online_writer , 'ChaT' , JoinCHaT)


                                message = f'[B][C]{get_random_color()}\n- WeLComE To Emote Bot ! \n\n{get_random_color()}- Commands : @a {xMsGFixinG("123456789")} {xMsGFixinG("909000001")}\n\n[00FF00]Dev : @{xMsGFixinG("DEVXTLIVE")}'
                                P = await SEndMsG(0 , message , OwNer_UiD , OwNer_UiD , key , iv)
                                await SEndPacKeT(whisper_writer , online_writer , 'ChaT' , P)
                            except:
                                pass

            online_writer.close() ; await online_writer.wait_closed() ; online_writer = None

        except Exception as e: print(f"- ErroR With {ip}:{port} - {e}") ; online_writer = None
        await asyncio.sleep(reconnect_delay)
                            
async def TcPChaT(ip, port, AutHToKen, key, iv, LoGinDaTaUncRypTinG, ready_event, region , reconnect_delay=0.5):
    print(region, 'TCP CHAT')

    global spam_room , whisper_writer , spammer_uid , spam_chat_id , spam_uid , online_writer , chat_id , XX , uid , Spy,data2, Chat_Leave
    while True:
        try:
            reader , writer = await asyncio.open_connection(ip, int(port))
            whisper_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen)
            whisper_writer.write(bytes_payload)
            await whisper_writer.drain()
            ready_event.set()
            if LoGinDaTaUncRypTinG.Clan_ID:
                clan_id = LoGinDaTaUncRypTinG.Clan_ID
                clan_compiled_data = LoGinDaTaUncRypTinG.Clan_Compiled_Data
                print('\n - TarGeT BoT in CLan ! ')
                print(f' - Clan Uid > {clan_id}')
                print(f' - BoT ConnEcTed WiTh CLan ChaT SuccEssFuLy ! ')
                pK = await AuthClan(clan_id , clan_compiled_data , key , iv)
                if whisper_writer: whisper_writer.write(pK) ; await whisper_writer.drain()
            while True:
                data = await reader.read(9999)
                if not data: break
                
                if data.hex().startswith("120000"):

                    msg = await DeCode_PackEt(data.hex()[10:])
                    chatdata = json.loads(msg)
                    try:
                        response = await DecodeWhisperMessage(data.hex()[10:])
                        uid = response.Data.uid
                        chat_id = response.Data.Chat_ID
                        XX = response.Data.chat_type
                        inPuTMsG = response.Data.msg.lower()
                    except:
                        response = None


                    if response:
                        if inPuTMsG.startswith(("/5")):
                            try:
                                dd = chatdata['5']['data']['16']
                                print('msg in private')
                                message = f"[B][C]{get_random_color()}\n\nAccepT My InV FasT\n\n"
                                P = await SEndMsG(response.Data.chat_type , message , uid , chat_id , key , iv)
                                await SEndPacKeT(whisper_writer , online_writer , 'ChaT' , P)
                                PAc = await OpEnSq(key , iv,region)
                                await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , PAc)
                                C = await cHSq(5, uid ,key, iv,region)
                                await asyncio.sleep(0.5)
                                await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , C)
                                V = await SEnd_InV(5 , uid , key , iv,region)
                                await asyncio.sleep(0.5)
                                await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , V)
                                E = await ExiT(None , key , iv)
                                await asyncio.sleep(3)
                                await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , E)
                            except:
                                print('msg in squad')



                        if inPuTMsG.startswith('/x/'):
                            CodE = inPuTMsG.split('/x/')[1]
                            try:
                                dd = chatdata['5']['data']['16']
                                print('msg in private')
                                EM = await GenJoinSquadsPacket(CodE , key , iv)
                                await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , EM)


                            except:
                                print('msg in squad')

                        if inPuTMsG.startswith('leave'):
                            leave = await ExiT(uid,key,iv)
                            await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , leave)

                        if inPuTMsG.strip().startswith('/s'):
                            EM = await FS(key , iv)
                            await SEndPacKeT(whisper_writer , online_writer , 'OnLine' , EM)


                        if inPuTMsG.strip().startswith('/f'):

                            try:
                                dd = chatdata['5']['data']['16']
                                print('msg in private')
                                message = f"[B][C]{get_random_color()}\n\nOnLy In SQuaD ! \n\n"
                                P = await SEndMsG(response.Data.chat_type, message, uid, chat_id, key, iv)
                                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', P)

                            except:
                                print('msg in squad')

                                parts = inPuTMsG.strip().split()
                                print(response.Data.chat_type, uid, chat_id)
                                message = f'[B][C]{get_random_color()}\nACITVE TarGeT -> {xMsGFixinG(uid)}\n'

                                P = await SEndMsG(response.Data.chat_type, message, uid, chat_id, key, iv)

                                uid2 = uid3 = uid4 = uid5 = uid6 = None
                                s = False

                                try:
                                    uid = int(parts[1])
                                    uid2 = int(parts[2])
                                    uid3 = int(parts[3])
                                    uid4 = int(parts[4])
                                    uid5 = int(parts[5])
                                    uid6 = int(parts[6])
                                    idT = int(parts[6])

                                except ValueError as ve:
                                    print("ValueError:", ve)
                                    s = True

                                except Exception:
                                    idT = len(parts) - 1
                                    idT = int(parts[idT])
                                    print(idT)
                                    print(uid)

                                if not s:
                                    try:
                                        await SEndPacKeT(whisper_writer, online_writer, 'ChaT', P)

                                        # 🚀 Super Fast Emote Loop
                                        for i in range(200):  # repeat count
                                            print(f"Fast Emote {i+1}")
                                            H = await Emote_k(uid, idT, key, iv, region)
                                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)

                                            if uid2:
                                                H = await Emote_k(uid2, idT, key, iv, region)
                                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                            if uid3:
                                                H = await Emote_k(uid3, idT, key, iv, region)
                                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                            if uid4:
                                                H = await Emote_k(uid4, idT, key, iv, region)
                                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                            if uid5:
                                                H = await Emote_k(uid5, idT, key, iv, region)
                                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                            if uid6:
                                                H = await Emote_k(uid6, idT, key, iv, region)
                                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)

                                            await asyncio.sleep(0.08)  # ⚡ super-fast delay

                                    except Exception as e:
                                        print("Fast emote error:", e)

                        if inPuTMsG.strip().startswith('/d'):

                            try:
                                dd = chatdata['5']['data']['16']
                                print('msg in private')
                                message = f"[B][C]{get_random_color()}\n\nOnLy In SQuaD ! \n\n"
                                P = await SEndMsG(response.Data.chat_type, message, uid, chat_id, key, iv)
                                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', P)

                            except:
                                print('msg in squad')

                                parts = inPuTMsG.strip().split()
                                print(response.Data.chat_type, uid, chat_id)
                                message = f'[B][C]{get_random_color()}\nACITVE TarGeT -> {xMsGFixinG(uid)}\n'

                                P = await SEndMsG(response.Data.chat_type, message, uid, chat_id, key, iv)

                                uid2 = uid3 = uid4 = uid5 = uid6 = None
                                s = False

                                try:
                                    uid = int(parts[1])
                                    uid2 = int(parts[2])
                                    uid3 = int(parts[3])
                                    uid4 = int(parts[4])
                                    uid5 = int(parts[5])
                                    uid6 = int(parts[6])
                                    idT = int(parts[6])

                                except ValueError as ve:
                                    print("ValueError:", ve)
                                    s = True

                                except Exception:
                                    idT = len(parts) - 1
                                    idT = int(parts[idT])
                                    print(idT)
                                    print(uid)

                                if not s:
                                    try:
                                        await SEndPacKeT(whisper_writer, online_writer, 'ChaT', P)

                                        H = await Emote_k(uid, idT, key, iv,region)
                                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)

                                        if uid2:
                                            H = await Emote_k(uid2, idT, key, iv,region)
                                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                        if uid3:
                                            H = await Emote_k(uid3, idT, key, iv,region)
                                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                        if uid4:
                                            H = await Emote_k(uid4, idT, key, iv,region)
                                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                        if uid5:
                                            H = await Emote_k(uid5, idT, key, iv,region)
                                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                            if uid6:
                                                H = await Emote_k(uid6, idT, key, iv, region)
                                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                        

                                    except Exception as e:
                                        pass


                        if inPuTMsG in ("dev"):
                            uid = response.Data.uid
                            chat_id = response.Data.Chat_ID
                            message = '/d <uid1> <uid2>... <emoteid> /f <uid1> <uid2>... <emoteid> for fast emote'
                            P = await SEndMsG(response.Data.chat_type , message , uid , chat_id , key , iv)
                            await SEndPacKeT(whisper_writer , online_writer , 'ChaT' , P)
                        response = None
                            
            whisper_writer.close() ; await whisper_writer.wait_closed() ; whisper_writer = None
                    
                    	
                    	
        except Exception as e: print(f"ErroR {ip}:{port} - {e}") ; whisper_writer = None
        await asyncio.sleep(reconnect_delay)

# Flask Route Functions
loop = None
async def perform_emote(team_code: str, uids: list, emote_id: int):
    global key, iv, region, online_writer
    if online_writer is None:
        raise Exception("Bot not connected")
    try:
        # Join the squad
        EM = await GenJoinSquadsPacket(team_code, key, iv)
        await SEndPacKeT(None, online_writer, 'OnLine', EM)
        await asyncio.sleep(1)
        
        # Perform emote on each UID sequentially
        for uid_str in uids:
            if uid_str:  
                uid = int(uid_str)
                H = await Emote_k(uid, emote_id, key, iv, region)
                await SEndPacKeT(None, online_writer, 'OnLine', H)
                await asyncio.sleep(0.5)
        return {"status": "success", "message": "Emote performed successfully!"}
    except Exception as e:
        raise Exception(f"Failed to perform emote: {str(e)}")

@app.route('/join')
def join_team():
    global loop
    team_code = request.args.get('tc')
    uid1 = request.args.get('uid1')
    uid2 = request.args.get('uid2')
    uid3 = request.args.get('uid3')
    uid4 = request.args.get('uid4')
    uid5 = request.args.get('uid5')
    uid6 = request.args.get('uid6')
    emote_id_str = request.args.get('emote_id')

    # Check for required params
    if not team_code or not emote_id_str:
        return jsonify({"status": "error", "message": "Missing required parameters: tc and emote_id"})

    try:
        emote_id = int(emote_id_str)
    except ValueError:
        return jsonify({"status": "error", "message": "emote_id must be an integer"})

    # Include up to 6 UIDs
    uids = [uid for uid in [uid1, uid2, uid3, uid4, uid5, uid6] if uid]

    if not uids:
        return jsonify({"status": "error", "message": "At least one UID must be provided"})

    # Fire and forget async call
    future = asyncio.run_coroutine_threadsafe(
        perform_emote(team_code, uids, emote_id), loop
    )

    return jsonify({
        "status": "success",
        "team_code": team_code,
        "uids": uids,
        "emote_id": emote_id_str,
        "message": "Emote performed successfully!"
    })

@app.route('/join_and_perform')
def join_and_perform():
    """Join a squad, perform actions, and leave immediately - for simultaneous use by multiple users"""
    global key, iv, region, online_writer
    
    # Get parameters from request
    team_code = request.args.get('tc')  # Squad/team code
    uids = request.args.getlist('uid')  # List of UIDs to perform actions on
    emote_id = request.args.get('emote_id', type=int)  # Emote ID
    action_type = request.args.get('action', 'emote')  # Type of action (emote, invite, etc.)
    
    # Validate required parameters
    if not team_code:
        return jsonify({"status": "error", "message": "Missing required parameter: tc (team code)"})
    
    if not uids:
        return jsonify({"status": "error", "message": "Missing required parameter: uid (at least one UID)"})
    
    if not emote_id:
        return jsonify({"status": "error", "message": "Missing required parameter: emote_id"})
    
    # Check if bot is connected
    if online_writer is None:
        return jsonify({"status": "error", "message": "Bot is not connected"})
    
    # Create a new asyncio event loop for this request
    try:
        # Run the join-perform-leave sequence
        result = asyncio.run_coroutine_threadsafe(
            join_perform_leave_sequence(team_code, uids, emote_id, action_type),
            asyncio.get_event_loop()
        ).result(timeout=30)  # 30 second timeout
        
        return jsonify(result)
    except Exception as e:
        return jsonify({"status": "error", "message": f"Operation failed: {str(e)}"})

async def join_perform_leave_sequence(team_code, uids, emote_id, action_type):
    """Perform the join -> action -> leave sequence"""
    global key, iv, region, online_writer
    
    try:
        print(f"Starting join-perform-leave sequence for team {team_code}")
        
        # 1. Join the squad
        join_packet = await GenJoinSquadsPacket(team_code, key, iv)
        if online_writer:
            online_writer.write(join_packet)
            await online_writer.drain()
            print(f"Joined squad {team_code}")
        else:
            return {"status": "error", "message": "Connection lost while joining squad"}
        
        # Wait a moment for join to complete
        await asyncio.sleep(1)
        
        # 2. Perform requested actions
        results = []
        for uid_str in uids:
            if uid_str:  # Skip empty UIDs
                try:
                    uid = int(uid_str)
                    
                    if action_type == 'emote':
                        # Perform emote
                        emote_packet = await Emote_k(uid, emote_id, key, iv, region)
                        if online_writer:
                            online_writer.write(emote_packet)
                            await online_writer.drain()
                            results.append(f"Emote {emote_id} sent to {uid}")
                        else:
                            return {"status": "error", "message": "Connection lost during emote sending"}
                    
                    elif action_type == 'invite':
                        # Send invite
                        invite_packet = await SEnd_InV(5, uid, key, iv, region)
                        if online_writer:
                            online_writer.write(invite_packet)
                            await online_writer.drain()
                            results.append(f"Invite sent to {uid}")
                        else:
                            return {"status": "error", "message": "Connection lost during invite sending"}
                    
                    # Small delay between actions
                    await asyncio.sleep(0.1)
                    
                except ValueError:
                    results.append(f"Invalid UID: {uid_str}")
                except Exception as e:
                    results.append(f"Failed for UID {uid_str}: {str(e)}")
        
        # 3. Leave the squad
        leave_packet = await ExiT(None, key, iv)
        if online_writer:
            online_writer.write(leave_packet)
            await online_writer.drain()
            print(f"Left squad {team_code}")
        else:
            return {"status": "error", "message": "Connection lost while leaving squad"}
        
        return {
            "status": "success",
            "message": "Actions completed successfully",
            "team_code": team_code,
            "actions": results
        }
        
    except Exception as e:
        # Try to leave squad even if there was an error
        try:
            leave_packet = await ExiT(None, key, iv)
            if online_writer:
                online_writer.write(leave_packet)
                await online_writer.drain()
        except:
            pass  # Ignore errors during cleanup
            
        return {"status": "error", "message": f"Sequence failed: {str(e)}"}

def run_flask():
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

async def MaiiiinE(account_uid=None, account_pw=None):
    global loop, key, iv, region, current_account_index, account_list
    # Use passed credentials or fall back to defaults
    if account_uid and account_pw:
        Uid, Pw = account_uid, account_pw
    else:
        # Default account (can be changed to load from a list)
        Uid , Pw = '4247579250','17BCCD4785EC8A94D3F587CFFC6464AA884F2A8C00F79385414559A120DA566B'
    
    try:
        open_id , access_token = await GeNeRaTeAccEss(Uid , Pw)
        if not open_id or not access_token: 
            print("ErroR - InvaLid AccounT") 
            # Try next account if available
            if account_list and len(account_list) > 1:
                current_account_index = (current_account_index + 1) % len(account_list)
                next_acc = account_list[current_account_index]
                print(f"Trying next account: {next_acc[0]}")
                return await MaiiiinE(next_acc[0], next_acc[1])
            return None
        
        PyL = await EncRypTMajoRLoGin(open_id , access_token)
        MajoRLoGinResPonsE = await MajorLogin(PyL)
        if not MajoRLoGinResPonsE: 
            print("TarGeT AccounT => BannEd / NoT ReGisTeReD ! ")
            # Try next account if available
            if account_list and len(account_list) > 1:
                current_account_index = (current_account_index + 1) % len(account_list)
                next_acc = account_list[current_account_index]
                print(f"Trying next account: {next_acc[0]}")
                return await MaiiiinE(next_acc[0], next_acc[1])
            return None
        
        MajoRLoGinauTh = await DecRypTMajoRLoGin(MajoRLoGinResPonsE)
        UrL = MajoRLoGinauTh.url
        print(UrL)
        region = MajoRLoGinauTh.region

        ToKen = MajoRLoGinauTh.token
        TarGeT = MajoRLoGinauTh.account_uid
        key = MajoRLoGinauTh.key
        iv = MajoRLoGinauTh.iv
        timestamp = MajoRLoGinauTh.timestamp
        
        loop = asyncio.get_running_loop()
        
        LoGinDaTa = await GetLoginData(UrL , PyL , ToKen)
        if not LoGinDaTa: 
            print("ErroR - GeTinG PorTs From LoGin DaTa !") 
            # Try next account if available
            if account_list and len(account_list) > 1:
                current_account_index = (current_account_index + 1) % len(account_list)
                next_acc = account_list[current_account_index]
                print(f"Trying next account: {next_acc[0]}")
                return await MaiiiinE(next_acc[0], next_acc[1])
            return None
            
        LoGinDaTaUncRypTinG = await DecRypTLoGinDaTa(LoGinDaTa)
        OnLinePorTs = LoGinDaTaUncRypTinG.Online_IP_Port
        ChaTPorTs = LoGinDaTaUncRypTinG.AccountIP_Port
        OnLineiP , OnLineporT = OnLinePorTs.split(":")
        ChaTiP , ChaTporT = ChaTPorTs.split(":")
        acc_name = LoGinDaTaUncRypTinG.AccountName
        #print(acc_name)
        print(ToKen)
        equie_emote(ToKen,UrL)
        AutHToKen = await xAuThSTarTuP(int(TarGeT) , ToKen , int(timestamp) , key , iv)
        ready_event = asyncio.Event()
        
        task1 = asyncio.create_task(TcPChaT(ChaTiP, ChaTporT , AutHToKen , key , iv , LoGinDaTaUncRypTinG , ready_event ,region))
         
        await ready_event.wait()
        await asyncio.sleep(1)
        task2 = asyncio.create_task(TcPOnLine(OnLineiP , OnLineporT , key , iv , AutHToKen))
        os.system('cls' if os.name == 'nt' else 'clear')  # Better cross-platform clear
        print(render('DEV', colors=['white', 'green'], align='center'))
        print('')
        #print(' - ReGioN => {region}'.format(region))
        print(f" - BoT STarTinG And OnLine on TarGet : {TarGeT} | BOT NAME : {acc_name}\n")
        print(f" - BoT sTaTus > GooD | OnLinE ! (:")
        
        # Start Flask in a separate thread
        flask_thread = threading.Thread(target=run_flask, daemon=True)
        flask_thread.start()
        
        # Start queue processor
        queue_processor = asyncio.create_task(process_queue())
        
        # Monitor connection health
        connection_monitor = asyncio.create_task(monitor_connection())
        
        await asyncio.gather(task1, task2, connection_monitor, queue_processor)
        
    except Exception as e:
        print(f"Critical error in MaiiiinE: {e}")
        # Try next account on critical error
        if account_list and len(account_list) > 1:
            current_account_index = (current_account_index + 1) % len(account_list)
            next_acc = account_list[current_account_index]
            print(f"Critical error, switching to next account: {next_acc[0]}")
            return await MaiiiinE(next_acc[0], next_acc[1])
        return None

async def StarTinG():
    global current_account_index, account_list
    restart_count = 0
    max_restarts = 5  # Limit restarts to prevent infinite loops
    last_restart_time = time.time()
    
    while True:
        try: 
            # Check if we're restarting too frequently
            current_time = time.time()
            if current_time - last_restart_time < 60:  # Less than 1 minute
                restart_count += 1
                if restart_count > max_restarts:
                    print("Too many restarts in short time, waiting 5 minutes...")
                    await asyncio.sleep(300)  # Wait 5 minutes
                    restart_count = 0
            else:
                restart_count = 0
                
            last_restart_time = current_time
            
            # Get current account credentials
            if account_list and len(account_list) > current_account_index:
                current_uid, current_pw = account_list[current_account_index]
                print(f"Starting bot with account: {current_uid}")
                await asyncio.wait_for(MaiiiinE(current_uid, current_pw), timeout = 8 * 60 * 60)  # Increased to 8 hours
            else:
                # Fallback to default account
                print("Starting bot with default account")
                await asyncio.wait_for(MaiiiinE(), timeout = 8 * 60 * 60)  # Increased to 8 hours
        except asyncio.TimeoutError: 
            print("Token ExpiRed ! , ResTartinG")
            # Try next account on timeout
            if account_list and len(account_list) > 1:
                current_account_index = (current_account_index + 1) % len(account_list)
                print(f"Switching to account: {account_list[current_account_index][0]}")
        except Exception as e: 
            print(f"ErroR TcP - {e} => ResTarTinG ...")
            # Try next account on error
            if account_list and len(account_list) > 1:
                current_account_index = (current_account_index + 1) % len(account_list)
                print(f"Switching to account: {account_list[current_account_index][0]}")
            await asyncio.sleep(10)  # Wait a bit before restarting

# Add connection monitoring function
async def monitor_connection():
    """Monitor the connection status and restart if needed"""
    global online_writer, whisper_writer
    while True:
        await asyncio.sleep(30)  # Check every 30 seconds
        # Check if connections are still alive
        if online_writer is None or whisper_writer is None:
            print("Connection lost, restarting...")
            # This will cause the main loop to restart
            break
        # Try to send a small packet to test connection
        try:
            if online_writer:
                online_writer.write(b'\x00')  # Small test packet
                await online_writer.drain()
        except:
            print("Online connection dead, restarting...")
            break

@app.route('/accounts/add')
def add_account():
    """Add a new account to the bot's account list"""
    global account_list
    uid = request.args.get('uid')
    pw = request.args.get('pw')
    
    if not uid or not pw:
        return jsonify({"status": "error", "message": "Missing required parameters: uid and pw"})
    
    # Check if account already exists
    for existing_uid, _ in account_list:
        if existing_uid == uid:
            return jsonify({"status": "error", "message": f"Account {uid} already exists"})
    
    # Add account to list
    account_list.append((uid, pw))
    
    return jsonify({
        "status": "success",
        "message": f"Account {uid} added successfully!",
        "total_accounts": len(account_list),
        "accounts": [{"index": i, "uid": acc[0]} for i, acc in enumerate(account_list)]
    })

@app.route('/accounts/list')
def list_accounts():
    """List all registered accounts"""
    global account_list
    accounts = []
    for i, (uid, _) in enumerate(account_list):
        accounts.append({
            "index": i,
            "uid": uid
        })
    
    return jsonify({
        "status": "success",
        "accounts": accounts,
        "total_accounts": len(account_list)
    })

@app.route('/accounts/switch')
def switch_account():
    """Manually switch to a specific account"""
    global account_list, current_account_index
    index = request.args.get('index')
    
    if not index:
        return jsonify({"status": "error", "message": "Missing required parameter: index"})
    
    try:
        index = int(index)
        if index < 0 or index >= len(account_list):
            return jsonify({"status": "error", "message": "Invalid account index"})
        
        current_account_index = index
        # Restart the bot with new account
        # This would require more complex handling in a real implementation
        
        return jsonify({
            "status": "success",
            "message": f"Switched to account {account_list[index][0]}",
            "current_index": current_account_index
        })
    except ValueError:
        return jsonify({"status": "error", "message": "Index must be an integer"})

# Also add a queue system for handling multiple requests
from collections import deque
import threading

# Request queue for simultaneous operations
request_queue = deque()
queue_lock = threading.Lock()
processing_request = False

@app.route('/queue_action')
def queue_action():
    """Queue an action to be processed sequentially"""
    global request_queue, queue_lock
    
    # Get all request parameters
    params = {
        'team_code': request.args.get('tc'),
        'uids': request.args.getlist('uid'),
        'emote_id': request.args.get('emote_id', type=int),
        'action': request.args.get('action', 'emote'),
        'callback_url': request.args.get('callback')  # Optional callback URL
    }
    
    # Validate required parameters
    if not params['team_code'] or not params['uids'] or not params['emote_id']:
        return jsonify({"status": "error", "message": "Missing required parameters"})
    
    # Add to queue
    with queue_lock:
        request_queue.append(params)
        position = len(request_queue)
    
    return jsonify({
        "status": "queued",
        "message": "Action queued for processing",
        "position": position,
        "estimated_wait_time": position * 5  # Rough estimate (5 seconds per action)
    })

async def process_queue():
    """Process queued requests one by one"""
    global request_queue, queue_lock, processing_request
    
    while True:
        # Check for queued requests
        request_item = None
        with queue_lock:
            if request_queue and not processing_request:
                request_item = request_queue.popleft()
                processing_request = True
        
        if request_item:
            try:
                # Process the request
                result = await join_perform_leave_sequence(
                    request_item['team_code'],
                    request_item['uids'],
                    request_item['emote_id'],
                    request_item['action']
                )
                
                # If callback URL provided, send result
                if request_item['callback_url']:
                    try:
                        async with aiohttp.ClientSession() as session:
                            await session.post(request_item['callback_url'], json=result)
                    except:
                        pass  # Ignore callback errors
                
                print(f"Processed queued request: {result}")
                
            except Exception as e:
                print(f"Error processing queued request: {e}")
            finally:
                processing_request = False
        
        # Wait before checking queue again
        await asyncio.sleep(1)

if __name__ == '__main__':
    # Initialize with the new primary account (4315451986)
    account_list.append(('4315451986', 'CE49D61FAA02D3439DBCF56434A067D392CF9F0559AE2399B05CC77AD5050B4E'))
    # Add the backup account (4247579250)
    account_list.append(('4247579250', '17BCCD4785EC8A94D3F587CFFC6464AA884F2A8C00F79385414559A120DA566B'))
    asyncio.run(StarTinG())
