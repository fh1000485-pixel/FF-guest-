# -*- coding: utf-8 -*-
"""
Encrypted runtime wrapper for app.py.
Requires OpenSSL and the same Python dependencies as the original application.
This protects the source from casual viewing; the embedded key is recoverable
by someone who can inspect this wrapper.
"""
import base64
import os
import subprocess
import sys

_KEY = "80f5e4df96291233c3a4fdda7c6a2da3f709d57b042dc1da79b19555d956662f"
_PAYLOAD = (
    'AuWrjY9>#4|Hj!ng$-rWQGqCXN=(wy)*ysvu7mVrG*nS&#G!-v)lYcd)T@I@VO@Ily_m{{VR=x=c;E^mkHOHz5SxZut$;l7RvX|m'
    '90z`cR?FD^>#(#N3^`!z^CN}ha(xYqx9k4z$V+6-yueTSs3(-3VT?(w)M6=B?pnF%2cJ;*bycTz#8+fzP`6~wj(>C`4f;9AiYQo&'
    'JLpYdvVpcg;cRW5(A)j^bKS>>08ewvzRjPKJ>lOP&l@~MAeQotv(X*-#x~cjI6a7*8(#(n?{4Z-`Mc6*Qid7dQW&6KZB{Fec8)1g'
    'kv6A_XNHb_^oly=USxzQCkbX^%1nJ{UGF8f`VHL!9f0D0DRfa~2ew!D&(|u#V?@`))_pMawc`et__aJr;v~{mxRHKeNS#mAs!-C('
    '`pL}ubeLse%dv|5;tAp7Do<{QmH-+=do1vJ8*VB3p8=nUN(UrHcIV$$ueRIwf2-lgDj@zf1h`t79Nc{A*QAyrjLszVEHsM_4-V^!'
    '<tykp#zX=m5c0*u#k5_fh34)ni*MXpWI|)lRxa!KtEgNAmYg_vC$;Cw5Cj`i>`?tl#taOnota&}d7W|bQmaDLw3uQ$6dKIPE1(P`'
    '<x-=zd7bv+w0==nB9xn2)kZE?1K6c&cUzuak$wY)YYYUd)UW}^jGSf!#*^AQ12Cgc-=j^6Y!zjU>*9;Bwj9<Gmy5|0$3w)KtNIR_'
    '4}!cgEbT4Yh?X>Il)y>lg6-TTPv-bHis_ZJ;B)<LL{HqrU@v<8ROig>5o6*ZuC&r;tJ$r4LmTLT(T8yQMx%j$e3CpNy`k|aRH2^|'
    '<IwXif06xC%MU7#DvO(2CQKqr=nfLALP*b`4&V#3nH0$+JZE(9vJh&|66~;Hijedk^{}D#2*(qdO8NRMM~0R6CuX%1?6367;zH0|'
    'z%3yM%c|x7^kUEy$NF?4s>L8mN8Kx!f#AE>B6E`8GFYIpX1L?2!J|vika}k-^n*)=^}#C_`1a&tN^_sn6&+xvwSO+wKI?E~X*4Wm'
    '&^`I)MFw5gc>XE?!BvW_RlYxTJL_UsjTSCWS5{H9-J(cV6jq=S0*%TH`%DW1a^g2?$g}}TQ2P9vxcXWH?dpZYuaef!Vt<q1ktGQJ'
    'aR^doS#}RyOxJl0ZVQq&DekG3CA+^eGrOIQ0`)flSYIy`7X4FcH8Bl8Jaz3@WAK!_%ZLp9^G8SA{cvBQ@q}~nwF}-6`b*5(sx30o'
    '9D)v~?|}t=YJ3Ik=#b4Y0JWAn$`ZQwIC_HEBKS8mGZ@v{E~?19f{FI>{}G7RyT0qAwyg8heRxj}J=Lk8ct?QR72dp1TYhhNsCLx)'
    'WtTc{X1Xuw#UL$e2Tzv2mV{fd9N|c-y|%*337FeuugY&B`?fRF*WZOhl$fp#H)JF|F+#a}L1<pvykCK%$~kW|XL&+9@BM=;^c%GB'
    'n~*4K0oBtGrsz914nq*Di?Cte;BsTTIk2>G_z-i?Tab|xH-YHr{Ky{^XbeJHWSZOW<MN(zW4|(*39oL1Iq({fL>jkrOc7NEZWTVn'
    '_M2PLzF^IVyvOb;M;aN1w%&)|cxfy?OS(kqgL<mVGoOW4@w=n_HgdBCeP6@gtU&h2B&scPnfNOH2A6yovR9R4SKgOMCtKJ?4GTZB'
    'N<x|5IqgiaDUuMY47eF0G37lUhq}3n!^Bgy7}7lxjaGvSoaiC(Whwdcy18IOm6zt>pDhI2O4eX|_`SGqeec`p7McODv*!^IO*i?L'
    'mcHZkBtxrF@0X14mQnTA*w4Wzo~k~JQTy4Vq`-xh>_RSmkjz#60(?=F&RO$IpfI}Y;ObB!1=C&?<?M1Q`e8%Ja;}=U9qmZAY>CYU'
    'iI(p=qI4vReD&Gmfl4hFIDt<gu-n*zECUdSgKGwX24R*E4n`h;7Clf|U=L41@}r>X-B=Ki6T*NdC6KNVrbMLog4!+|PG!u0%3jw?'
    'KXxW<{grDz2ZGM){o@U~3ZTns?0Bd2-+;t8#bx=BWMZV^MW8Llm0w<b4U}_bVGTlFBP!t~j3`s@ZEi0)n_=yvfYX&Mx{zlERoa5r'
    '?r7@fye^$N&{P*+)I=q#fC`l@a^7$<S;{Kgk2jItjLKbNCx)6Dz=QT1d7iqFq-XE`=iSl^x`V9gadBsGCKpyfc36I49z2>@jx?2<'
    '6i=m9<QKO<UI>o04P~-IO0h<<M_kz{s)&zTj5{c1kX0u57k%I7AT9_4VyZDEJ5O!NUH&_pX}~0#*oGmFM0(#adX;=)L?3g#@((#l'
    ');4U4^a3RIFQx$70eX>`K6oBXoteDs$|nD)mI=|A<LRQ)e_Lzg<0{8c@IOIF3!NOe$49xl=h!l->>oU|I|q?xTbMQm->i|9Esknt'
    'C|^_8M=to%M?vFKn0%}LgA7(Ulaw^VfTK=Vmi7`q`clkVv1)|utIjyKl0@eM@zj*RAhU#}&qc3m+*mICWi+55AOtcR&q6fE5k9*v'
    '5JhAfzZ)GY<vgD!sCf!Dg;^huc$2aYdA6N8T0>2bg+q!R9zHFHR2T}p!PkKlTk<K0qS!A?=u)zo|1iwyQMtRUMT#h-!bg&RE+rL('
    'e!l3Bd`FOvVZ3E#26}H30A3(q!1)fNu}O!~47?FcZtw7H(7uH2A5fXhOCY2zV@zY+3#A1vK>LJ$mNuTqA67u4({$KC;fv99LKd7s'
    'F}k=eWoY;xT|Y4am@m>-g%7=P)P4Q`=eUl(T1-<H1$1(}v?|(Mf1&t$4I(#pl#<G`U*O4EAuHau=t|CEp6oC~^8-xJv&k=oqP##o'
    'D+dVh7*OpCGHn!$s_-=<&DLrtww(>VdABcOLr?J#&j^6+6eo{CSx<Dw9hI6iQMw{}y(5Dq*2rykXF&+#Mz7u=<Pda$%z4~S4mv>_'
    '(1(A+s_n{iPe;}hUwTaeNw{{KC?|@kxuRFUGf$Xq#82_q-7JOe>d+yO!ZoMtSlDEae4L)Ck@(3ndBGM3_<<lOE1(a{Y>(zoZ}8BL'
    'iv+(-rMa(Xr`|4+B>~m>R?VU&-zZ={_K!8uTexyn?X5vMsX|}VH|}CZ3FI!ttNprMBb&UI>p5m#cnlbuHM6M43!BV2=ClB{<s<w>'
    'k`-Yi`??LT*~8=z3A-_|=l_DFq}yS1g8Ki#<vUh&!U6>FNqVHBCasP=AWn?PVgvMhUm8AszG%P0=F8Y$=1kJDp>}}`AI{lSzDR7m'
    'FITiX!*SkG+$+2-RW#XKJq@sf26^4@lS4Q=e!avNKGDOR?m2!KL{5Q{4C*7o3gw!rO1Z;0oa(12=l8!7v&D(`E~Ba#`0^@a*imw#'
    'MOmn)(0P(33PkC;GHFEQ*1r2M5Vm92GO3f%V`C!Sz5d1r0fcr=b3fV{D_W#g4Z@WkTZ)Kwz8Vb&av<HRVgR>rmJ1@AWg|hDPmO@4'
    'gV;dNy`WV;$@IQbjk1aE3~dJt&AZy8+q8bcv(txcyvLsX8TT^n_~LCvT!*?vqJf)6d`7pnQBRS6udGytJv?POPV0Uzve3<Xg)qR~'
    'ZDVIa2%E7PMN*OU6*IAvcSt(l{8|q6%isq;&tyV!TiZlJ5!#3N`c%r-wXlS`2yfSPQO@EV#6a15HFt86@F0C*O~>lIS_o?C+t0R-'
    'XM;kV4iR<q2wsG9C&)bThO#l(_kCX838T=;Gt8bTs+9F<J2xqc8lhu4jak7;OlF}pC9Cp|r2TL((ya)aRf5T}Px+S>G){np_PxoB'
    '1R~{t{Pd$pvO!ML0^f@-B^WmJZ0akXj>57t9Z>k53Y$}JKVla!!LxNkTSwZzia~alWIQ#diB+n<#P;t)jxG+?+mMiEZupi>#A7$m'
    '6u9|QG}z>tOU2t}Cvgyw%!aT*z|26eTlDQN200bJ0gPBwu+#cpWuf~<bN@sC-tfHwT~W{Yww8uU7DZidrd^LC;`fpI;8}>*lC(f7'
    'W^lqkPp^fHFj};r)l?>@=dv#08v*nnN^$GZ*f)hcjKlAomJWH_wTNTWhKd-J-;uMyf3E;gZ}fVw67RgFw<*S!V7dfjFZ@(#2U0fI'
    '_m&xrFYGZgZ;FeH_mb@gLS-nG67Et;jwX4hRKE+q_<Dz|m6`0H(CpAnMw{w5i)bcMuq(;6?l*3)S1R$k1A9@PWC<WkrsDN;Q8LP|'
    '2Zd^@-=8U4H|g<7_sH@lIsoF)A1h)9BLw@c*GfD6eu@@EQPCgl<CbjNU45l#dxycqeOM9?E%9&Sb?LDxABHL4uGw@q4m%t96iseo'
    '1V9qdU|9haAMht(yNDFb_mdu%kZmb!1jMn;pPe4MU5XUd_Oza@z9}NW%QuQ>DXvP-wZtQH%7bX25=E3gmrq1L7l~GG7@A`S5n-8^'
    '|BAow*Mw98cS?{Uac{S@EJgE+oxsx1=zRbRO}Fz|&1VvFR)*ceXCDeOKEo+FXQGYd4>w&15X3+Si{Tkw_yy6Ul66OwhnIef)nwx5'
    '@IMSDZdhyafHr)bNo*&+FeJXKG%tW?(2=hF1OwQ!EUc3oi>fH&M3g|xe4_?6+^?&EP55>TkNDR4ZT~nzuaqr3h?-69)|*N=2#XUC'
    '^fp14HUL*$qqm~uPn-#9B6n~;dpk7CV4a)P>u!GV^kg&4=j2f`X%MN<IZ-ZkZT0Bp07yWX=gv##?T+zHQ|C2_#t}NW%j;x3c2|}#'
    'TW)&d6ue)L-%7gX;42`egGD!(*^%(L{7hw~(cx+H&KSpGlx*;<E;SdIkX^|PX77$C0sNay<j;U{j}TlMUp(`tl(@oZ+ksVvHrszM'
    'ePZF`gU3JXPIj_kL%_mWW7Q))CwRr-GuO((s89^NOHE4Ak~$Gr*#OA#J^B%9Oh|0FJc)v~jfL&E<gxHsTX|(G+`g$srxj1t*Kw^u'
    'V?>uvi-<kYnYA248cP(1j=1K@#Rr6;2RE^qg_goSaRiLGw4@cd6)C|8Y_+3RTo@04qXuE{iD<}X)E4rR+n+5Yc2L~EQ6J*_n9IA+'
    'GvvK=u$X5(45KZQHb^y6nvQ4_E&Ky5w4I_A;mMQSVU@x}89~(cAD|Tymh65had;Q79{0L2cMKC0ufkx&)Q;Nyp~u~`lFwqpVzd3F'
    '{JYEMj9K~Q;cfuq96(C;`|mVZ#@Z4`#F|6(E@}f5C*6nKW{nHSd(1o%b?&z7aB504sgC~8hC?DPyy{65r)PNQIMt96x9g~k+(HSZ'
    'NoS|!gYW0$(*pPd(<Ke7xT}K^6CvU1NTn=7#;j1Tqxa~Y5?Em?&IF%GX4<Axz+VO(EVk@WsK6|{{!ECi`XfklkKj%xr%>V)Pj~-*'
    '72=-qY1t`n#HKOV{J|Tp5YA0_!<Z|I)8^@L$Xf)>U>trDFsk|m)$Q4-^=Tz7@`*>VUFtW10v%<{E#l7`b&ULd4(`uwBkJ}66_loG'
    ';_~B>eSq<ZV2cF7L-PZ9z8-6)L1&RN8Wk!w^x=75#{CEa=(+<3iH>e`L%W||r427bKa`Ri?A)t>Mdn!&P)kQKYt7F0&`~ruzKwLm'
    '$@AdYqPyad(o4Ni3+hJuLRweF9BCWTM1xgzf)GZ*4hXFl<@cuyU;G2z&IV%kTXZ-)fq-6E*$JboV6Ci4f)YPFJF=n1W+-vI_>rro'
    '8H)_yqz<fzKAET-Zw3b^zbpTBbed`l*6C%G$49cOhDDZbnzIvlOwjx@P+6uDmp9_TcW}JB=iXr%;a>UL>>lsK%eL^!M2jSM+dKU*'
    ';Fri(GoqPhLTV(!9^r;lEnwg%;a2KcFp~8XaBW*p)*Q5`;b~N>L4vDMX&e;^`@hrK->B;G?6xSW)KkkM`Jx7c>Rf0+RNhTZ={x#W'
    'A^Javs=e13s<Eq|hvr1{z2uMd)4gFxa1(77ndZoGCXZh_9PK$re&%0VPLFxm&{IjJg~1SJhK}ZVuI^>3Fa^ZVk_@Xy0#IXcC}fk~'
    'ft}@N!x@z5NY(>dg0Q=<dv#-b$bqa7SIMb`ovo=x+vD_w9Mg}Y*wT)RkkUQr>qj19OE<Ow@t>N4#|vOvGq7*^Ew&h!vq1|en_?tn'
    'zYwf_9N+B>VHBEk0?^V$g!7jUAJ{fAJQXQ}o$3)GTJlSpnsCL#anBtmAoJks{=eXIoM%x-^i54@SlgxRM^TcdyJk?4*T`tf-{NcL'
    'jFsu<F$7=l%j&#mr6C^*Wm1?g$mz70M^j0CBMKPr6=+~Osp90r01Td0IQsTT8?#!%ysr7_gdr(z3d>k?_g%;Tll^{=EoQPO14a2u'
    'UlUPpWnv-*NMr?I+;H>LKpFDU(DHd$;Mehr>yz&pN+WSR?P$zpKB(TI6P(_ypo1{Y1Tdputl^PusUBo}fX*0G0>{^Z{u5L{y!uNJ'
    'EIE{X^ro(CR890h|9DK^Q0@r;kR0<W-s(xi>Z2H3pbaBoNT$O-^mtRM@CFw*ZkE-ZcuPkZH_uCl*F8+e$%lSTw12vv$7TLi_19MO'
    '8hXn-8@r{KvmHvUgz}@r;>Y3HwOkI{q*Zime#bcwWIKEAig~9Xl-^@v6_#6cWNTq;+Bg9FSu0O@eNJbyXRpVv#2qAUy=!?}XWLcz'
    ')r)H`lbOn)S7lITY^KmOH56)WEgH2^sR<!L^gsAFgy|Sx<7{kQ=Z)tq{uBX_HkgAI2i6LuARfkpc)1(zQnM6^wI0t=wHUqpP)EI4'
    ';rQYA^yUx+)xXKg`6^eNB=o!EwXU}@zhhq0C0OW<?@n6J;dNAfYK4a;>H=%0KG}t{{)*HwE(-d3+NbKDWtpT)-aL;2Jk)&sOu__U'
    'ToE7fRKlZ)D1LYa;(M}f3f`N~fnzM)14l#RrIOnB0R}31Rlp)ulE~cz9j?CU-W1<o;l)-_bLOO9MMe42<<9vacQ?FsN>}LdjTJZQ'
    ';K(3UX9UE^-BgmSE49T*mUs!m0C~ZQT$4uN^5Q6ZAa}JjU~V&8mAaGX`E(ixgomN?+U22(B-lX!1`H|Jooc0c<l~lkTO(G#aaT)J'
    'K0}pEnG1gz7587#Y-udHQ$@!#EWcpKbv4(2X1;ZKjGkmzP?ZX_Kkc8o>#QVgU=}>wV49Je2n$ldc`tc%Yo=Iq&-!)GIe0uBrTlma'
    '=PfHuLDn*!-u-H0zzWdW-T!`ZW^y3;J;8me)}rSrz49P4n#=mL4jH;5GVEh^ek_(%TyjO1^CQFStlwBSrcny;1Sqdwbg9SF_O=AI'
    'sN=_HOO$loPqV2IWM|tgV{DWkW|1K#Oo1#hOnm$=#6P9!V6O_<3r8-3SeISJkN6ulEvE5#mmsik)#!!HF5xQYaWDHa8fa7>WW8RV'
    'gA3s}gIWsJ;6zMU4mKmPK7$jyZH$ffrZFqOU=}`}SpvB-N06+Ex5aYBc%z~ZVYOT`K}eC()dS)h8CLektCSXkG@5#vMImN93@4(f'
    '_|Fl`HHYo}T=z<im$@x5X)^i;soxELB`G!<D{|)a?<%dt8aMy`2uX+R!TK=EtiJ?s>M*|dalE!5H;5f)=v{5|21xG907<7Ju<7#+'
    '(RJbS;}XnZHBv@%aNK5NdeP_)rNtwVB7bEYIF}(io2Eh6=ebxhD(L{V{H+pIjTVlZHBmb{h7>Dik&T)`<Vj2nCV7z#!3dv#MoT0E'
    'H;{um#gVH1b$TXtJwDi#!b@g|L)x&;cqY&*a-?P~r0}5PrB6Q4IpB22kCT8Z3gZqmHl0`PFeXeVAf)#TW_b>%=YIL%u7bXW-3laR'
    '_PQANo;G^}f>)*@1#gQRVDNn4k+@j<2tN;(DQr_cv10t+Pnxp*dU5tigD+=ZO;QT8>TW9O&i2~GNwl5_fZdmcZlx$Fp9vdPg&hiO'
    '&5aY%)X6;zJ`@Tqo;u3IA`eba8#ICW$$XG3Y|)cn<5QE&Zvb%pDvD(UuEBA7xX$ewZ_m%0YfV&}|42(dY@e#LgmUo*-tn|~1)a-U'
    'noaulJ|D8kV>>gdwwE&nkh+AreV{@~NYe5Wzfbr>1}=(*4&l}cR)O)j+WwjBMXqziloHNl=yK8-V8uf2csx=CsB$OybWB8WPLs@c'
    'gHa6-rTU6SjTos0Vp3fwI5Say8Ss?5u0i?ew^H4DaBDbhzzVk_?_+?=ejG22=@w=$oXUzv)?PId?p1>k+|YRzFS21@5IhO4u1KY('
    '1PisV1c-QAz!Y%X<>pukGrBIiv^O*+bZz4zGsx8(g7~hdeY|QcoO2xIP~4@S!VrDF6<Re@$YIC=pU|fN<^}YE+(~Mul3oV5P#bNU'
    'A*{8MxSJ3BmW%A5HzI0zdWBbxQ&<C@3h{8oc((3puX*Suy5a})C`^MJwfdX#+hYahty5_?FCZaBjd(QsfBEql5}g0f$JZhn)5^_M'
    '>^W>_RMh*5TTGx{&^c}2CAtlu1y%I4)X|@>H07SKC-yL%QtBq>5=$t3t_kE9rn%|BcB*%Lqj*s|CCs@$JC^kA9RQni6t1YcOqTO6'
    'O%M$?8t4KN&NwUj%0<!oXmBRVu|YeDxPS7)R%9-T`#V|)U=&{C6(Vr<aqT$s?PmnKqn?uGtAjM$R!=?w18z+EVqCtlu|hn#R+t)h'
    'Zt210?=3nt&u8UqXjv+H-)0r(-`y0ojnM>1K&+_=Zoi`Djl)FGKEh3~$Z6Z*WC87(_m~Lv+8AEM-FMP&06vS!Pb#jr7-&L3@spv^'
    '3I(*PGXH3KJ<%Y^z4>fuvW1B>Ig(%~ZEq~p5QTO^5A?;!lp?40!`sJ|+zY-_6^|H^{H}M?<LTE05gjUyqA%^mhKBWngxPlH#y8%x'
    'kA6GV<MAs`OWt_s#6-=9a5#r%pL<)g9qzW+YkHarQk5fC>83229{~C~`RNWYP6LrNob6iE$czN#sKw2*nzx-AJ7IjWR`H=g)yY?g'
    '(>e!1mTef;uOcK(M?aVZlEl>VSRg9i8}A=RJ8oN9)0nf8RcVO*Z|?Fly>eMRm=HNVuYDK{r|)yY6X?Ig-TujO4?U>Im8csl8ZJS~'
    'Nm$e}*J5Z>Yy&1<y^q~R)jnbJoMU}?`I^qkicfP2!4%>I?Ypy)Dd+*{oK_PD^EbfI#M3oL6qsNw9~?IUBV&({!l#tJS1qnf3&$&t'
    '+g@2!M|hI?8)I~paMbXNoccyQp=Z*P?5)vXc%?1t{mQY(Prh^cg^wLY&uRNka9XLCniTiWZKQoX5itc)>|u6r)PlB~zMZG7-+6;e'
    '=D5+NL*I&>q)I-{dUk)&m*8Gaq;jA$`X`ik4}7PkCobikdS#O_7%yn%O;U-v)YD#b(6}}j(eM3!CJq-{%t1R^%(87Xqz9fC8gxfn'
    'V+8Uon30(9P-!QfDmF!C=I7jsEP{9$b|yHvbbrMXJ&E1=ZY#WyIU@H;JAfJX=&EZg;*Mrvmh({<u&L@v$3_b+uYj`xv<H8jpnmR_'
    'pl=<XN?s=_FgJFYSR%s#-2b}+$q@p+7KwtMn?a|PX-iC(ZLuR>hTg-#KE42G^3*8DFV|Jw*AQXnEL4K1Fq--deuTw~jHTdBj-lay'
    'av{#=Eo-ZC)N+$sqdMwat;>GjO0=iAV>$gz#`lmCZd^Ma;^A>JWKr-N&_=JSCHMpZlsTr2VP7=+bBb5X<zDaP3~+f9LzL-UJpwtC'
    'g-ym#_a1UMQW%tCHZUE#lCFspE1ST68bT1MA+NWF+S(V5*KHn9)L7W~B<dz}u<HOO5!kFogaJ}Sq@9`#${NRLyx0G1POejq%FIEC'
    'zr(6(x^B5YY(2!e%kp@%-3D%C*NN^~X~p>1MeN5}5{ilH=D3jp4j+ao@*(j@Tp_Vtlc2qMr9OtMGY`@r&>GiVuO2D0_1+rRW(Wm|'
    'PnSh51~4x!6Tmv!1tND1;SViRzO76uDXrJlLCVc;PXrWO@u$;V;;4=~Ts}{U$(40mu&(TULEyBPiilhd3DK#Kd7q>=e`O9$L3S`a'
    '%m{{xrpaeA!L*kvCar82!{R2}z>!?G-yI{LK`O@P0F~uEYz?FK0-f>w&Q8Ib4uiiQi9~&iXTZCecNPipI?j<EXPr3O5)NTPeeBap'
    '*C<lhD|Xh=Fd_zDNX<rfpWo&nj->QvftO||ErV|l!o10G(VRnNd3iUS@>}~zSz!$jKPjtgj_3D$IQYAUvRQ@QDrwd4BkyqMjyD+&'
    'XhE1Ri}JXhixn$+af|Y^bLDW2dBX&*=E7M+i0pi@7_lqE4S@4to$bc?-~P*yHtu<4?0>|>#W5$-n;GA=uc8h#1hfZ`gYk~w;fSnw'
    '@mkG93;*dr!MtGQudYhROziBxTIK5qsrssI&|egQ8Y1S|Zk~e5)Icf0@Qz>9Y|6nxv-|bI>n;5Xay#x96~~L~vJ?<#;RFJn`u%c%'
    'n%DyCNS^HW8zNc4+Bji18g&&WH`c?a``64$w?i_2GD-VGm~0&ht{~dQ4=*w#JxOlcnPx_$WT|@|f+U<GxA=#6aS2I2m?Q-|W`6EB'
    '>MX>b*(OpgLJGoZ{{<r|x6u8IW^qi;!hYO-kqtN0-=$<ZKdP0dT$xws6%|C^d>FpLjW28b%x|P5Y+m@4L)->Wc#ZKbR%fVz+vAdc'
    '8|C*V-9&PSYjr4res^{9M$P~=_kzUE9i1;i#R3!#K}!sG{ONh`_To4qYHR9B--ffxTDVQeYZBAA9-F@bmJvz}LSl1ZnY2hClaMo{'
    'K`^t|!Ki(8`TrGaxp|}uzE2rd5yAzP&ey~6vP+)7P~n&`EHJs7#M~W)0p{VZn$hRq!<e9~=2th3RMgb|tuX<}6F_|N7XMiHyhtA#'
    'UJYImm%NHUU_<*&fw{W#n8g=TST83jHMzpUaD+)l>Q4>ux0dio^1S%3z4FK+3{TmxPUn}zK>e;wiYuazp*AxMORy}JE8cYBTA1jo'
    '<Sh6ml^TNQ<9knYM;EOYYU{`nr_Cq1iL2s6tJ5nh*4rGaRIOZ!MDCC3005Icm#sT!cwfLzEh;)K`MShVAiD4?u%YGT-`s9+!t1CA'
    'm}vpIL?yye@mQFx?jUvXBjQc2Z5WuJ4oEShq`Hzj^2{AQ_q}gNvb}-orO~usES!%4Gr~v9Y?b-#9=x|a2psrvZpu^x#923=LE4B-'
    'JGlN+42zV<9?!E)$cmVTUnq$v*xD(fDFP5_{UuJFxlYAk#FQDG(J!H7?s!(fKVk$U9;y%K)yq>qC24m`K_IXocdNPjtJ&Hr-5*o>'
    '<muOJHttf1$e5`v%m1}Ap|;egu3^a%7ScP&R#t9X`Wi~`o4f9a!_q!$pF_KLr=4^ofsi~$CoH(tl-ImzHCmMET+KE(bAoX2V`n%i'
    'Dh`W;Q_4T}B^4;w^79v7+Kv+_%oh=~En!>bCWqEDKDXr8qC#+o4c|)YS&89lKY9j4<?HmJu5GFb3e_h(03dk0A^DH<z*w9PLy<Fu'
    'CP<y@;0rA=b3Bksio>nr-#@`)B&ss^6zCClZ(H9U;T7wG^NQQYUR*Cz`?gj2%8_|KVynu5H%INh7awGejbTP=(uz;tE3qft-u{go'
    '1CF72)eK~;pt(<P*oN1wng|C-$DO>*Wf1ih-NhHOoSil}<=Gb;IyD78C&b+a5tfQ6G?F-;&7Inj?4>*XfY{|@%^tIjP_F$cQiOP#'
    '{(25SKh<k^&?Qq+WlaiA>{I$Pip60z(WxC9U?mAQPJ81T4i1qVQj?&k)9l`zGPEkdU^=-2-m=Ih*QUc(ZT|K1*SpUuIoP(bts8V{'
    'Z}4<Rw@R6!RITSwZmE;uQEt}}8J&^f-d+ahwA@b2P7=OPvD1^{dlLbHOy(#-9$0InF<z1s)*+L5cTou6oJGFf0VS$Z_6YG19$#vP'
    '6BN^^A)IgNNB%?It=_Ag%jfrV;|R862}hcxnR((fQ=J!9g3;G|QQ(r`_<bNj&jEkD=}WO!NXr`*;ijsFtOUR)SDN0wcN23bttHnb'
    'oBJ`=beo677bx!M;T1)fvEZDMj+#R0dfVgJAVaqyM$iM5_j~zwW-vsC#QhyH;q9ah!>0&lEiaH*Z~j2vtHU@_AmH)SoE%UD$=L}X'
    'EF|Em8MYJP8;V}aj<o(81@9v8BcW-fP5gg#SjNAzx|QyU!h&eSDMpy8*kkR2eR5;1-8-KHNF^N}6{M)UDotiL9D~R-tEI^C4Vkz('
    'p^G~$k+|%)UHd>816MYH9B*K!C()NT(c9UrvbT0pasbSrB2&Ln1U-hE)DlixAI-<XCaQWf?W6#e2(a6B!slk0Hzx|Qa>m)S50g6+'
    'RVc8&MdUzh8Ry6iNa~RwqVbnuDRdD1w#K7L()V4)@9bY$v9}QPCE@}E87X+&Et@Xz#NF&!;2u`)Lgwr7UUV3@yS>Z*_j(e}s$@LU'
    'tf`h41X!cQvv%!SE81Yo7%>0WD{aCltJIBr8MtO?<Kxz=IhaNoBX{CfVlUU<Ap!ac2oBB7;})^4G>SN7atq7;m8wEaH&IRttJsEa'
    '11!Hc$d`vDAKiL1k8BJsgY-E*QR&IxX%^#rm1opm@o1xVQ<1{j%`zkggm*cRcOZ`AVIgG$N`+fKrrIV}%Qua`16bl2Fw%)!PC9K&'
    '=+5Ug{;8?t5f{;&sz&NgKmoSLp*QRiqoY)WpQ&k3N^k*gi5(MYQuwxO_Q~UJ4{~ZtzA_JnQny`GTbcya3uzdxaq?@rq-fm3&%Owl'
    'aPZCXs;{-QExo_SM8AN*_Cn;u@#KwcnkyIH{vDelzer*YAH_DPzNra#)aOapcaW*$QKTCT-5gpdlaOH5pmb3qpi<>P#F1`uUQ(cR'
    'WUlnee8taNvg*+krx)m^btHvun#KEom?**#RAuss;niGAi2|G9gSuV=gJd)N;kA&5dtvip*u|_bE#)wD6YV!y*+0q5%oVDEIpq`u'
    'E~;nqpD>s<0koeDej}k!e_#0HQ|r57`|CcN%hjkH=Qu&DUroamY{Ugb;!nmN%?(_22I$;`EN2<_SkwW|&ixS}%7A4q%W%XnGcVRw'
    'THTe_q}qdtyv~*yDMMFZ3gTo%7u#m^+tb!&uVyBI4kurM7fr!Vv<X-O+LMtMW(b0L`KM-EXQa|Js4@=b&53osNkLCY;!5yWv8odn'
    '#ISqhYLAY?oyv~Sm}HAPmn8H%vp++(G#a>+yz-Wab4|ZbkT>mb5a~NmCBM*TV|L6^zf#_>cm%`i{5+)Gp@+j%y;J!J*8qO<iwzmZ'
    'I#1YK$0YkkA;ou8Cj>7SOHO(AuY-SA-5%!S+xeN$pSH=kC(ee_RkSnzIpmYAtJ}+#%>yiL3xtw*p>%P@UyX#nSYR{Y7fr{PNWtWT'
    '5GlmiRz*2!5>M-9PTHm2sK=1Y(&#DNaIjgHKUzHd64f5>!38(R$a?QhGdKCv=a*(S5JLb6LepAu@i<kiYn<lw8qj~V@PlkWe9Rjd'
    'qh@Om2BQVCPaoJnaMM|?^laGOsQbW{<1m2-tdS~SmkJ#8|3Ct!6awL#S#=PjS4_I^)9PfM(L#LyB95}$u_6H`k+3f_N7}Xzw{hSu'
    'Y)YIN$xRx`34Dz$f60e+lI{OCSzfo#rnE%K0Nu4lVz??NG1v_)QH!1bZ@4cgmP`aVN96A}Mbf|8pSJ3!&(&Nm=Nxf1Q4EfPI`Tl-'
    'wv7wt11wKHTHw{~4yVGS4kbrQJ5UIEzLNjny!}SPZ$Q>|GHx;fs)Mk`ruu6E5*Lm2stKDcI#CeV{C7OWZzW)CGAvP&%qHQS*Ve-X'
    '#U(O&a{N-PS$!cy<_4h&!C~Xy7|`r+)3H~IcI(^JtniF#1GF#@a28;6T1YeADOVfV`%*%38fqtQIUDLWJ*KrQ-{}RiPaX2F*I<Ye'
    '3W`|b!VKO-MxEkQNc)lt?xmeX`M01><M8SlAS(o}ne&i9NFGe@k2`j;)5^6SzBgR_z*b<vq)C4ZROLI`PsrD0G)Gxa{S#swhLg`T'
    '5GZgwMWrqS+I}RiV7CBnAdGWJ3dE~{z(rE6!%0=T-WeTd%5*)A`%{z{_<T@R(|^DWbj=82*}%h>!9?_!>)EI(|BVUplVNPsL?GW%'
    'B`)QbapMCNQYQe?+1S)MFL5`*k_wYWfqp8HoEG)Q1Ejc_(tC5gNL@bu%am2SJ-Fa|gA?b_bG(-b-rtlMD7_KckuFkQuG5CwW_mbS'
    '%~^8+_)}oacQ*#5<gjTGA8%6Kfz7@_zW_KRWg4!Ez|(t-tE$~wMs12aZ&$SC-W(NUE3DC5D9Pnl<87j8CG~X_g%mB(Z@wnN{G?zx'
    'Yg&vu-15fVYtd>}%9<~7H@2t*M&!0cuXPYSN-JfvlCfB+0!~^;yii&9t%bk0Q#PW+gp$w^=cgZ3sW8owx((hI?jIX+fcTj3-oPjn'
    'n1l+_l_tmmXz8euff@hlJKQVmSfI&J8KG=q0;OVN@BKa0k?BkqmQ5Y39TWQUWS9}@?Yf(=s_U=vEUdxEZ`mR7$)`VH*uWfcRT#gz'
    'XZz8hb|TI}aZ^~>{7&*F$(P0U6$gV2)+f?N{obwkTb%4qf}8JXk$lm0-RbVeFQbo<tx7j5cif2S!8-j9>kHKMXk|`w5ZeSE*M}-*'
    '@#5~ELA3t5%`u@DPy4Lrw+HE3$B*J6PIR-!C$}2S%2ZLGoNM|&UZawJgZI~C6>=-<-ToCgjNi<H;-?I)6s??;T+`-nhNkFzh+d$U'
    'ZQYirN#}EV292=I44-&|FNt1-43`ZQvV^M*HjeRMISf@QpO*7yfXN_w0(2i)`8g7^>&S93yrSRMkc#oC(gnT)QgWSL%7qfcDb{VB'
    '`oa^HyB&GUkAI{Si3><qjitSka)~BO$DJ-asrbws!w-%2632)0L9I*1h-WHLOC4*WX8=@7P=*z$L=`!$kq$zACvPqKB!p0w4&FnV'
    'tQ8vp_kLZ6y@zVkFddoZAdr?|5a$@1s$eaIwkvFa*ghcWq{U6#ENsdhPHd9o?te({;S(Owj3jvOsyT@*{ty<47~rkyjoGD_fp{R^'
    'wmFtON$QnwZv5b`<mj9pn}zl;*1#k@M@Wv3AOU8C+ZC!_0fB~%OMAeH@jBJbvNRiKJQFxVM^snk-6KZHMZ|u}XZ;Jkx|S^hRCe{a'
    'I~Nm38{|sL^;G-6I~q#)|JupAB=`x!kNuyrH^q-OuZqSq>|O4xTC%+%lBEoK#*+N>LE4q00Tgr3c%&pQqNxjQMG3If)1AyKO8Ndx'
    'UWm}hOrbYb>`=?KmSch`%<*ea^p2!78>q`N>?fqIcwsEJ*B=#sWxvz$%HHN}V8l(q{Vxtlje1MH8mvfS7ltKk`NEc?p5@mynt<Yp'
    'Q<tdZjqp=sj5y4MqODngj{%^apG*g4!5ZeuK=Y#>w;~=TO3ogORP3V5!9NeJ9mgavVn?pWfJo$x=_Rjp#c+~wezPW_ysR&s8ieB}'
    '%h6}z>NV(?6(E<r;pZkf*V(a~A)E+kB9{IWD+t|09impn*{WU22W3hXaz1?Y!ta-AVs=7iujUkRnzWsg=3GNjxKfL@uGZu7G%pYT'
    'c%;Tju?#H6qTsu#oP9|`RIwh@?zg@yeypi?46m0Lr_DwZ4X!dGlWt6p)y+F5B6*DCF0YQTffV(O(iLk4nvfy07=!OuNRB}w=gS?p'
    'F7hUf_)jP*dKQGh{rbfEqz)I|N+;sU4ij@njuoA=n+!WLJVi*4bCdsO$Y3n--EA_!KE#4*&|PggDn?9Hbmq+PV9uH1m%v%@@F$iV'
    '8>M~+_x@6_hGw$k<L|$i{pQnEZAY;DLrKTt`%Z?^c(l@D^#kGt*sD~%DWJ4qk92Oz+C<a1qL!Be-RImChUGEZO=c+q7R%70@~7>h'
    'W9>hg-WkS-1p`L7uyy1UNjN|e`YDLIr;J7PNemfBtck-7cm*O0ZC#scE+0%TO`|GeS0KvX>~b%*zdlsntT4KMIDHG+aJMbVjF=gQ'
    'v9W@MgPWFt4O#Q;Wg?7ZyqSlW#NRLsa7?+ky#n+B`tK355EBs~pSE00znhhq&uaI8!pqaR*n1^H1@@*JA{_!|Nbp<8*7tFb2maoG'
    'H-NU+>V=-vpGu=3p}FA~V+MicO+U8_k*_4J&Uy)nlK21Bm_({as%_gup1KMBCY&NRH%8l8NAUc52U-fK!={3b1t8{W<SfEJ`uXBk'
    '61((oE4NH(=<&@(lSTvoRp(|+t>8y_%^-0cjgHn7i1s0+8?C$&GQ+Hbsz7ygoo2MNTE_0z&xLt*<n{ZvQiS^(W?1atiUBd``~;N#'
    'hUdr;ne-iOZeHIFJ1=~6D}`Yr3j1^XWZx*u?hMxIaZclOAL*t6kX&5>I}Y0cs5X;xq_obqr@IB$rEKk(!CC&jUvjwK2dIXp`5&7e'
    'KaspZo0=FmU<C?{8Mhl=rJ?VHkN?O1F5Ea9x??muK`@DAP?OB|?2`pbhPNkjLjS=Te}=n*HnM?TrTr(W7Fzwx<!R6aHdY;gy}Dxc'
    'VISkSfK0g5&X1(8GE7B{_<tWYU>7HVVxBsHuKvh=69=pO#PAW|Sov~hV|-`#zOCYkz1b)fJR+ht9v_T)Cjq;c{?JG;(Ngkrfnm0}'
    'vf*M~RGhmU`utO&H)24@Dz!v;`u*{&9Em8Lpxlj6E$1QAU}44ErJ60lw*0Vd{ZC9X+}(gOnT~t5s9fn+V{E_ooBwzOUA&_QC{gm`'
    'H!?~z)+XBg?aU`YuHB0rnViW~xhdt&giYqWcl3~3Z45`rBt7q8?I56F5o;xXo}ExXjuW&s+RbmV>)FMzR+}+old|2194*bt(UDD5'
    '^89VkvZx*dT^U(7a>ol9UZBm$qq_2!*7O-FV&`~qp-xdl6514>wv{L5(BdQf2;Q@FVUe(KDN~yzu<nVnuvJgvG%#VSQF@Alqk%03'
    '^_<>MoMhe2Oi0Q$B4IJlT^R|wzkB5IZHUVdtBwG(aV#`y)N{42tOIjb-`bF{wcUTRa&?s^?DmAK=xx5O41{PwjvOK}AoqJX*jNbO'
    'io+w&F<}~8l#&s{NFFOD++!f7#q+eUfZRqkql>LS`#*qwK&K*I$zqt)HtyB>k6>hVVf%%uZ#NJ|hYUU0n<ym}Ch0`hd15kn%K5oU'
    '1Y$e89W29!+1K;P;$+geOY7!ZO{C?F<*o%{+G_@4)9KvEeEu$&kK|=jF^JCa4CkI2#@sejq=w3~p?DyRy*R7=nTyCZ5hy~>x9iVp'
    'IVg5srs0e9aK)Hi4@2J<EDqLx+ilP|UW*)^3vl?5DSHNuc<Inemc}TkTEmx;kD+n=6^k`bB!zThn6MgcoCS_w`4GAmaj<Lb^Zp*?'
    'ZUM6CqceV;U@xw4u)qiU<ki{9tMAB7e$SH7Wt`H~I22vPw&AUn_>3Z}QHFKEU}K`&&5ZZc&=xYQ=i@6viBe%s&t(T`x~qm1VX71D'
    'UR)ac|4afJpFndibKU;D>bJR|k}x2v*>&~DZ6Cac4Z*TH_w6*eQncHP!&gWAqHWlh+*ysqC0MMsk}V4kH&bBfmZ1@|hzTnER#ivB'
    '0D(sQG^wl<@fKvTIQb!;yeHZ<-eFq^)MC=kIeZdU6vE1ft0`^q=l1H4+(UMTNgJnlVs+XB)4Y^mFhdsc9A~$&r}_uAdiL~Bk}mP9'
    'mQ33!^{}Vg=;6WNgb;?z#>4nC?b-!Q;Fz7P+!3yC_c|btN%+G09<TNMOr~H$A<GMHX!F!HpmkQmSPv=cHMZxJq2Pv}F08@8mny65'
    'v>_(bF>QwWM-B-zu7W`r9CyBaj6#SB?4qwE2l4a-uuVJA=$r3yMT{7x<!B|2ZC-4VL&gQwO?s~_t>N**S-i0&7|z6TP`zpj@YlY7'
    'Ycq?tM}N2SJA4yuPWS?rKJLeASETc5ctE=mxDV}PVt4C>Um@q>9M=mu>6ke+iHZBn@SZK9`_0$juEW><QFneBL#uhq`^(`(p~vlE'
    '0Ys1q7uIZ`)!rxa`xm-Enfbsu>6Y(NHl@jjC}_}!<l9@E2Yj{R#Csg~njrx~NoycDAn4pdD7sumM8VRoW111)KSyNyh}1y*@K-%+'
    'IG8u^9V|j*Qcgk}5X=d<pBE7^s|yV*pXdbmFyRTfY(Bu@PD_G-G3zF!6z@ddeUk@QeBAmvxaq8~Y_}WYV=voogFZ7u1Ianrf)dW('
    '{*zN41)IHFG_0mg4luu@o`awrW{{ZiWkSU(K8y27i^vN8FBVJNS#5AwQZZKw2`i-}W7&ohy@M52V{5p@Yc+WaM7hrK2)sO?DJ{IO'
    'sCMvRJ1X8Nx|htyrTzfqMA0gkCxJ$L(pDF`1{M59H<O5!EgLydA$F?Fh!L+1M;VW_O3PGh>&z)2IDK(Lexie5mC<RX=u8@-_t<mF'
    'oKC-ls|W<ZayB^g|G`M>gT>%jp1vi*LctA^uTfCmRPNlMyiB!Mh8vW8>1LT@EBGtSwM3&?ep#SJCceId_P%bFHY?yO?A&|fdJ^K^'
    '0RL+G=*S2^S;}=6Wu{o)5{?YUB$3(37ktZpsfMR0x<;(JLunDxm~fw&2st74W_V}w;ceVVQI6%iV@{Px!D6EofknShKw|v#@i^T1'
    'isOF1Qu~8JX8k`;ebwGe1}6^i_$Ty>+?j@-K)4k$(DRFoXdoA$<LlSq*8eMxdR8(re8F>w<DD{ufT&%~&z4T-{3_rl?T&)bZ2(iX'
    'Twch|+>vaTC;MhCagTi(GF9^bHP2gxbL;5ns4<%rnGvf`so&oF)`sD%<XE3q<^<=&yOV*_`K6A`4jG-nCXm7W>DZNspOmTAdBBy4'
    'L_B)|vEkKwM#W#y8zU^Tkw0?nGDV2~0?NJ#p97oOgm(Kq0ju6jJy3q3rY%5rpEDm597H;!PD6PSGUD*9pTO9<Lr2su2^z`K$~h=b'
    'CWkEMN2G+Y>=N@?>-fGxLDD+Q!yXm#_#sNqF=wVdJH4Y@6k0{>Gx0~U8HxiDS$x;KW8=Qj<ic4R-Z}A+>wSQ?je>D`P}dRGz6Cdh'
    'Y@_`qc`{D7&Io4MMy-6d`&d8Pd&G){w#v#|ARhR>qRV$FGtTR%FSyPqPEfgG$dtHL?Nfk-$T%^`@UkE7j5Nq7@{#)OtDLN1`kE8<'
    '1?YU%*NthVu*$)s*sD6-3i@pzjmin|S?+E@(K?JOG7SGA`j7SnE-R>a>q}vy2$e@gbD~|p8{m1;5U(Piib~{3fO!EO#OzYGP`rc6'
    'HS^fvE7wR!c2;S)iM;*a5_*z~z>I$msL2#d-4zcfn%ggq+{*~otyC+N4rYZFw>pn6c-$JJ-@3{mjJE-vnBu?)tWlHP9|#Y1EE;X9'
    '=)4_|z-o3W9K=xwK0F<8_8(@xC){JC@JH@eDOg4v@x7R{cbldW+Xbqb7!R4pju&6)_%N1`Klj=IwBjhe7^Mn=w(YTD18FGGAckZ0'
    'QLY1PuyWhY%{gD1NCc#H(Xk1s;QiZh&XLBqPQX!L;8$A`3HhfAp>W&?JeT$&-9SzI5$Go%!p%*EBPPLs`CRw!w0ctb=8?LWeRh*x'
    '=KYDAgGHoK5NS;2*!;A=v}5uX0{%(QEP9->OOve8-MFOufRySpZUkh<=h~9?9_IA-&0gdt6tm!vx^oi5r%j`Rd31k=*HdLQN?^CQ'
    '6dG)jaE?4I4u1V<pYP))AZP*|p!&DvTh)0*u{QcC#OQ;_8VV(g*Na%bVnUqsru*JM7%uBRB5uQ^)D6j5Xv{qaLg{_J*qO*{dk~yl'
    '-8U=d)&YZ^B)@w!{$@Ac3o4@yWV&#MlV<%pg`-eBbBl)gX0+=Lb|b;JI@)k2p7k=#Nj!${0-fs&geGhw2zL#B12xxD!p6_vR?%th'
    '>XQR{^jllgL?!LZ>zo!1W05#X(=AueY|l16d|(OZrry2qJ;dY&kX1P#W4@t^;fyPsJ_-i%!n^$&lNP=GG>&fvf^eB1z9~un2G~ox'
    'I|y7+CZeFNJ5ZVLK~g5JRmJ~Cq&<n)>$sdo^?a&3D6@xHx4~EFJZlGx4+a~!=zD3P6oidJhj>_H8(iyZ!%#=9vNdfMAcZnK`&a*K'
    'k)Sspo(IC5${8y$1$g<cla{~^G@OSF7bl3DINUa6*`F!SdB)jZN=>koBHoiiu@!ICQNSJHUh@R_!tsA-nw{LP{P-G~^|-^Pw}coC'
    'WOgcI<dMMFGP1>O>}weDybH5rN5uiKvig9UUQKVaI~&YuLoYFGbrN1iXntCPM8PTQsXT0MA=OsCnZjtZiEagiZOk~UPgGYnER3Hr'
    'JN^A^_d@^z+5M%yP`>Kxp~wl8$Zi2mKT{M0+GN>6Q3Pvc8-Qb}C2hVG)BG?|vX+K1o(?jg@`$mMJ(LG4BXIRtJByTp)Lt{c^*}KK'
    'D&$yg>34Ax^8=GU%(pdCHU&zH-`0VCu<(aNjAB=WY7IW0#kIt8U@Wd5B>!+#kj;t)<_v!83U=DvnGI665f{TxCHdZzO?e_Vb*#dY'
    'x&&}Kz9IDGJBRq5ixiwdgKy{C<PhBhIq#0v?}3fAJAxd9BWsTX9ec>*TS-Xc&JqqHrZd|b8cEghrC;h0SUVqk#Ys#p5n*VbeJbri'
    'JH+VPU9A-{LnVh>-)EV_b+(SMtZNUA0P(ql?-4myJYT%ufS=x{#vJ)i>{(Uz$jiy!p>NBLQB0<Chyv$D=X*qtty)B?(0cV)6VP}B'
    'nOd?7S~NVA4c^j6Bn2u8&4bDSiqUhI&fuLX`LFgc803)-AKobT8{M2?bVgY9{=1(vr3f+^f{A-%xO0#a$=uG~LHoo?oIl)xtU?5a'
    'oj6<t06wj{M`ey*OqNO7?kaP(v<f*}O}9jOUcN(WOcIZ2%I7Wy{9{;b8OgNc)e0Y%OEE$%paG}4T(M{UE$F#JfS(P?WVm7|*zdQt'
    '^j2Q_-6KkM2{(!1hk><#_Q+_!q4ts4832Imnleq!1OWXQa8s=ypAJ$m@tV5cg_;E&h<5o6>~7-RLnympRW?qyMkSv4Rpb%GOAsb;'
    'jkT7Ss(}@SDMJvNG6wlh9N<t8mbDshTW;_&RQ!jM#Xu{5ZhPO^=MFo?{KaZOqXGGeU>y>Pw~L&NTcn)S$zN$7AEAhJgAeJP1Mzl%'
    'M(FvYKXgb>lrlO@ywzE5OGUXz?rXBfCg?^0BPns??*II`Ov*eHg&uteD6)R+_ELmdAd(dt1d6cH00c9cbQ{bCn_NumbZOp!73kCX'
    'Zl;toi+0p;KoOiAvUN5xeQXB%IHg=dnZEFjt?Qc;9?vg?KgIDN=t<BAoUG~+qj%hV`(p#va5TT|3VM@QiAP`nonr8XXIo19>%4@z'
    'k$@tAT;ik~zk=WB6+L3PH?mxOsDrw|3zQOOe2Me(beAN*yC0cWDJP$?Xi<Q$`Uli}8gV!a^mZ(l<)Z`l5KNt-0}ygv1TJdR0M1Jk'
    '_v(Tn?Lo&czIZ6<$OTh|W~Req`N}tUUgmL&k+#=A#Z?CMF%uNJ#(WPk!(-BnCkbw$TODSlpQA3d<gQb=g<izm8Jq>)6<T=iGoT{n'
    '3i?hs=23Gtj_wU|SB965P<=1<!B!pqwIIHXa<u+Og;=Bi+20HN{pJfvY$nrpYNhrW<4M&GS~g#VSXEH(hnUeu3QSsgW~G8CZ=%+B'
    '{|1U9P|KnVm=7_81!@wkTD}5`d@)UcK<Ta)l_ljsK3~`@9T@T`RoFWG!RIA{GxjCx$t|pD@l?d4daZ%maKu1>D-w}B9pDy$kfV8z'
    'TjrkNAyL$1#t9|*^GH?>ijxW<ATma_*6VaZC*9#oIA%4e@2w}@LrrK0SE(!nTW6yzV~Is)x1%%A!Rf*SUH6_gMI5ux)t>4SE-{U-'
    'FiKIGTVlk*H7noR({hu_pc83CJHl?}_?{aJ=j$10lrL~Cg_0z!XFk|F?JkLx<b{=V;Vse$=2115Rx1khapG+;t86!a(2!Qaex3;6'
    'k<a%B5*O88+1Vw_k{STCnD4!89SjJ?d?K1Tm6YeR8fP-^x?hrN6Mri=0nhw3P2zN@(k%BFczH=k>+j0#|E6fLYieje6_Y)I`#)}}'
    ';H1b_9=ew&_^&A_DR9@2#4|`AL>-9El@<sC57?5j_wVg!D4Y908}=>Tm*{HvRjH_nt)Irhzi{18Kmj{c=>$slK`6=SDY5HUpyP;@'
    'G9()}u}GopWC;r(!HAn_&hBRZQ>^jXRSaLLbRGWPU`0zl8Fs#AEFJv|cJcw5%H?Dh>>Ro_nY|W-P2R7;irBc}H5hQ3GIm0u(!HR3'
    'a_A;A6?}59jiFBPh2+@6gjZ9dqL+}u9IIF2uoVLIDi!@4po&k;;kmEnZ2AlKtyUo0-+jzobu(G5Niur$uje<9%_A5|ucJJoi`~7g'
    '!xCrh{*H(YCPz<wPBm*B=!2}WX?`#-6Tq6$)mR?WM~nZP?#^ly-$4L`1X|MIw}t#UZskR~lYtLUg_uW$4Jx$~arcy%6^-uPWD?v>'
    'X&4-48JoEs%8G80dnFUds=4QRi*<<LZZ9fPaCehe3>$oA{a(1<9}k=4aX#_e)7o0KywlDg$|Ra@r5RR)DCQH^oID7P8ORqH-!CxZ'
    '%TXUtO&0p()ZwAeX3*S^Z3tDR;PaBVaOWT&0q}qxb?cH8u64_ZA`|@9)m*0e?_0h3L@2<YxrZ{;RJTT53^^xxQtjCCfcO4*=&>|Y'
    'V=;WYg-K}SWqbY-n|XSR{&ZF{IXZn1SwqY*{*Ny*iWe|IHg3Y(O={{3G7<OGO|RmEdMG4(;hp>!n^9E28N(oDCP3prPCq~PY_jhy'
    'P7xWs9E8B2Ndls{a5btDR6-}msC}$4(kGT6Ih7NYpu~c(H_)n8I-@8PR{gy*@KUk~y5)$|jn>fc`CLD&vN@To{5)j`uwUcvP;0X_'
    '#$y7LGMD|9gFigOb)$rwNw1zAa}*F!f~<fJmh_2RKB+ZN)LlpImWm|7tkdRNo=Wfw-@#5sQ-i=<8Ma8_Hb2{X{Q!Yp3c%&sV0S}w'
    '5#mPMj>h-py#LB0>NFBt`iwViA&9g7jFzzSz)LM}(or3`;%t1!oM31su5^_%-C~ds&V*GPLDBBTf3i4;`lX=mZYa*tNtsU&!%Qh{'
    ';Z#h0bo5of(j}71P#%qTQ;cN)Jh<!e@3K&Zho}SW7P`_C@TmQ0@MmvgxnTVjZkRl>*V0ek7ypxgeJ+&tUgcH`fzg%6mwJb+DMTR!'
    'g>D$94uglXV-eUKNWs%3C+jWi;g~OE`ZNb(+aEH)wV(1BoHK3K2ak6{r&Oo!l%g52$4UwgaiJ1Rn;B(Qf!Wxc(9Tl>ynHRBbgy|('
    'mMJ%3d<AZO)lbCf^_czA*<y24?v#PPK?jB}2@*X3)O4g1pm-czmxR_R(iNe7I$EI6SBL#sJiwYcb{$}=)(DEQ3yj8e@{$3|KCo)5'
    'RtzB4H~Os<M<&Wdt^)6e!c%SgZ2V74FJ}PfAooLm$z^`Y|Az}v)tZZX=y{T5?w`a1#n5ZvWW(<^u8Qpf43Hd2%cg2t!kQe%2u@>E'
    'w$Jcw`^8gdK8r2=kI@S#GD*0$BlTd<FLLU#hE2JMYLljXAR$0AoT2EyYH8tm4Bdb$5_ZQ~OTXN&<Ze{}KKC-ra5ipGQKMAM%CGlV'
    'wWhWH{@MA=9E+TsZyBkN+&0iN5J*H1<)pH$Q4-JV{yO}6>3bNN$#75wiI^Bied1qu&E1o(Ub-$m7hmO_@CkpKjZbb|>IgNEta4l4'
    'Ys=3Qq9F{kXcWYQGhVh}9i?5pWZp?XeSzLJAx@z=)8S}=m%7H_`|_-UnZKU620flm^2lMv6@8r`7^qxk{87mo?6n#%?9A=YP+glA'
    'dN5{zmYu-ftvZZ;DWi%=1r9g)2x;(P11{skmp9ALgvX?*V<V~eRpIhJ^J$Z)%w)$1+hab*Jc&~d?&2C3*h%;$zGj_zsL_5QUXg^@'
    'B4e0t>Kx7dXjzf0TaKa$TJ4QQ#8?y^gg7LwZP}6Ofb_?i!%-fV*Sxg>p4YkYlVr*=0O8AQ^E-}b2f+#boTFSk0{G=*pnkwe8MNzF'
    'Txktm{owW^shoc#N1I8@@nCyqRPacD(A}|d&YwzbYaD8(KO$eIMA$MUfRNR)me4uJp`OW`*kRxey#6<`3i_bi;X+wwR$$^he|>tj'
    'Ni!8!8)S5R{Sz6#dg^PH-G9Jih@K*qS!j&3wWOTO^g2~2aUaw~gx)|5W-GM#k3X7|(1dr2fDyX59!7YXmnT&tmT$hF!;TkH5{OqV'
    '>d68l8$5$V#GWs2R?G-APwo<_yEEREkd@)-;e}Eo<fQ#HvMbLT$CRU}DvxwyHm2*5Ii+>7&3?<3igTCO$Jmb)3??<yT1IPv<+3Wk'
    'lKjj7Fjww*;Cm&p{l>)avLTkJR}tl1c^4PNOte3ji~-Xqv9zzx7M?qkZJJUn-sWPueV?$}ucG=87ckC`A-UZF!$Rxs_G4WF?u*?I'
    '+jJV=k+e-%+)p7r*k3cf|3TUTIZTfvd0_;TcfT<jdlxNK8HuTFK6<wBwtb-M{!B2<!}<xZ%gZ5ML%Yv39*$QKVsou{x4ytG5TyXS'
    '*)$*iAcat=OcX{C;=suKHwJ(8&GF=08cf^Pr!dEb`MJ;~mXASRXQQWN>9R#bOkBBIL0vHsl8AZ~!%ucTwA$w#ymFthJ7-B$1Yy>j'
    '%tpai?TVnOP6<euDJE3Hd8R-ed_hB08H1(sP@J;`-`+TpY(R}v;vRt}8h;?XmtoHTLbi@=Jz+YMr)}gVR}9aBjx`k!jW8tx4Q{|V'
    'rQ+!$0h>6CUr5+GIlO7GliEmN(=)<clR1&Lx+Tw7gqVeT_LDzNQTF}y7NBOHaSnlZE|%RNi{&^KR|kkb_?v<Y0B<>av5DE9&qlK|'
    'pwqj~MYB4IAOb1u^vY|Tg{}BO6s?CW-uut6`;SV!+Wl-7JWOGY<+;Q5uPZaYpV`x37kcE|h?(|qv+rq)<>KPYgHkclh5w-iK@z8Y'
    'U!O1b>N)}lMZm*=Qj5C5VNZ=OaVoS1Oa{rXBIAmH4u~j@o)&5q%!C1UUmN0ha&HG~2YOU6!)Ju8P!|@e9oH~@jG7-NXP}Z$Z9DA?'
    'A^V6|!+Ju#X1~^0h@I`Jv97neFxUauf&Ex(3wCAKfCA2>hP8c^--k0YGJ{TF^Zo|~drKrsDe+H!A5xmGTu1as@*xnVL$ZqZ!uZe%'
    '3t`U!hEL^>1!nk?oxI_?wu(4zHL5dfCgO*?jzEr#(r<SUjox>iArQO_BBi>)SFT*9>0A3kOhkay8P)q-lnZzv58w`Sh}+Je46o1I'
    'Gc7k^cJ1i?`cgfnh$O`8q{3$L9$1{eY#~1-GVz^5n4})%?5Fb5^M8v~;LN-za$kwV)fc`_&g(uI0pTHUa+m<IwG*SyCa8?}oQVyT'
    '<2^i-Zgjt0q{jNOeqe6I6KyR|XM5`h#h%W3N{Q)GmxnD=Cq>P4%Pum)Xl>m~bR2Dltel{0*$f+7khRSPf+{*a%lq1n*RgpoCAo?)'
    '9r<O2bg?pP^f|Kran{W{94_W1NJd46dEin@0<YpEd|j)^cHgTTr^^gbI-j-7_}a%P3LeMM%~Oh%vUS&pM^Oz*Jw!IUgZ`pdbYh!q'
    'N)}pA(6&U6#bymhA;ID9Fyvl2`{TY1N~+V2YLDG3^$EsZ*^7a<H$INU2IY3rPC9YICdIwf1HAa9%sK5>pY@4EnN?aZv8?3>ymKuC'
    'u|&SHUig><e!2-m3{SxaBH(c>hmq52vC2J%AIHq=rI?W6<AJJ4i8A*B(NpFnQi9g<$<>g}?_4aWRCtBNnBflPM@8ARhAHiLrN1eV'
    'CY;pQ>pu)K(sg6&!|9I9W7mF%QGC6Y>0y#g=3}<q{C2^SWM-?OS{%2JDTVGmPc2dh&R#$QHk@y);>1~pg$a@Ao*E_*Q|+(BpdAH)'
    '9naA>{=YsM^}57f7o&|?1FcxlV9wn%+H$N_PV4NBBB&H>*_tlFFbZ;M9r&R~DCc21cT49ovhQ|^44&N|jBpt{=3a{8JET#288pyC'
    '3W(1yuPy{*L5+anYLM>wGS1QO)_zfoJC;t=fc8=`F^GkOKT)lc?nf;rhWjx@Za~$&LS3vPL4EK%0m}wiakU^=LA!M3-lovO8%ah>'
    'g?JK9x-rFcM2Ff5F+R`iA?6YgfbU1rB$e-&rA$mi%Wg8a5F3y~rIYC+RaN=ZEG(FJh4E-=5wYXW=U;P|(8FtH0}M<-s2rE$*hUky'
    'zW_&5N+T$I8wqF-__&7ZUcEZ(qWs$RPe~5CBxVMhxc;@pW8P5%MucrDb>s_r8LBuHU;HU%tT&r40@Dw}?CsqjNJw9YBlJtnQ8~R|'
    'T|;KWW+|4=s5HGQhO>O&AQLgB*bT(evW~GfPi`6iKmrE15J#isMe9Z1mlD4T%s=29TxX&v|9i)5dlm(<)oGQ!JflHhhaK9SS>n4_'
    'D?NT2NbMf&iCcd{{!K$jYG`(BJhC_W1ICU7mXQdR&VjiV=~AI4Q~c?x1R79ix_#O(3a%)&qq>jhuam>2FXn9uXH&5C*80Cn;6wyD'
    '+cSPAGMq|N0Ol&arb;aSmbkQo_0vDSnlK>U_sIK0d0Ae$s<)sRf$$CSQg&O<uuL;N=`m>xbDSg&JYWGM93!^rM)hrS)C6v~mF>{7'
    'Xh4=ts{|Ch2yZotT-)(?C)f)Wr?<o9@=Njo-4*R1vDQR}DgusWdrdd$%yq@$<Ag2y#egGP%M*EcJxbNR?do9rl(YSpeTiQbqc~#M'
    '3b}*TD>M*nadkDU51aEGz8I9+IN*417Ak$U*J);U?88Dch38|$63Xsc-8PJDj!MfhhEm!?lbupyrAC6!2TStL5G}f!$ynr-8S9GI'
    'dd-g1jr9X|3wYdrC;$>wiQQ7JyYw$5V{9<no!)liuIx;s)tVn$LFC%L!p&iET)Kb`>>~q`BN>;w6NY=bUlZ>)@r}V2>{qT_7jXP2'
    '6K0eUydqFxt~|uaJium<YRk67A`6oq%4vimzp9i?eE2H#Zl5XAHwFKw(2xtnPb3V#wz6h!Z_uM-uJDe*VH+p7m(m*cNADs75o+gY'
    'xXgs|Pe)Wh^#vPAwn>uywqCWA8CNL0_{1k;d*5ZV3Jdk)f?Y^MrLGYMBhH=Y3G+<fDQTx>OzBlIJ|Nm(kS8V;g?07Yr8_&bTN!hP'
    '8wOhw@UD@?-|^OPwlu?2_j1P8qo;SryPsFOOQBB~`1<+!`?f>$op%n+vCq_FNV8JIa{FLTntn})X)?R3`1`kA5)D}{<P?T76}2z>'
    'lWn}DSdd{4580FJf#AuqRhb|8o3*&MabFkvLkce=a+xh;#CpB@^}n9(-qb$<y=gA64Nq@70IT(UlZZU_0i>Z$vzu>VoaGmQsu=@D'
    '9=DB6gswa;Dh?fsxZ<@B{OW6W(c5i|iQ4C@2k5yGj}toibn7Gwx?UDnr9ZIW`fDM4vVF6+>t>(pG-8%Efv=IKMuZtXf>Lpauvq+#'
    'F^(R*QVW-Qrj*aC#9EB18;6QkN*kqtz&`8N4(C=vw$I!Xyd+mT&u^)=;pT|BEUtkHADH9m*euich2D@V9Qs5-_(yacsQsl&*%&O_'
    '59IjQ^58H#yD=EB7=Zs(PNPg$nj~Y$u&z%2&7&h&<hF4|r`1<ok`pVcrjx~deMOy}*e^3-0lCX;?I5cJxmI_*L+@_wm&tqShS2Jv'
    '5At64vO&Wg+e4)1)qqmHZtqkBkoV-^o0wr7Y;@J1#PPDljc2T1@AD_?p2PpUr!dXekH73D<E%$`v<7r(-$GBeE_bsO8iTT^^@fWc'
    'as@E(a(zc3oiC9Iyc5NPC`2yvI3D;++6kZg<Wl%HuH|Xm0f}MB7{{2Hpt6Nth%<Yc5s_W-GO;?&kc+O^1|8%QQjHx5f|T}!RV6b?'
    '3mtp5)WOJDr>OTUV(I^ce4uw<U|R35Ub4SZILOi#82LP*7oxi_5IX@j)jvP{t3hA9K)5UNFhjH5q!N{n>aj*p37qau2?Zf=D3c#@'
    'Y>N5a0b{krXzv3armygY;c9>%st9h@)Gzkdr9mrnFF`_vT6B(#GWju-sTr`f(x4){2XGehGJ_jugR#kI&Cj~$RMHWBqo^3vQ5Bs{'
    '40cmTBZ|Mwv8ET~Xi3EI)!B%{Sur-to1%ZiwZbVf&AS|un%#A+j_!DgYGXM9IY_~?gBtWwd-^qMS8{M1boPu|mft1ihhB~{D|IKC'
    '62C+6t}L!ITzGYhHW(rgQ*~6hmLZ%g5n8A_*hJ-a0#ZWKbFbMz%<y+bsVjl@zgJ>bRmNVns_STsl(q2@UlNdM?W#}psEzYV^(t-k'
    '`G`>)<lJF&jl$vWHTB=B$|8Wn9crtzLW`O&^&~z~{iye{VgiL_V5<5z-f@jJzIObZ1Wf4znK^evx(pJQj`_lwl{M392tq3H<C5XR'
    'Q#>5ru}wzbDN464cLrfQ6#DY06fa4d8aXo;9HWR7;icfmmt&HLvA@SngZg}svMwCsSTN%Sr^NPTEn(=@#<Q22^WrVa%APRzjK%{f'
    'QQ_?=uL_Ji;<&*3mk{$zH(BCDfCe4oeJC`*i)P4AOGw~RRZ4H1yIMF&?EBH|Cp->m&CZ1XuPFTa0@?ry@aPg#BKJLBs~p1a1ixO1'
    'd8s6FC@2Gi_oP{GtX4EBIkrM$AG;Fr^1O)0zw{V*b>Fs+=xRZGgxeNU6z0BG+%4xSTGUtCl_dqH)5~hgQs8`i2^pH#SS1jG60@A{'
    ')k{C_K0a#;Tea?VA`B)p$%}w^hNGHP-xv<4PR<6TN9HUaAj)3>P^nc{+2j_+`U5VQwT0gO{`N=)soxxO{3*3fWV+-YB8-*}H3h(2'
    'JSK-i@-LkXrFGsz28~CE8W80kCySx4Zd2*|j+d6`*g}mB_*FY8qyZ;NuhFPc&;bGIo)-jDc*m3^uGLoA&Z{q1jydy`Q@}U@$4jg5'
    'vg<<E8+!0$()Qo{p{;|@Nq%_r)}~C_O@cmn;NT^Wp*D$1fj5g6{8K0DJC|3|fe1D-_z##bZ74?s6ME#=u#mWg5l-l_#{je5B)Sty'
    '#gCMunT6o(w@)*4rVlRk#CP7H=2HZJ7{AI{ChQBDCXg-1svM;pwT(I_Mka-T{htHh(;;nL7{!2!$ZE_AmzEo1%=-@W=K;A-<>e&A'
    'bcn&D)S$se@Qigb^CTETjdkoA98haR2lcUGb5x#FWgdn$E>0O@oZ98T=UJ1B{4L)g3$`lo&&c(DXJce%1VdG_>Df&kV;u4gj~e)#'
    'y20dCJ?1lU%P`!`?!U0n$)~e++5gXC&)_*FDC3-?8J_uif)2-9@J5)VYu^#l{@abv`W=VOgEsY^59FSW2z3j^QQ$-dFxZ1axy)Cc'
    'i$n_Cd9O|bs~F)f6Z6@&JIN)`4=>X+QHMKO#qgaf_!J#}cgIK)2tQ!Qy_kdH#K5z;n1kUO>Wij73wD>tE(0s%P<>JL3f{t|t!Rd>'
    'BHEE$n@4Y1KuCR4nmiB8xU;}gJGaJ+&}uI_^`kO>%~}A0qFyV)MV{#KC<F}>ZQZOd(27N}vS?aXO;ftjZ+)=MCA)7Gq)=^w;Bynm'
    'V>cKvJfmgv2N}gfZn&u@{+Ww*(_rCiKA@yGl+YYwBP^b)54B0F2w&ySB~NAr8tn?3zDdys%kiS=Qmsk5Btqe8EJlG`Ml|2t+bm&q'
    'mzcR0R;lEQnIQ3LH~KBM2Q0vps7pK?@+d+I^!j{#kdPU4($BuojBu*q<-2dr>Ne#oHQ4uTBPLMo9gJqHw_;I9_9(xUn*&6DLmdtO'
    'ShgAk{+5ZA7W<t|d6ve3Gq}<(kNW36gJ{()P$-w8*|tMg)<!*ul#d(o0*8?sjePME`d9+kx?Vm1oMJ;X2iuk2Y#I^QCtML=|17M1'
    'cX$_*l(KW#nemLAa0{7*1q{$qPDnNT@a|E{WAXC~L%O48{b!TM8;(EaV7z;6YKH93grYjdldw;0ETjWs^%h{jQ|`em<iBS8)sk@U'
    'y%o(3(5Da`7Q?EL0WTWBfKg*>t=rK^Zxf8(9>Ta+C7^pCKqqPe<zO`@^3)l`%Dgua07Z9GLPR%WI#!v8{M0I8nY=1C7iEC^u3S#U'
    'qaMzyFvOhW(UtET_CB1%uf|;>U^Jr;>~p*`rj*lS#WdU#MdbC64|{Q&>KYc8hBBm@)=;Bt0!g(DI;9Z&-i1)7q+<+r4x=Yh8<s0h'
    '&h%265i(oOg`uBC)S+ddMIihjfv~NzwMi;zB{8N4jVTr~?T9_kSPF6j|M&ASrugM*?4haRE*zZfp-S2k%Sgv+jvdk1L)ZINFupCV'
    'a}g(N{7~5<!XUjjF|4?HN5Ff&^r?sI+_Lw58~fnZ>i`l+@0)ZzR+9jjVF+A-JfQ!CXXfBMY-R0zz*OXBALlNzh^qj<@>PJL^sqbp'
    'xbe`SeG0BmlgxwvZ<xWz*0r}OrXEGD@O?^CC!``{bbGe}CQAkKP|oT^;dnX55zc|uo(jN^t&II{w#FkJWxQC=;e2LPFzBToO57K='
    '651t2ejK6uvzvLzw$8Z*HbmNb!MD$2x9h#u2_az%6BpRzPMKkHZKYFPWC?H;EjdymHzhO@5DIhq^qvsB5_S~I(hEeSLV8gcYTPn}'
    'aYb4DxcLGa&72oyI26d7#7^B@@zZF&^DgPGz%8r0jz=AJ{{1axzvn>SP5(DFXzUD#L23o}NC{urhW|n}T5Xi0W<WAMtE|l8^Rqqq'
    'wzd&glp+BjNwhM@f7OCBDybRfGL9VG${NA^nbI1^-F6E_@}=cA_W)blaHQ^#&F@j<AEri@_#;$3syz!ZtLvvn`6bJA)e@!uCrY$h'
    'Plxw@-D(ZE;0E^gnE$`T0D!0TNU^bw?mqgyc#-No!P$`S128U_*hTeBPf<JMH|b7RpN#8)S;6r(A9pPDS1f@E>@~utg9PbV-`gp2'
    'wr(0G#)^JL&&%)RCfG!zr~xVGw=dc0!Ua=>)iFiX4KUBmwD>TvnV0n+>?_k5QpS)O9|$y*KIes42{ec~zRZN#pw6cl^SYp4W_yns'
    'WGjDyXzo_TSvB7)(jzAoML3_wQM(PUJ%~a*H<<}*OgagLxjIJ$_&ewm39Q%NK_f;!I1D$O4>(j8&weYVIr{}q&Bc6NgNN=6>7u_s'
    '-lVSj1sxoOhf1b1C&BuiU$VA1l7YPTfjH!MyQ}+8Vy}VSaK~sQeCxAGVna!cc<{Jxb-&v>5ay=fK{sAm=a02rv?HV>lI>pM4$DHG'
    'q7vC3#uJswC<m2q8u5vWze*)~Izc$mAKaw!kO0xBuF%vdDr|_Xqg1Va{n+Y8Z%@A0<}pkUPP@wnhN@9~$&9Dovlr!N8E-#US5|+D'
    'K?-k`67TE6=hibwESpip!d(Zm^y5#nx%?v^O7mbNpD~XCTaw$kfq#LA)La2aWZR<(NhYBi=(?j%{HS4D+vKIeWuR!6MyraDXSCp;'
    'i-42xC&k+YlOuWAg^gTMJrEt|_@6i|fWAXkudR`o@QDB*#Ir{srXpGh7uI%!iu8;z{G_WF2JEqHce<JeRE0~j14gN4Wcg3nH|Z;R'
    'sNRhQ`|+k}VTanws6yD^%3&Od0lX+Iw=mX|DB(b-$!j?3wp)Ecu<We@+8w1M%=wzn#f||4a=t&PS-upPNZJ?}NcCnEf&i<os{Wc`'
    'h?MObN-$7^WDMd$;Es~#Kv^gpYvTF=zJ(vjB*l-C!UHRKd#Q2&{yV$x{w#u<MO%|8lcg-mn!q~3-ko+brE7<0kyr$$IUC3cQHG;f'
    '_Sjm3jy`V;PpfiUCoTO4jx;N#J5)vGf(-)pUGI{muzc{(1f0_?q>7G=L6F3c_|+qb^4V^X2-Bl=49wk4Qg?k|JF$`h^~53;PzyPw'
    'onT4EiJS|i?o^p91rFPaT>fW}kRfDG(M_odWxkgxV2pu4&6RYPRX}V#F6BbHY1OIVF(hh9uE-e6G?E!Y_Hg{3`!td2S>^9L3QLB-'
    'TvVNRAhr(r=%+XChM{1CJhZ#x#qH{UuTpc*R9dMb*+7T}NfzHhwOc~DR0zzKd&?ZQ>Ur(`w!3snqWL^;r@r5w#d5`My-O#E=H(}^'
    'K-F-^tx<k|t=X5Sg>`%Bq6<ze1rBHc)v-G7mMfKk?Lp4t)03_^iez$v#24jN$o7>WUmeIQ_v=2W+<WQMa!xG{xzlGV@OQ)UO*EaP'
    '(9-{!9@*C@yY=;V-x^8mJqmQoo3ec%hF-h+YyP2)g(~JRcphmLHyhVNvQovK+u*e5b;B`6BBEg`7ob{4U@>GvK$;^k8Z1o>gFF*$'
    '(trtTz8~|b0!5sqp@|{gG5vE|bzD-n6+inPXdDv3aqA95r$FYc6)Pq4TmR+Z&_?Mc#IN`^1TiJ?(H?d30n6wsMsc$jNr4Wvfi_EJ'
    '_1v|-ni`%kC8kfJvuM8f;u<mDEOlALruh|~JTLpKqV*`Gm*P*mj;o`fv~ab*BQ`RfVWRcW22H5IqN%>Qj%&U{n+aYA@AYK|qKv^d'
    '!wY-?$QG8=;D>VQrI|qRe;nmXY=LUB^^SF;f`?(VUN@oy#_yoNvUs<|_N}xoF%6x*_0*5}-DzVQ_Q&=pOY6r*Z|qvVmbvP7DzJj1'
    'Xg<&wi5P-flQ>9J6i-Lo;?Z{O{t~+8qm?`?rhY>a88Lfj(WLhXx-oew7w~N2o}|iF_q%VS$tET5-KygQQ-maZoSC&=5SozLFL3e`'
    '<^0&=KM;>G8o!h1E)d%K6s(_IQ3x>rq>-J_JWyF%GpgJl``=-JLDXdl*rvhplR*giJB@0|SEVkhefRR`p4(1g-OP1R<I^v>+5Y^9'
    ')bn#gxcf~2ufrLUF`@5eGT+_Uz2074Zi?_wxfQ1=8Yc`dNy|nfBfzYPHDeuu=<`_e=B2#~<M5+O%+Jb~aZY7|8`!<}6@!2zWoP{&'
    '5oMor4fltxDFgn}pg6_XoGhYa)6MQQ`{`Ode>7Y>tuW`53y#v6w>+gNKd@iG;JEU{Ds`Cl^6_qn87Ta=MTi5DFkX|jNg0sbqv^|3'
    'X)}k3?{){U5<8J*DKfrW>c9lxJ#wN%)WWGR`4ODI1qRQ->UJ<(b&6Y(DKafKm+G0moLY4-a&MJ|HJb7f8uh_Xi(UVao5CWU%*1>)'
    'etcXpC}xU`TB;4B0cODC%(UM={_rW1<f*{qr)(@=ZY%3@o_nzuL>RAaSSX+-vs5JseZ(p_Cb7#7Q}l+ML0V6R08#WwJl^4stOyfF'
    'y=7fJVLg{yJ-us{udoYKbB=^PB?OWkILPD$IH=~3dsP6ZoYjF_i>m}oZopSxW{O+OWUFHq)jdyOBaEElmY36jM5r0f$wa6P5STW%'
    'Y1devjcXq%nr4z`_^H1jYU$ECn>1c}_=z&tagA3SGPe`9%jSqr4;@poM%96K!V%uXTQTNN(z^#9T&`bHijMGq>J$#ZtBhV#2}4Kb'
    '+=!hKdJqD-NaJF7<|FVlf#ott${k}+VR-Y|h#fjg3SM4AJh_WdWc&#}X2@G63*W}B1c4KToj101Zo0`g7yWv~Cs@=uwI|gQ>V9Y-'
    '5APLdKje=C&NK5#<C{MmmI%y&>%+?8iYN{DMDBIBAZSOBA7foQS6={Jf^6P^?_rVR0`m598yp03)o?rhxj>p*vRjx{O{gFmOp{Bz'
    '<BYn+_}B6!=GuDfDsC_JkD5KDHo+|+Pxbpd<x-*>nw-!9L3UI=<^O+rOtQ)%U)hV@{lTJ5`ynY<IEaYxz;l;A&Z9}t>It@nSsTwN'
    'qFfG=zcQR)iXo{~f`9s3Umw^9>rDV0!eYzt_&dYXQky>W<e^l9>}{Dx)#9Wu#7s`G;G&}yYlj+SMRIh^y@HMnTB!q!Q|#*w&XYJf'
    'Fwa8#C&$j!3n9r5`%d;+g%B1ho<0<Mn_0sj0^?UaBjKySEJpn23CFJ^3s)7@#d}Zt7P0|THZanC-7qPhUfJ*V-sSL@9@5*{x8Eeu'
    'x|BphBmC~<;J1B}!WgdS=)l|PN{tnDRu7l-oBF9137AEdR8z)}XMWxeQ<2}yB@mWbhZ7>^>s$P!RznIRd4Lh9!04ROB#VTctJ0oS'
    'nCo*e(CdWs)Yy5UrA%|S5{8#7-is7<;6+N*u|aeFuRg|6PLlzah@Lb?wU`6yYvtN)*Q1s^lAAe<oV^-!xD|+3qd$4!J!Fw1X16k*'
    ';}~~eF_PznX4&L#7YGT-`R@fIyRvb~L&(MgQr4=4si~1cB%4DUhL4*p8q^X>EqcY~0$i=JXGlyP_fAB|DbcK27uZgV8<j!O3jH>p'
    '2(If!jfrp*6)o=76WD!<;L{gRDb!NWf4o|K%8b8>=ySWsDSTJMHHd-8%RzWk;#9=g4*Z5(&El#jpY^zpsty%bJ4}~*Vvt^cw>8}0'
    'zNzcH5@@|zq20@U?XKYh&zxO}48cI%)Y>K*r?TG6K?%`mL^EXuE@@2<G}CsqoFCSo??RK!_9xjpq=0I6(#}k<*r53NEC2)WJWcAA'
    'E`s*aIbz0oOP(4$snIQNJK?@N=8=!&6@(Q@;ajlw0fYsq&gDTnfE?jHttQ8ZS|MB14FG%dBo5|W!~D?W<G|pP0(&*g3V>>49J>WN'
    'zyFDG>E3eDq~(c1=eFaYs{IqOwnsKu=t9L6<{-9@qZjEjJ5NwRqPuJSRR?zm&4zEo7a|$Wa708=7BZIcx5Z-A`#WCMCu4J-P0nlX'
    'jtm=<GTSj~9FDqq;~njclk{i;ve2!7z~;b0*Lf+;asQ3T(IY`a?HZj7bU)VI8<S}KIO5343x3kaFs8B*y&N&0x?#6+CTgpbXVgOx'
    'hVF2zT2K7B;A=0!hr1EwUQ;O4ovgH#nS7#(2GE$CCt%2K>}GtwN@4ALHvzWPR66RCIC9)P#nQIF-D7a?9hZ&&A8)`XRIsG+QHKF{'
    'Mk)7bw^EAAyZ`Fmi4NW&A`Sz4s;STZ=RiLn3owJp+%Sqy-AJHr^R3aUe@%@|yNh&MhJt8%|5b~CRR}2{TsU0Heu|!=TB8<a0IS$V'
    '%E#b`OTk#f@r@A5DaxoWr#c_`W=eMZHu#-Eh>IbhrWvLO38|?w<-QNXk<P@_0<B+gry05Bgj@3Dg=nZ{0Ayzu5`&6Q6cy~je97pj'
    'F)1#;5NeZxGvSc{1fJ8rUDfBaC=k}Ix~Xz{v(rmWYFPy7n0w%kAml=rQ|S-13gZ?Ow9H+hocA?knHR%vv{7|e@}0u#^KN@H7V50Q'
    'x#mVvG@xvRyrXEW`&$XwFRyvxkTcpr?kCD8b$<3raYhs31?7$B0}*v97>W;^uku>lApAN2L!IamwVZL0AZj(2!4_^oE5OwWHoVoH'
    '@@98@$qz}-J=`CaleR>w_0!PefPaKBI4@15rg#LCfjGx-&;%IRDj?r*>{(YKu7{W_8Z)k-w2#dU=#mIUP43mYxYPC}1le!4y5MVS'
    'BF_3=*KK=Y%b$A;VvBR>z<v*&2+%ViE#2=G<*2T>FKqy<qn4+yt_9uWkX--2Y-<TlicyHfi+!M;6z*TbWAY#-VxTOjIbv|d+zjk$'
    '#&s6X=8|dy!8kr`jW%&CCe|uQ*;9qgTYpWvzIA&ppRGd3%2*a0;HD{wd<5>sEDj+bVZ2P?;2H4<%!OJ(CARw}#!n&so)0{fqYGJL'
    'g8tdn{Id6JknCH92*z9ak2Bnrg%crc6G|FV-k#y4R3aQ^^<S0UH+0m|a~`=@jF}YdLfYRQKT?Nl%7Zu!KhD#><+j17^~5Fc=SmL+'
    'Ccq#nt@Cb;SN~~*-59wlIg;#OZs9XnxHXg6X|l*Z?ddwjOSJ*mQ_c{AF76+ZMh!QS2McO;8ut>8!MQVM2aiyiiSI-d@?pxd1Rc(C'
    '$F7v)nEOmXrs;g9Q3^4I$xN}@%*Ad(!@kl7&Zv2+sjhpz?Sfkd&7}_%3G0|?>N6mw(`9lQwtQKB=chYrkH#u%#Z0ya=20bY=|iph'
    'Q_)6cKh26nl@SHWg1Q$9M!C>mGT7_G;gIz>VNi2rGY-3icR12aV23{tk4!n|R?ChXJ)$FyqpmVue`h4FP`h%NC<pLDeqIH9t9D3-'
    ';?>@ZdAoryCzSf`CIxT_glQZ$6%~Jl1h1SqKJ8aYu1u9>EH+@r`F}zQyLG)e)&w7?i~%)p6I9zYiB2KwhfRqJpPIR`YVBK-$Ej^P'
    'IAVue_w<kBBxrk~bmh9dvlKXs`r|d#UrAnq<e8apTU=e<&aKyl^?GWiJtDfojkT5fK!1lZAIW*FegICOAd;g4hBY3;`=BV9RL2`~'
    'kcSGIUI?a;PQEISN8TK;nga=nA@~h?oQ5(rW?Oc8UQa6lm5mlF5zzZV^Dn*_qfW3d4iVrl6$t-Axn};f)XN=9Wu5t{wcZ8Y4@@Ix'
    '21QA8@Ia|bycB@}rU5S~{@(oLCNl5Rf<2KJ&w?&8{D1<Z-tyS+8yCwxF}$a9Zul8f5;~RUxkB{x3arDbxam>E+yL<*ga@3l-Rkl{'
    'U$;OGEr9rsJ-d4LZPhmfb%)QUKfR~uqvU{S&|hL$v9gI)@x%?|2TC)tnsal%cy`xj*z}7!(43hq)3F^Syl>^Y=c|zm>^xtq1yaC{'
    ')}_0uAEEHf%K3?bCsocfitoS_)QI)qd@dh>>AM`z6#q;4lSRa-KUqe}TlAI>6sW27Rgc`IrKu4i<DdE`5Uydr73pl=DU0u6R<7!2'
    'nl(LNM_JG_pigYpeO=HJD?ogVk_!hXe;OGLg;&HmYRsim9K01ApAE0@xoyR*YGui0<^o&|Qb-r@Vvt8Eo9#|Y8?j`$&Q?2tU*x7r'
    'eul&mJngLhu#WV-o`$@{QIvhsnmbH3qDXY4WTLD-@-l241bWu#@Bxq42v}9i?P?DL-$OY(f}AlosB=jkDUr8z(>Dh0P4Yak=KO^$'
    'C9)*KmOGaSH_M5P&e)My!h+W!QPMHB@=!Lq;~%kJy<bk9bps#P+I+Ha{0<3O<7-+yvK`^t`#yWeira1+wv@WR`g*hbcI91{ach4|'
    '3xpS_ar^8M^~?noV&J7knCnR)ekor0K`AWgx<V%g``_=6y3Dh)oabf7?2{<P$kGUnEs`+IS}j_ojqdNdMye%Ds>s0PUj+3ixnKb)'
    'Tq2H~A-%5Q_KQqO)2(RDTWfFnK9SB|2mNcApT-qO>$3EfuuiS^lC_Qu^_)$#-6%e!{6p3D`oH43d)CVE1DmRtwI66nET=*_LmKT5'
    'RU+@3aji>Kab6C|fY6H`eSdv7{xIG+mt8C8F#~QiPdnjydUQ9ip<D~oz7&zh4`9*<AS|Lx4jogOEy{tp-8oX^c+wzXSYXzTI;llA'
    '1N@foyp)f&D>lF8vv9Gu-?_BTJj}trQF2bP6|HGA`c7-wqLmdZ#M!FCed)7F<Q9K%WuZJJs3p<&<ah+{wyS0r;9Yeot%Dv}-y(#D'
    '4Hr|3HmWq@jAnjEn05n4E<<taOnL`tE>{Ys7&-{uk?VRNFgApo5k~ntz8u4}+)vy%!(tN2ngU}ufam~)Y{)BImkM%`0bf3Xo{i|0'
    '@%atFiwJBB(?-Cf?pK@BQ_QT&lk>5U?pdxj9FE)F(fy}$EyC*>q0zK^GyrO`CcT2H9|AIBy^Jhj3fQkMpHK>hZCoc-+PCj!hg`ok'
    'XLOXf%T=UCxCiSFC3+5h!tRi#p(&@tS?yiF8T+{3?sa5_BQKz=m+Ju9EiU#YcZyZuWekGbD~<xlJja^wi@-2p1#-F0yF{JDsn!qX'
    ';OKpBDvAlsB}Z*IPTu>0lN;IBxdL96>4g!%%T0TQ3X3ehapBNY@@S=l9<XfGN)HL*mr>0g1l>)QS75vLVD(fkttd7ag6l$pJJ#-E'
    'zPkl+{mF=iC^7ZXjyrMw5SBfDOOGM7xXCo&%jg(=4CB-e{0p?NogCL@YyMqkP8og%g3{@ZHdbLRH|u*3I$+yH2)}RVe)Z(cbi9>}'
    ';gR<@xspZS5@i=DLA4!j#Jz$2?1P0BiKrL&S510+Mk7eO@Oz`?Nq(ka!CzG^tKQM#Mry(2qs5e&KM+-C5)|fYoxhgX9o;8IrfiS}'
    'PHD417Ay(5PMg-O>->DlB0AC8Usujb)V(;sJdAcfj$E}RX3k6F)lz6+xd8yVh92UEG`n&|?5#%;gt~ErVqKU!FmUgx8C`U0vSn_R'
    '%5~nmLWJ8QR#V}9N2T+Mbs7^*X$y2-o%RUb)vo<Tgg92;AGB_CAv=l6mZ%7tyjed-N-x!*w9*+(w9@)oehuSLb}7(_g%M*yL9{=M'
    'W2n4NiwWC}IYtH_1$4+J=E7kV4&ED?mX0r!5Dfqy`i-mwc~p05QYkEF1aoB?4!UtbW$d1IOLf*l#+W+AMo8KhKZDeL-AzkR&7o*b'
    'cM{>v5xLObbZz<UW)d7#uM8pByxI159RZ<uyOig+*EdjYTAD^%PCj&2qW!tZb-Gt2Pw4StEsmtu2o^76_UC|LAzXuGX;;HY>7nEh'
    '@E>$Cz8NtCv7PLQTv_R`Otf{`-!J>gT$ho%xHLw*B&QwKT~o7mPV2hkN?kI6v3IX#In9hPWC_QdT!^)ko{r`=+M=%2)Fbh%+%cJA'
    '-tIwoY8yGWSff~dLNO5^2mNBu-U0JCZgq?NXE>E(yO*F_hezTR@)-m|xxwx3{;7Sc(QuW6UB%J6>ML#4td@=+@$$&QR4e0MC4M$0'
    'ovBd+$jr;c@i8>~$g{l*6M1;&`NamSQ>69@3=~+z4)AZrL0XAqaebS$fenJtkXUd<f9Ojay_^7tttrVFV8wi5QY}0vd$OWeQ1~0j'
    'F$@l9AxZT)Gm9L9R!)Rp=7^Il%>;<aUV{np5n7eH1YNr!7?<3NrYk{9NE%$X#DDz3@36}{ol8HR4F}<}?%=u&T}_?JokS?3E^uqy'
    'h7?s-gc2|{DLtlTqOs~v_@_s2pyv<oHjmh@=WdoN!^A|^@oM*##g5X<;87!}DTQ1A`Rh{5Ckp+V;lfdx^~6rEmgeO{#woq>eg%1c'
    'S+&DwmVUE*m$32FMY|?FO`ibtX$#@qOJWhIK`c>xyFU3{-|9H^nvNQ6N&D|+?~jLk^YXMB#_gjc>a+Ne^-<>jIa}W>-1!GWX^~Ca'
    's^4ngxuL7F9?eQ|Q!b}yt~@<0=vG5TEpR9`){CCZLB78fitIj)6Ap-hL6P#J8#`I8Isx}TYJ(wx0Fp9|<W6qu)>UPiuGy%q>2pyc'
    '_jR>lVL^0$oRbu3v-4!CS^z|o!0B9?mE7fGvl&F5PZeqSJbHrq2qMa@aSXRYfi$Mu$4|Z?xH<(T3YcIELz=p&LYZYYLp&4&P?qQg'
    'k-i~_{TCSbnWy&jC4Iz_=81zNeK28fi@ps-Hln6APyz$FK_}S)4Qk?aG042O>{+Gbs4Qm+N#94+sXM{)h{Dst`$YZ5l8jy(H9cp='
    'P6@zC7euiA_slw$P{gv`U*~`_j9m2?%O;q~g$i-ON_fNr0%L`}xA=yPT6y(oIy%wHWQZQ9j}^?zBA{d*oH*$|m|Og1xzp?QX6Z)_'
    'OWiBl4U46(=_fARK<^B)&h#*+J#C$teV9uFJ#hS(ORgi}ALwj>U#{=HZHl?0@QF?_;Z<LTC5~zg6v$n-L`y@yYN);a!tO(j+<k*Q'
    'T+oO<nnJHgW(^V;2h>kenXwN|-LU#cVN$6#w!x8Op~~li{`9Eu#=BP5j2vg%cl(~F*U?@2igGh)L~`iBsSX~S?04|vN%K#Y&1>z_'
    'r=h9kkcnlxY;x|>bZm-fMXAAPK01P%JXg5M)0NSEQQjiSzxYIrf*=)7>as(iM6x6B%N0|EC%kkHV%lHH=HeqQ;4MFs8cdVK=7bOY'
    'x8f|%MAf|+Amc?vqh6)prO_($bWLQVE=mEr(LDL@kKtqIKE@HDoFeSon}LYY1ewdp{QWFqB^%|d0$`GS+mR&{PT{CwjAzGUHFwC8'
    'kj$9&jHsmure7hf#1lo0&0Td*Kyh#Q<~1{^bjM}rS<=cCa3Rr^xFHiBlgY{B2mES6Bq5%>f9=4fPIxG2c5Zawee4^n5lLE+TrxzV'
    '>lHp6_la>QuZUwCJj3_^cVzyJmb2IpC4B-0dxR9qBP@hiN86}KC;VFY^IzmIwkI`oyI(L2;5oM9t)AZa$C`oe#YougGps6AHEj9P'
    'C^eZ%za76qJV+ksgaw@_$Y*B4nYhsfnluP3+pkph!Dg1=ySxneR&qA<LxUxvoEN7^y|knV>w~j(!8e#@c0TccL>u5;6fq~BU7Pkz'
    'B+2A~1{e^kliFFh2?HO?MGk|hc-1yZP}G;nyWEmDVGiYK!Z|Z|!sm%cOfZMZy$x6n&<9U+Cp<yPjwtTPhqLFj%BLM9`O6WX?p=Cj'
    'h&wq+HG>=Pm&_G20GZw7iDZB`oj*#1<sn4Rp88fNg+jZjnyh(~nl_aqD)g0wkP(z=ceYpv)<~VPWTeYY)U_u-F@3}D>(vu>(wzW1'
    '@?)NPw*||6hx=EN*)%@z5)4%+g{>ywrhkBsLw_cT?3<Ci<i-7fW6PHXrVYMsthK!6t9SX!fCTkN4@Kysv~eu`j=IVjA;J2mkj?NM'
    '1Hes+R6rhe1X9Jl6ABbFGG3~#Osl5_DEVbf+J_n5${8r7TLBY%7amay6GT4kD;2X~<@oRy#h6M}6DS_duQ~o@^rn8tXa0^6Z1B#^'
    '%nR%`8h6L$8G8-OKJ;v6l~8Ib>tE{;Z>xJfU#;s{<2bz6BdyZib+D-=p%KPq#ZtXaF6nfxA+j9&X6QcU!a}z3nba9_%6L<R4Na^O'
    'fOqCbFDNg!V`5xwX|Z;HEZBYCWwc<hSqteoUaS1$SVS|Q%}d0@sxZa|RSI(8+Ck6Y)9OI{C0St}W)AUc<Y7p5#I;hBJi;~w)-<i2'
    'x@mazkV_Ab=bhm;U>8kaE^@YkffBaROtZ_EAhCtBZr2@Me8Wq%@|Xnoc1QiHxB2xw|Lm@jPB7Y6VohNuKEWDJlF2X93(;u2Or}mU'
    'S`rw9{CzxK@^?P}s<h)%%vL%TB5nk0#%#^z?0I@@*%lXI%RZo|O=f{aLHNvqZ84U~ekQY&J7?lEx%8JKHt@s}u~{k+h?oNqYc-DN'
    'zPp)!TzGEo34WCNWExinZMxI&vwt5(h3Whw1ejDuC)hhy$_HVmmD$iN+J$g|NbUO_K;j6DJ=^D|eyqqrrZ0C&W!)`D<T|i#Iu1aH'
    '(5H^=$@hXC7txRMH#Dm+gBa%W;=`9BK2bB8e0u87gK`m$C`a*Ne4wFzNP9U}yr<+<8cNG~^nPvuy_IW<eq`KRNfY`U`Z^2xZJbRv'
    '@V5>=qv<TJeBKqCWip#iwi`~?tG3r0HJ|{v6PrdhvbQ-x)AWBTV+cGQEJ*-e*Z3UBpYVWBq|R{dvQcvpbf<PWa47=vWCPXC&@M9H'
    'I_glpML&yLH2?y|>v>$y7`2ewr72A05mf!j!mm@^OEZ%j{nfdUl}?~9TTd{~sG>b0bG#|KifK;y*0tieSaXYY9tuZCOWrsVDYueE'
    'Wt69(h&>(1ir1Ub+VfcRnNr@}c>Xj_TA@fGLRb0^eH|wD<NX>!pD6wiPuJdP)qcoUg#C8{3M|>WZL@PdX)a!b=tA_+zZEfHI9U1_'
    '=u}B%QOORQgz;9Be&6k}K8{&y`+tOzhfQ3YfKx27-ZB*T>smfCAagrHTUuHq6m{Mm=l*X(6+m}!;YJz)?^3`CZl4<ZX2-Gj>!7FW'
    '0@=<(J{J!blU7=49G1kuDz{dge+CuijeZbzLPG~N6yBF-3L(bYVpfg>hb+71q#+nE&-3gap=zOO#nDmsL$_z>eX#(0O!qVKi!RNt'
    '?(MKvFEEWp6u@#ODg&}>Q>{vwz0)wg|1ho(!+yJyHEGq<S20C*@Lo{aY*vO?>{xzkvy?O7AMT-V7I>FAP}?Aa292sr+lrNaam0^4'
    '+lIp<yFs={b<9;|-6!_h?y%b{ku}N~6(bB10JHZ0-LO?2wH0(rlC7d9l+iuK>qoUVv1KWd?3}i*y2I%pp2ZMEbH7wt!&4^^u*?b?'
    '_n3*=rokscmv*c`$dB=}S3pip=YP6k&O$u_{pM(?W!Se*wP&)OmxD6M4@SmZKGJ(KaStPkFXGv!W_1`jeYlKz{BacaO}~dY{mi9q'
    'Q|zfFwjfycoqKZOYHez6$Z8Ov2-EltOZigh^&O80ILVLCNOG~%&)^<OfXci@+3Oy4@)SZ<0*w>?d)VmJG8X1nb)HPm(vF$EQkLb)'
    '^ZrxH<{KXsSS9h7^G?AK%GJe$pLv`9o2fioVi^wkGDY!K2wvL0G8_H3Z?rqTxLqm=0o*lUbDCHW<2t<rP=HxD_ndRWxtlkdwFMzG'
    '<r8J-Vb3Ujo#X6(KREy@)YUFzqzy!{!rUE`gf(WZFoM5TE@$zg{)bU0qKe!1x9*}^uEufw?BFx3B7%7=1)&Sb-Nn>$m1G6lpK6%E'
    'X)Ea4i$v{@cVX7OY;0__z4t&b`!`d71dV<CpF3Al&k0PNYIM+Qemr-DsbgAx3+DAC?{OLm3S0C!8QuB+TfRTLi9)tI@`1g!QnUhd'
    '2f|)HZ)9I@gs$yZ0(CTz(OX}fzXX%)X}rS~0<?-*WMme<=R7GJ<m<l2HVj%LV33pIn?WMCOpyi^BJy7^2<J9|uOn!Xz6%r17RDz+'
    'KtO@gqwO{8o~1ylx0QCcdQcGa5%ju_EG|;MYBE_FNbjq8D;l-m^z#c|VVd2UnS|E+-I(MkO+L4S3P|v9f+&_ct213Yn|e-7)NhXH'
    'm}s)YngRYNkLLwD*@1#9E#*(7+QX(5?L!I5KLIyEA}eN&eQ&%lb$AL*tAoi!BAYbnNk{AIv{?Dj8xi3)(y$-2P7o6UeqojdG|Fi~'
    '@I5;@p?UI10K_q^kdAO6ZVNW&(@qD#blxhJZ1xwTWxR|T%cOmc?sQ$9x(V~Th=H|mMsr2}Lejl*HO+o<G`&vbtGAmqh(zEoE-su}'
    '1@Dbp&5)JAW!J*yndn?cOuV(3zHQF_pfRw**sSz)obzKaywB3bAa6(c(i8Ag^?5PtDiLF!!FtIs!6x%RRQXI|-^<Bu88--+ebwrn'
    'v^l#DwKM}{0DZ;`K~VNB56<?Ck8)nC^GA3OC}0`eSBYxblrLSTOU7pcTr5ZynieutpSZJl!hUnsP;*!M1v{KzUb}&sePAfwbI-&I'
    '8YhBF$*=C<%tYSIL9}l_#P^sZYSci<hD&6mP55$%TyoTareHvCJ=LWJR%-d>ZhpxEEm(dJjY-`ey3g<iXNoz;$-|k@4A^skM>^G5'
    'n)7xO9zv5c@8%VzDhSwf!{@-7Yxstjwq7`K<F)x3sfs}2yRNuzdgVA<eF|27taV^vPudCAfg$v1Y|JvV60B~!@#k9Dsw;a188upO'
    'OgzraVL4U<NPe8*#PihC#liyv#2u@}*yR>725{{^6B4@0kSB&u(<vW=Pk<fBZk$fWD!%V4y_euk>VV*Z&k)}JzJgI%^_wkfZcx=='
    '7Ib2miUh6e(|FQpvGWf)Vt}f_Jx9s(##l@^n()b96dAOTTwY4eoS)j&EpVU`$+>e5-=?@1WyrVjw>f8cXl5_I(*vR`lzoxTZ)Ikx'
    '?VxFefeC)hHX6r-WSl@N;xHOgAh^e7$aIeaQZ0@}ikd0_5=yQGk${nKOc=20ig5N_e~sz!2s2}k*bDdyypMx9l_BXom4h${Y7iN;'
    'Bn11~h%4(YbAd02W-(p&`LRGNp|_q*M=ecq;;@p=Osu<%GLK3$Q5)VO`22g6LAbm>$4upWo)K{gkLf6XptaL!T91S=TF+eSu|-Uz'
    'Cm7YO!&*~e_^BF|Kx#T=_`MVXA6Bm%o!vqF7hzYp<eQBxx)Pq9Fz}rnu#2bVkH{vj<R32x>IGX4uXmvbNmPhpN+ElXsnKPQYeC^N'
    'BkWyZ7I)C3ZDisr2HAJWVN<RXmWoLFB4aU)y#G&fTPf=9wQ~|wS3U$Px97nsIx!C7B#IPhWOkBs%!bK!qr1?vWn2=haSfyFo39xb'
    '-UK?P6*|>pHG$AdMyJyTK54fv?>B3?@OjBOy2^(B`4j^Ath7+j8wttyouR=6XDI`Yb_($iLnd0yV*-*(HW59$HG*!=vubD3S%2-N'
    'Sa)v!rBxoO7^2W9)BybDFTS{hi{wMK7oR<rgaJ1j2I|fB+URvqe4L-NL(Rk+8PQv@@2<pz^i7Wu74TEycTCgHafgmzd@UcS@(@5Y'
    'L5O!Wp3VN&^um<(qXN?Q=unj|@z~ShSr2xwq<@=$qm6*m#)XYct}sJLX}fFP^)aO-kg+Y{X6+}2MF5*gr>sB2>O=e5M3SN%Vc(FF'
    'SwQYkkPUb|R0q6<#xBv)zB?Cb(M##Zj3QgHSti(f^r>PF_vFU3w0IS?Z!k=U`<MKSU1)Gtr`_%cd8XR)3ybK8BwR0K1fm5R?hg$k'
    ';~f%?l#cRvAbpLo_AJdXH8Mwdm4bk4=0<UR8#>RE^-QF$y!m{1i)}0M>zJ5L0jEa$k)|rCx^~&{evBK_U2hCY(GRkkrj^GcUO~n('
    'y){-W+Cb_WlaPU=sNYSv5wAhDqPVpBS|Tfy5uCAa%j&Bv$BwdLHK*3%98Y)2v2WvX2EgI0mv)5bNmrt<-y?cliD@YyDW_=@;D-28'
    'f2@6r5HoglGOc&nzDNO{v#u%D-NX}-CF4b|&#{RY@Tw9NS8ujWDq8q<;JAksX}Qevv2_a7U*4jDf`iV|%(eF1#yXa}JEWz3^3)Ld'
    '=T;e-Gz)PhlU-)AI@z!f13#gSVS(Rolu0R2%1l_0Dj(T_mp@-hsv*emKP){-e(3L69dG>gX|sh-=&6_59CBW9WJIIi*J&tqF*RWB'
    'ZrV>2P9G34i#L-;GnX18`IqoxB&8C?KEAnBb&p_lC_u@_S(<nfD~nCu!o^7{DA>+Av1CmcEbASJ&(Lih-RPvX39j*ARpT<A7P6|C'
    '_#$zr(*rnnd$VM`Fk(KhT}(G()}9kr{_HX$t_Fpel0Q3VeR>-Me>O2MR?Vbf;c8Cvo`Jkl;DV11s;K6^^uw}$23K9S*rxD+XLE<~'
    'PQ#-@fPB@N9A0aok~k4oJ1(r4U<6{(HNy9ES_6o67NB8B5y0u(FvIJVR8+OIX-eHWN>F$HkhJ^C?p15Jmm<Okc=AT2dnJpZ-OC3E'
    'vj$1WkT2-h$V(+f3eYWm9b?0Lt{5J+w=j8t>LZbH`sZK+(=wJZP~QIaSn(>lZk!4U;k_s9Fy@?nZ+$K(pQS^dl^S$2$Pu1ko(M@?'
    'ty00jc_ExqcM<eE)m-uC(@##V42cA8#(8y8Vto<KaCvoG6LOwqQk9*pK`dYJ_gYdy^j}Cdl_60Kh2My28H}!!5QRK32gK!~&P&wE'
    'FF@%cr9S6N5_~aS{sPn?eN2f5(&4MX^6!xbqpJ&&d0=SEW!szt3VulDFTC{gVNE#`!qtwb;}Ure+esN{G<aa9w=Zw@BxjyUK~R@v'
    'LI6%Z!JZ6e(d)NauKI#tevYpnfr^P5_F?WSJr*UxtJvz^ut>aJ|EB|xX<J6)mumRFL+S>$-p2;u0gSE>wpnnrZCPqX&L9{tRJWA`'
    'L*wH3e%HuGmG69nDyz}Y8UCug3_jB|yc<VO32k}lrikI^0+N}|nsZ>CYp*;Jq(%RGv`46Oz6^^ma>O&etCKS3GO$VMRKR7?cL*17'
    'pW1l5d3lq%gk}Nn`+(GPnW%i8zcbDCgBKoYs%nh!tE#aCx#SI4{;#1OcHzPc<)xr=Lf)S=0$Z56wp^JTa~dd3cif#R(TS~g%S6BJ'
    '&fN1!JLS6Pps7ViyN@C*vixW$s0$jaoGN@j-Ck4T3z^u$mS(+a;))hUbmTNTaHvY&4riRf2<PpvkPVPKS8KKxd(VTEc`6(c_foGn'
    '68eS0^I+I-eIG?=&4pw5UTzgpc3=fW@9)4pmSntS*ak%b#Y@!lyHZzvp0MU4tMcDy9&1JxDKHDdXiDF+;k#gC078hw+P$ddH1k3?'
    'rk<>Pjom-)vEe?5bORtrO@H~$eCl)huu;hdvrMe-V@bXsu8FtODM@fDT_UlL?{xKn`H>Mm!@*w&nQ;g@FsmI4x}GNvM&?(tUMY(u'
    'PVGrMG;1BML{&^YmZ;eTt_~<t=TH~b(rfmeF-mPu>|)hp7K<v(eva_n%mw;_omT~HD6r)i9wjc?Hc3zNr~8RUSnWJ~GO_uZ3Bp)P'
    'L@ka@S)$KZn>iN)dr|9YZJa;p{V{5guzl{6paghJI2E`n31?ueGkw)YfECOoSfy++Yj(++pCQ;vYLsv9@;Ygn{OtCN*-O?7NZCwl'
    'U_d%F<hb*W0kM25PaMIO`i!9El2z~mnX3t^Mw9_^qS{UNV=FS@0%I`9g`s7T;AneLhjE&HLg|Tp>m!;b4d`&?>L!(Z==do?pe<Nn'
    'IE(h-?MoEMfuh<q{EzRUeW*!0rgLg>imviS6EL5&_jSAP{UYDHt$mV9^$2TnoAKqTgLMeLf>>JSg3Ajf70686s#eC=bwxL1f!~xy'
    'v_SmdkK^k!8+@q&OK8r&xO6Cx`1JumEoPp&IQD|%EX1QWSz^ZVqhMY!b-I#t_$|hD)Fz1_k6|3^(13e)(?<M^NXuzI_8j1nTF9Pu'
    'H&T{+oxC}_n51dQ_Jb~m`Td(I_E(xN|C+$N#@#%yw?a>T6|4W!%c8@_5|?<3Fl?t5orsk~gu<$N?p5X$!0-2zQnp0&S$T_qCfNZ8'
    'QCS?8WlGFgX59u+7|{e@`J%>vq_GSqzZc`m5I5JXJ_@Ud5o`TEOa<HTeD0l@!&=R<lzm!upHlI(&-UVhSngmDG^bCPr#G>>xb-HS'
    'YeKd+T5jj<+@^}Y*m*0_hTJw;{T;)j5^H}&A3<dJa50Zk*n=9&J7}i-K{NjfqTk3>u@uv=ZH$Vt9b|v{olPp`7lfbL!#{;y?&i;L'
    '_szg5<C28^ElwMfYl_Ut*a16&(M~#aS5sY-oEmX+P95!}<Bko?0_XmSQGUbTEmOcr1UVtp<Sf^tITATcfwk^I?<6;ik1B0wy>57Q'
    'hc_1btM?uFbGzpKA=YH;Gp(w?Epvgl_EK6Xa*g3-zgd3`0$?anzPf5XdBno;K&hCeLpY<|*+`5W`sOQff)?0|U@F7|2R~<R?g#*q'
    'JuHTnsOQ#^Xzisj9kNj>&G$9+WShA0QvZ`K`3Hx!Tk2MOLnbUwo0($u4rBu9cKf_6UbLvY;|YwRTs5M{Ej<gF(PfvH2rp2LFVnNM'
    'gT>B6@uPO3;>=<7SjNjF7%i7I&M6pJ+X18rHb`zrrIOKD*lH;q<HDpGW=DDGaV3rN)v5no*G8WA=ky(|?^DY|g<gOR_60O$><$LI'
    'ktNhvKdG?K&y5lIRYW^ITi9M3I(RhpPlsO6x_GSB+`|f(#aEdA{_nU@$DyIs0Qfd#brcbi9(UUTz5TP!VgJ5P9-qp^j%b|CB<LDt'
    'dv{1<InGmlHi7g2y&0oyEceL({D;6)D0i~?tCRC87q?&5UssrmmUq}H6$v<0Bufa3WEY3N{e$+S>iZ;drqzL<*pG8&{^Sto_Ui<-'
    '*zC0{fW&2%jMm)&{>ZpxfF1JZp<^o3rdQyuu%cMD|1)F;QUjOe_}ZOv1C-iwh_$RCpuo6%)}$;DJh@=9S2{QfI2Ow)lA8Ai(^Wy+'
    'LUJ3Pn2?WnbdEMz%X#laWvPC&fMWn&icdo&zVHkUKnOgO>@p!=Vmm7&{LQ^Y!9rAA2~B#iLqmO1zp6e3bF#|zC}86dD=L-<kV3F^'
    'umi-Z>l_Dcj#KulWvFA20mZx(A2<-`)r2Rk{z{vaGUVh}l7M4Xk3Mjt$!KVx)Eg;(_W)_(%n2+i&n7@UKH=HRoDVB3pkU46a4!;4'
    'vy?V(WM0egT(kx|?qwTE=P2XZ-BF#lrR@rGl=dGcm1ODXWd-)m%2js=$wONWS-u9}m3ddZ<6*Ql@)5S}Q)C+6adJI_)beiolQYLP'
    'NjvHQoFb0sqy4We;6<O`IuFs2avbxdQ16&(B{VkpZEhT(w+uW$e+Rs%)XhY%th7_uVwXq%_wO`r5PCxR8m{4@&*N9UTGI1IQ|<i?'
    'Dti!_R8;2DJeEDs^;u!#6~`07iOsuee=JrhxTi#C<G;X)B0KIT;kEvBz8S1G1|JSaS-IU0cts%M4OpK$u5le0(0~T%$o|d5crcO8'
    '6@cDi>Z$Y03H)?0q!tWWzsK)5VWRJ+%qFHKgN<w_o%%Z(4V|cpmtbDJ{kxQ$HDmD#Gw@8fDrWEWbq)0DHFBf#+JO(cqH?@T4yJ*O'
    'VVt86R)b#ZCevu={9<185%dN5Km|7V8=zCFi_ANYBD0>QC8g7i^l3c32XpLn(l%>Tp5(O<errEr6fh|SSyQUG??j<(C*b0oo^H-;'
    '27_9sk{1*;xG(VaVTxi$)K{-3%q2M*!rBP9`7V6#&S`;4X#vw)^%%*#AJX4LtJA)N;#Pn^{pvWA2{~ff<>7OK6MifZVF}S7S3;vo'
    'p8VvDSI#yiOihoJ?sVMolfddE%1*TMAYcN%@p3mC-}uqsQXirjQusG_`$kjNS4}t>+vKg&RgpJ3(pjh#ChYKr9c>J=Vtpp}EBo-C'
    'gaNj%p>!{Wbo2FprYx<DRSCQ?VL=#DHM*3O_!41VQY7b`TAf{U?^O?yIy}S2q%vF2=R%H#uJu@UinLnE;lC5H=LKgOe94RrazN)p'
    '7}lh`sN_(e^}Wy~r$_XOO8%%vRb0%*#n>|&(7UTzTI3t|K4i$|1<dRt+zr}W3#h4XM9%$5P)Akdo@odSag*PLo<UZ)F%B3|pT!zx'
    'YZIaW?7Z=jJbBMbpkaQNH~ZP9Gb^ogOpJWOkoleHRs_YO&$XaG?q4q&R%{stIq{veLjVyU1*h&dp6*fBRTnK1@a3tV7d7Q(;&aBH'
    'GMb{8TD6kSHR+t+H5l6E`!^)i>jz99!ii)|;m<rgkfH{1o2Q3TDLK;PCRC-A@t6MzcJUspomla!=bI_JU$y6AyhW9Gn!<ZnCZp;7'
    'gIND%TsS|=k)#H~Q>+QNDa@^``yCFV`8bWQtlM+2v4^!7>Jw_m`~PK#53{K27KSis{H!2B0T5r=TdB{J!$KqNGA{5rO+eALSao(9'
    'xqvDLST}Ly1a+XWcVMf$&20&;{%>cpSY*&!8tP%=AkPt=M>e;*GnRb!)W-g_JK<VVuNxk-km-W-q_Rg$l$_tcUtk9?Zb)?~ipNqo'
    'e#+0h{3RuJT3P!R(Y#Mt5_h{w8{e`htAEp#<TFm)oD~v{?H0+1p;pLX82Lo=HslVzKi4bN4D?Q@B<1A|*SK;1W(in*q@U%RCdU^0'
    'tXzMrGRF$Fl7kT{J3R@J9LsG*8G~MG0Q{JTUc^X7nKkYjLn)fiJ>SHPujh|r6iH#-{(u#xc1>H36i^{^%ll&$rArZ=Ea7I_2_+`|'
    '%v*U91$SjaIk;hiXg7EUO(;GAcrOEh7SnH^fvY1#+cB1+v`cf*mF6#OF#+Rs-m3GQ2jKo1{^jWEjj*k3V^4xQCzxR6ioYge9V(E_'
    'tq(5u!dlEHud$Z6@ZMyaPtx>FcMc*NW2r9OK>pCB<%v8oyt)`P;;x21da_HV<992{^>w_=-ET|9G~+3GusQSN%%oii@DZrC9md`;'
    'cuim;%`aKdUMUF9i4uMGbMtamQ(L6mE4YJ&Y&1<j3!KfeLLk?o0YU47fdT5&AgQOC&p|s+2rBo|P7zc8WZ6j|X7Wztly6%mQTX}l'
    'zO@`uCBJk2-2(W3K<I=WV>9}R*ty7ndn1mfuE&{(K(~$`Y$U%XAF^%YNGEy>1K+fW%ZSp&A`Td<3?N5D*-Y95f5t1Mz1rL|#m<X`'
    '>kX_JYI@*c=&;}yD%&`w=>OYIR2v>Pu=&#Yd_p_7(sH@=OFWvwCF-<ghS%N;V|N>@YXaGHmgry?6qLey5*2$4U%)n=D-O7{Y^p(='
    '=sJxVSd~{|gQ10A$cquaCp0C?P-qcDu<Nel0uuWO<vo{}=!i6O+`-ZAD|SH*<+yL4vi&&q`iefY=VN6i#p9~c*fs>{&>;v*|0{_p'
    '4OQ{Kcfd7l_bFgZg7(h=AB)0`8=7P-DnbU^uHQlKB4tyrUe)w3>p?y^u{<p)!jkKn4EkOy7rzLqG6-?HC+i2h2icxb3JtNKp-o}k'
    'uk`#z?IqQOU<GR<WIVoA90o?r=&hm^<8@m9!`lTyiQmp0Fc2`fk9pnVR%hREV|syrE)>T(1aeX(pH2ZU+*%7A<P+)MZeK$~Q{*g3'
    's+%Z<I1zIqMYPDo=@LIZD5Q3c6pXXdzGEGS$)lVFJ!`2P)Cv`%(C~GrZ@m76dpk*hD$@$RB#dE*O0_Dm&iU6SQ~UknpBW%a<B?DQ'
    'yNDx(fCkjcCbNmB9%F!GPjsoO^kikUxmscq1TE1pVcMc(odvqo3^5msg0WJt!SM?{`v?o)Vkszix*jHWAE0p#e0QX5C{8F2#L9{<'
    '@A2+7&MMTO?)=@SS}u>79?jD`lJ_VY|GV4<tB^a}Xg*O7zMH>1B~2l~{fiB}u!E)o!VDvvZY=F?PXC)XAyX56;}~>m*O%ck9RRdO'
    'E4J#?x1GcP?Qb+x?~E+1-|tsK`Ig%-Rl<gMM)5togV^ulFN5kcOU16)j#<?w0DnQro+a0gT{Ux=>trvnf$6s|sjY8BD9#|_!Fiv8'
    'o5;K@Q=}{)jB@<-P+&7=THj@zOM$JWbz3Gam1+R%zWCV7x5!Or{xT=Rn3d4!w%&Kuw#9UX1YoxJ?yM7)5y;v$!JLt8sJqQP*28O$'
    '4Wn4NEY8LCd*jzPvX9v;sx;p=c6hwP-drip*>@Rh^r!i>#kcD~Bf8?(C&z6Om_RXPDgc-?Lk9HLqK7G@f2pZ$_efp&5}bx_DZxxd'
    '+beEz#I?E?PyBf5F000=@?5_uD>N!lrp@9}6=CN>O@zXk(>W)1XtdrI0kjDFy}7Rb)~0q{BoM843<PGH?uQ}pdEQ#LS5?X{ob#sh'
    'sj(nwQQq8_WTkWYujHF1lQ#PuJ}Nj}xUmf9tQW6bH|!4Xn4WXF18V$0Esf1}>jc@BT7Kp7wVUF2FhFJYtxeE92XdS2{dSmAf+u4N'
    '6XnQX;8X2h=^bt&PLk1Un@U!x8b{ey38&tF=q8G*e)gC_@vt5P1A@2d{}Koqi_AV69-~E<5cMaoW572R|0)uKcfl=Q_XMsx`z4Q>'
    'NNdegF`zmq(o6g#ym@ryS9V-%QdCw;89HMQ6+TG2e*5A2qi_?!o0Q5;UyX5~JL+BVOJ))5lgGehmF+CL+EjJR2ROAuhj%$Iq%d$m'
    'mQu6URD5+thx&{_SgO_<dfNHG4lo0pw8-Y{lft42k0IZjkb^zNi~%&#9HqKb?8H*}e^e8l@URcJ%Ds|Baw3@T5MZXpq`x#itdnXI'
    '_WXeZ-hq&rOdHk109<zZ{E@?1Gmsu*yQ$3MIC)f69(l!z6KI=>fFU2U_jonk$39F+hhIK$lL?jGe!>+-OeIc=opC|-G9w5B>2){>'
    '=&Sn;p^z2WlM5U)E}n`1sLOQQ9vYFvLPsW8gGpU`n$ZUUVT;Wbt(?o#T_Rj6mh9hYNyME;6AmneCJl2)w^?xINgDeXAU7=mN_Z@k'
    '5-tz&cqHUR3eluDR_T4T>f$oysjw6(VZ+pvo#+)&hl1G2Bw`+!xG%sS{&nx!!Ua2!pJkyV{|Cv$cJGT*s-7+B<6*9-S^01VR?C=6'
    'u8JTZ_lV68*BoI@oCE&0;^LzMjlDsc*Rf-BicsV~Q&6d8?%<p^Kixz$3jIcxk9QWfTJES@ak?k*f&?qh&OcMW=^1RyvW^@OXBGOS'
    'LX@Qdcux5nM?>k3a$fvV!>&e1E>m?wJIWfV2cX5x>Ik7gapN|%cyDwNMSs@=48v#Q$<0dy3{ht)oRkymj!|d>qJe@tNOlu%Xc~)|'
    'h`vuCOm0nmBQJI#v*Sd54@J*<Otod(FnajtsQB{Dx&W3M6}t<K{zoYr3G}6LfNtfF4Ky-<7y<qW8X15LR!@Rk?=;>iIF31ahlZ*b'
    'e4r(mfF=$Un-mRizhfS@s};OPlz?)Q@t-B(<wJN4BdLXCw!(Vv`BR|Lc!${i3%ydM$*DRz+E7kUr&uvTC0zqA6%w43AV9>*bXfYv'
    '!Ak*&jU&33{<~>J=ADvf;ugT1#L_c7A6o53*hXYBx*?SZpYff4Chmb)$u-(ie%evQ3LMR_7|(0j-KANI`H-gz-2g`C1rzkDM$_4l'
    '>exVYhury0r?B?xo-%=HO};;Q9U$(vCx5%t6RC-a<t6YFi+1h174ei4b*a`|N^}{7oz1y#poyi5WW0f~;&&kf`Wav(AxO9qxWjX-'
    'R7+0uYktE^QiSBcv_R*x{db0En>kkV&z3&=R6$k$7Ll@cXj%iF09iCnjCbl`DSu8CWb+;R{VO;0dJL+yzIB)es@2_PIm&R_EkFP8'
    'RURI-&cm;3X-!SmqM1CITXIY*fLASr*_2{$A}-V!cCPh~3ER6QaF`9g|7-{Gna4n30qQBp!Sbug7BU6x1yJaYG5BJHf-v@xIkSye'
    '#4c6o5C4<g*C5H1->`sj|5JbSJP`fg7R*TMfM?}CQNqb5T}6LHKoTjDaf#3;=p8%x%AzK7HK<SX5P04uv9>EHZnN+Gud9mnk8^xx'
    'TgpW9#-gg-wnV#B#-1!qJJen$zeL>q{$XAWyHG*%6fZNeI5=sM?j8ZxRnDeyY$7Ok`mQPT@<dOj^EHljepF-j<tW)b9S}0b`)p7r'
    'lRRMj>gfMceOAGSejs#wg1Sd2=0U4DMcc`!EcGvjUF=5y5B=P>CN#cKm?fO}lbV{-rNyNUJSX|Y7a2WE){vuob?WX`LSDYHT}_>%'
    '9+Yu~!b1I1z2nj>#I68*TBM<X8h+|Y<P*q>guok&pw5Q{jtXKwe_Yx`C6aD(AVWW*F}<m*e{BA}?8`D45#eKik0he)F&bfnN&lO|'
    '#)P)q(=>4y)MXc!5I~uP6-}R5GpcC^$}*Hl1OAn#r8SAf)6|#o#iJR)ix&oBwBU=Y0tgb^E#frwD5(!l$zoEbik;?sX$3u-pTpnX'
    '^%UiR2{Am4m>mWuxaw8;gkoY1jfLb$XZlW~*w7i{iG?1@5&6PRjLq&c(09|GYJ+SZ?>M+<e#=|`V|JmDa-;0~RMCqz`j;`Ecefxe'
    'Hs2hg+^>W}T?8j>JoqYOWiEIc(ceJw$*qQ70x0~76m1umt!ZWH#gd*q62&<sIC>}kv5<0euAotQRWzum{tt3CS1ODCi2hS=Fo90{'
    'gD;UPyi*$HGdyz*Ub>=hLY@M%<~AX4O##sI&A7Oyg-UR+k~=TY(MR!;T!JKFzxxmU737@U43{Bn^HRmu8+>>u-LQhAkGsge?_sZK'
    'Q^-gBkgGDAI}{@_->jJv?ugVd<iarXahqM#(mlqPiiwT#s4YHc%UxJtsLdQXAG&Qp+6y~Cm1}OUvRaEalZOA);C5<166Q<Zv{r6p'
    'x&s<q5v1=hvSP&fz>^@Ly<p4__>&{DqYvRnJ{kts<Fu2c3$Yw8o(7bFnjn9{{(QELDXlBS62dJ6j<$cuJ&D^^c5&}aaEG+o`5@=b'
    'NXh!6?c>?Rl1dvS(bgDj4BIZxUk!AgfJM|`2jkH0v4+^`^L1bWSCaxgJ|ZpnE#pf|bjEh@lvzujk3#tm9q%bYlFKnCTyxvtn$1LX'
    'L-9T_)vl{&E`?=q`9-t_q?>yLsP^GmkcR+dmW)zPXaK_%Qv$+bbvmcX)u_N$Z<@)zD8mMn0SeZYxCx@VL+1_l0j15x2$+B<Qtz7w'
    'Z3JvN!%n^C`~yDRduEOChl)DTBQ~?!`%Se{a6e7d_%8gM{N0&+ez^0h#y}a6g6$=A=q0OgaA#@;O)tRCgr-$<R1S-Nf4dcV&__RT'
    '`V(cS=l0m&Zz$xQfkYXFMx~M=BEy_frho6W$TK+!s~1g7rnazZQyP-Q_?!gp?$Bx^w{NHdv~c(8Q=~l)T`3{So)1-0uwVsn?_HjU'
    'h96Z|2OFOfbjrJ4Rh)hU!hpH*&!jPx_LI;G>69RX+3T&~2EZOGkJkK_bt7mpHKX7=deOZcz|#B1e7nNrX7i~VK!u-&G~i?Ch&l&?'
    'NIKd)fDzZh&md+gG!IkA#O&Ulj%2zl&b^m$RkV_kUMl^|ryy)}*b$%Wt@*l8rH5&&)LgIv6KzfJVbVa_!%%#4ll;5SzX9!78N3ak'
    'P$j179|J1{nm;C$PX&cdSX)0}N=a*N<E)qPq=2Ck$4+xYU8MkT?QT8QLs~qw@umy}Q_$A|MMA`z9J@LVu2<H~oE_A(MF#HzJbX_;'
    'a?HB^+wn?<Z_b#pV=d+7|J5)ixmd-px06De_u{|?5XC%fr|W}0!L;8Imlp>lD8n{1l8d}IY18Fgl#jzBOCd6(`H9OnX__9rZVNS('
    ';jYPGOZ+I5i{K#s#Sa`VDmqOi>^7!tT&_4z0q*$Jk0}s3^L?;<UQuX`zZ4`4N+eqGE0|$GV>nt;wff7eJ!Ymdf9+qDvaIMdK-hE?'
    'wWVO=OGAu_7xs8fI56d^ipDV}yq#WYvc1p7mYyNQJQAQfG{&I-?`#!S`r!7dU};`Gi_f}GH{M7a1CQAVG22{EDz0~zzJei?dY_Wy'
    'VcE5rkdN{0>g{M9rIQst+F0f?TFQWvWW#>3-_i@ia*p$yWCv90ZwM$<wv5GlY-*g6cE0xvfVWIj)snPa?*nTCU$xYhtf5)#u%zHK'
    '%sI88Gd*?!>}3}*oeBpDO2JbiuT=@Hu%&C3jM`ZIqc7cz1#ZnoaC4A^h@*`^1#=It{b186fD$cJB7qVj_r@U5ZLMh}ao`0Q{TV<='
    'YIZYhV5)2PFf;>edhy%(&gH%kR(&ZF;iGY|x_RM(c^ahHw*YCj7>4dYe*@I9j`E)J^xtavscbY_Pj7xK_hCb3G)4ywUx?;cD<u1H'
    '#deyRsiJbY|KsnfP{IPKr%*OrMbG0Z(Fg{llS2Er+OcY!yXO4qu6C1M_WhyHN=I(6e9-@INNP3o4Br3c7WI`IwyI#mZb(rEQ!+(4'
    'kB5*VuTSJUK7yaQl0R2NGV&BbD)h4h#plv`a$9q^nO#GYDv{xxsRxn`dPL2Pd0(*P1!O|^Vyx>sZfE4W3$MT+c-55OQBkGYcxLU2'
    'e%HX-TlgnnfpTE&unU+>#+hd1g%Iq_-&2Y7By_x9yH+K7M3Y~pVMXuXIhdlGw&#+kRVZp`N{#0gGEg;?^_Lacy~Mh2g;lo7z1IT='
    'IA-4EMCsjsWARA@<V_50TKv^iCNOtUG3C~!%t#^!iUTx5W!H~Sxa^d3#MjIZM%(Q$!de}m)P)(d<hBu!vU!Z5)x82-Avdw+W()ma'
    '05}kP8*tMpP`$4Y<<RVvjcp|o&=_HL(BX#@=BU4~cJef*dnMo8o?N)4(xg2AfDE&gsn9otOzH7W0;7UJ8~C0Ea*Um$Qzf;VO)>B!'
    '7f*wZ-^00X$LYj9q*>N|0>F<t(-MIUK-1q0UMH#FZgc4}zXTSbAxv&?CJlEwTNZz@2f;<>U^y0YEANM|Q=4FavQ;-DyJBOdKSK`1'
    'wf?JTSXxL6+7XBD`P0yIVSsuVXV3|*l7jlQ-Mm#^1H_SlITdAiLFri+cQ`yf2RmiT#mRE_ACHcZnk)e6^#9Em40)HBclKpR`{Dso'
    'S=S^&wBpybuO0#n=AN;_srJ%7+6Wn(K=T#U-gqbroP}<r=-@qYnN<|AuL^kT6IohhW1(QPJzgS)*0l2L>iCa~k*N2dbN^g@WPWMQ'
    'JDHZnYm{U{u<x%~(J(ZA!nopFTL44jDHHyR`XlNg^a{MMl2U*v{M3c^*Mi||5^J}>EFv%p9~ZrHFIg-o$IP6%IAYNmhFCBXRW~o$'
    '^dI~9TP4A-cMwBdBWX@6BCkK+K}oMEq^>c*u_bAQMm#T;=(xYUW};5s&2hjLPQ|)mgjB6>9n3kFD?I0jQ>R$Zh*z7taqd(M*(U_`'
    'e5j9u;^^LQ=)sGqo&&@iwb>nt$wru|Q0DM3CU2|RWfD8zN>YN8mf}!&j6$2<dVSp5iIba)=14O1pL~GAOwIVKu*Yt3LYDadmuKcO'
    '4kHglHOe*TtlB0%6=GlrtTwGw_|BBl?aeaxU^0ZlTpn?U|J_^RmM!nw2DtFsfogHUS<mW5&koh$8}u4~Y5KOnwn<c9?QpBCG10V|'
    'hHZn6|8bJF*QMt6oVmH437jyOHW%b&zZ-92JL*yW@0{x60bqomy1<*~4CBpxh1baPMBmIq^3d|FOFf3SOTp%08;D<l6&zH-ucOQi'
    'xtlPmfisESa@_nCKej&4b1ghAZ}PQ|gDlnA5fKU#e$jjKk?!SV+|_`=xx;WRBJ)z7YOW>T&&#^3<<lT&m}{6!9M7DqmvsiyWXL=k'
    'Vull2TH6nq2G(gBT=uD@56<lWin#je<PLbg;VQvoGoLTk%&~d2K96U9#V$am%0p7z4grx!8Hqst80ehlUYZ+`CNW`u6i6nSN$k1A'
    '4Xid&1_F@0<D7dDN;{nL=s10fE|qp+d<VdP`pT)qPeWZE5w~8wM|}RjT-bk+)+%*sqE*eZu)z{XcHKJ73lgSVr~*eBZrcZl;T2Ih'
    'dW$w-w68Sp$dt9{;J@0CCD0i={I2Js;bDDgK!7CF;r~bh3Xuuk87EQyfMWiB=vUdHKnCHze1(+J7us-=+!~xL!A>vk%SR1Gp}=C<'
    'jp8X6=Y)GPNhdp(xfVGc=ZALtZk??Ves$lvr{1;|X4~{-CMLCy?HU%C!FDDVF1Vp^z=GX{0%OQ#W3guF*s=;e%VB^<kp6?gdfY1{'
    'CjAL+w@|G%w4xM4`iPKRMcvqo0PKn#*NIyVYhFP~=cyMs&NstJBFTl|TW3VqWRTl7HMbdrUv$2X6GahFtCmC`!1NgyC=VAcj{atb'
    'M|zxij_iWMs5)$s_0rfX`6Vz=#>RJ4;$bM6S!LtV2>uQhQTs`n7hq+dtg~^>z8S1E<N^ps03okzk0p_JGuH02h^Yi2@RsPIOpLve'
    '>8YfBU3-VtR(#u$LQ%gX1qc15g%d+GQv?1$$qa0k&iKv9>-b{{JN;H4Od0{g$_~vRQsy<n`zh19K;kz}SWY}^?|_$ATk_$%Pnwcl'
    'FFOjjG*c2&Ef`IPw0Eq)l7b0yeXSsa1B>HOu>wp-6W(<2@%oE%8EoAUdz))Gjlhgj7*r(o->KN7l9f!;D<`n0{y!1C6*+R-%pimu'
    '6!m>a0t^Wp+vi;}+3nQO;*oO`5xg{!eM}>A`9n$2q|5~!VQ@TTIhywBDD1Nngz5>az|Hl|hfH!|?(RG%hoLphc}t!1bqMzbL|VES'
    'g4743q7#lY<<bqNcYbONMik%ifACYGUz2f15=u0WE2J0ASDOSJV4I|2B9%89AFEKMYo({k&19a>4wDqE8#z|yQB~dCHycSQFukgp'
    'j>MJ@BE;M}g`m2fImEIf5w^JidvuXH*mT!wJmT%2<z3>6lM?~>PS3>uJd6d7q?;ONH>57i+<^oCRFPE;m*)bG@Bn7PAi0FQU9)hU'
    'Hur#CL7GG*l+me-_RjETO@R{jhGHlKdD*>h>ie_eXIRpFlnSi#cW){BL{NlGom_P|f(!-8RzQurviDAADjiP@Vd?6vlr3M_&Sk!e'
    '*6de~&>EUsfSRTS<Hla{*@AA0t@Vpt`M_LOScX{^*_;nK@<1t1Lxt}3&!1_bcqcVzrkH-W+Ak!B{fzccv<_YbTKrho;ht_q845=j'
    '{8+TzxiA-7v;LULyaa+^1L0iz*16iau?YtozC2~Zsm!6^Qx9hgi<BZu0D)<-tn>ubbHErEr!dg16(Nii1>yR$4*KCzb!32n+a~$i'
    '#5(f@O3X>TqG4IMa<BbWi={#{KewU=_5JxxDXlG!vzsE`J~qhf_{8L9?Zz{Yj>Ow4jN`^q_gn#wpv=d1eR*9zx@&|zm|8aCX}VH<'
    '4-3OAcP<CnlL)k%cE)K&!5NI`x8<F&NkxPXqS(S^O4hrkWC^0ublkOp8gBoeHm$<bA%5hY4xOE)H*`)yVb@cLGT);sqQ~dfFKx17'
    ';ZeSlA~#<%V{#8leh&98f|JqcUw5PJImo!ZD96VdvGKxYRpAUOYu3jlUf1;X#3WSW@uPC@lsupe*^T?bBj?p=Xjce_jqaUIh3o;w'
    '>ut=NDHtL(+)G}iQ6wR7Tn#f%q7^8u3yK=eP1}sLXO-w^XaY+(J&5mOc<kiKSvs%iYn>yJndIC;&y}=3eSQj@&m&x|STMQRd*u+x'
    'tHe`&*v=abw39<-Uj{Pf9XVd#|Jasz@@UoNS1GEXD25d1b_Lf0=by&dyqva~3*Pa)UFs@wH9IA??F$_iY{L0zaMZy!uTr6Nl`~)c'
    'PD?1ioOkS?+PS2i*hOGf+FF_*0A6W<e(oFmi^eA8>n)1QAP)a8amsnYF{%;=>&I#J{M<eIQ;qUUoQWru>C_k)Tjn$r7tAngkac<_'
    'oycejO**p|2O4r-WPm%|(O+}0&%kJn-D_}`uz#t=?a0t2c*#1XB-o%9n?IVzD=m?sni)WNS)QZJEe+_i0Ty4Q2I5;U1Bq_bgQ}Fd'
    'yn{t)Mip+x+U2&)=!C^5y-NBKWi>8~=m$p%8d%mZ7Lh4GUX$$WRw6uHtOWGO1+ZmmiaNR2P3II016h|?x@DeGcn3PGTe-s1Dd1NY'
    '9F4OR3<5unqUMTj+fappN=a~#zjs$kmlm5i2zWu?|1m1Bw!AG*`Kfo%p`omgZwc953bsqDEVn*=q)TJ~z=u6y&$PYBwcK6`#a?-g'
    ')1*P#WcB?}Ug-MR0$}?F(Y227&TrZhSd<O+<egSas~F`xO&q!6fZkojS^igfP6*TBmtWoLq-A2MEUkmHVv_>j)Ml><R+#b8+9Usr'
    'DM^A7TnsNbm$0F_n@P5M-`Cm-mY-J16=NEktMHBCcwK;~KCca6n8%I*=V1|_e*H?Zo@JVLI(*C5cN{)W-(f26hpmn+|L+ZCfpACW'
    'd)-h_8wt-GVPinp4{&F*n>u)3Y!GsOF@-cKtPS$BX`c-8>7<g)=tD0jZb0gejtgT>RYX=49?@w)6M(m$62+d?Ou5+=cMkzay^24g'
    'J6gU+pcLm!1ssiL;(EG6RCP%vihyurV|~H+DEHU5?A_fduV65}oD0z(%+wnY1~?&DsxfQ2g-CR%Z-IT^V_!o~8!0~Te>cpla{yqW'
    '1@s(pZG~NIJV`<Bwe(ysnsEEowRsE>o3dq&y;3x9kD#Aa{ce(6*a>IAC@K7p1?)~c7_3=$L|h0@EM5xqN9d#M$bkrgLCqL7JdX&e'
    'zohcsry;=4K~vQQ?k%`sg_bn9KW*nAyN;l6H@By+`aH*aApXD&{Q9Y@AxcQZ;RQj^BmD=YP=(uj=ey-o)xqlNRr3d&%AJ9C83{r@'
    '(1k7<{4&?&pU@Jt8tKe_Wa0@Fh@zL0(Q$d6T-AlVZqm1FVSkv-ti8SOmnzX41YV0baeJSmRX|~BlD48g8X+lf#7FDwdPO!x)Y1c{'
    '<F04UP48cj&DGpN83dHJQgL9;v=+{W0;071HiKd-sco@pt-8|eG6|lpKEk?f^LRt{9<>i%?$3sF<mE>>y=)^nCU4M)_u@ZT&YQkl'
    'sFqo*v_+@12O1sO_azW@`?Eo*I1>%V#dqD@q1D|PK)gr@oIIs7p#Vy>3qllQrXo1Cd(@BAW072J+ad>3QVw;q!jbM7dW3_ncDK%q'
    '^Yt2djTg3r@h+0x5bG%LF`DyBl<fylNA2*Y%d6WI>H4~(InLPv+W9f(c~K@KpBEa%U3gBl@2_Q(a_~o&`4dw+AER|b6o?WQJ(e*I'
    's4gK0TaFWbdp@xL`>!(vc#B&>ZkD%Q-3p&5Fc@2T=~_J3!uF#+l`po>4;(lnL;_oTT#6s0Rp|d;JO?<?VF}Kzj9(%5>1}jC6t$zg'
    'ANA|;nzf=O5pg2{AXqn(hkP#%Vhql~3*^?$noHP`_<mfVI?HjRc;B0`^)N#DMq00lZL{j|00C9-Y1mEu{;!oL;l8DjZ2bSQpDLD*'
    's+|@bLMZ(JNz4CgS7zL*svJ=zyUAR2@5m31SAqCoNz$tu1|I=Dx7s`}CpPqh<Nh)H;e^H%0AUv8!?&>-8!rHu6gjY5HN~0rTO;`r'
    '{VzEq9+GsZxX-P=Z^+t@P`cAi4?`4dfh3k*1c3c8O}&^EQTi6vi^s773h~Cirbq`Lj_mx05N!ucqV!er!wHQ=&nNg#r_alJohOoi'
    'u7e4WIs6xlKRgQFhmGdEWMm?+eg7Ab<UZwBGfSO~0=6(uM7riR^Tw?&*LU3nkZpIFkjNK8LOCxXw3h--6^rC8+kJQWv;necZq1jX'
    '4a3nlchIY^Vvdd)*q|OHA1n<DF8wjqErX^6WsR+No3VEKU*WeLr_IlHt>gwwZV+N0^U_K<*ZCYzJHMp4w)~-@w=`%+yqQcP94ooR'
    'jZfVJ1o%eghLCL6d(3^JY<Su9%?)wuG{`nubPgszT6l<0wDIq%*~0X(4&HUN)_5wjw0nmyjy4K8qUZlPNuOnU7EL~-#Zt?G;3?Dv'
    'Ywxo#9-<JGYj!h0AE5VA?c^M1=0dkGl(?wnW4*|&AwfbOgdD9qkfgFB4oWw;C8ACn(L(+?Cw6t|XeBazgDcEtF9YOb#&40O^lH6B'
    'j5=x6E6yzB>c9Al#PU%w{ubT#I$U>-UMBvU$Ju5VW_I^$W6p-`8fcwhxaVJ_W5j*$0|n!2WKOFi_gVM?u|Vl(w$@NJ%#T^&QGYNb'
    'jYM+ae3?bxL+}U4WIRA&UPUWwoKmkjHZr)+e%02gWn4|6qIZvy4~tJ|YM?FP>k*IPf6#|e_P1j}YY<dpVoomh%n&6$fVXHzN96A7'
    'iO*zUCRfgL=_$vI4F9@t<X<tcftT=T-lv{7bHZY&*}4D8dnVI&35oBe(_5qd5lA=V4M;@=#>C+1eLLRexkkOJrS8fiu)ix*{f;W='
    'X<~gU%fmXX)0{=m*d(8M7eAlHEzi4UQgs5e#ez#z+_~X33WbI>qM*w$5pbs#7Ab!D@bIiu)O$}W(8eYYqnv9!{Q(03M{r9drDxkz'
    'B}JPZe@8&tjS@^v2mliepPTsNeYibMhiX$2A+}ueJL;8|h%d#^gGImLHs2cJo(<a`96_fj6T~^Xy~ZhQxv5!hgq1hvv8E?3XP5d}'
    'V5z{-|G^yWk>2G@5h8UPP7*pl?3EigKBdw%nJ`E>g8!mk=XHEQ2+v0&x}&;2QrtTJ5+-;#Sn~g=!t78K!W7*GRcf$elxW8a<;`(?'
    'V`~}LGJLqXRp38p(TGY>8hgD>Xe_`<$f4PRynGgS(rng6*CBbdYWs1%@24G=f8MpFI9TVU9}=fOBa`3JgW~OQ6H+#;_mPO8{BD=f'
    '%|gvp7xVBHUL7&-$rpC}*XVB^=KFAi`$ITa&cu|Hr+@h_5Z4J0elx$)SKewHvHNHGPG%1O<~RD&n>JqGR^j@^)6T(?t}<fnON+UY'
    '<_A3VgKk6uU}Us1S|{1Y5gO;Cq=@OWZ4u)b{n0LZF30qRsP3LX<Fxgd%xzFdTtq-b2svm3Ii|Wj_V9Uh-Pd=h(<gh-AG)vweQN=4'
    '*9mtD1W|~Lj12ENnyS=~+vdU%!wu#R55&+1Rqc#{5a3I6DZ(ncBGn9e<S0jT8|kq`l_+xZS6t@d&r-|;6kI5&JVlL%fNN%qW6V38'
    'wVu7*n2;_$e^R|T99?<E1Hb1IM%SJL!9|0m{L+8yg<mIeA?4t70VbbhiN%uwpDzF>fi)@QOXR0AXF@Cl*{fSb#U6c;0GTD2jmH03'
    '8sHp-Gu#;QTlr{{8CjKcf!DQ*&qEmExB2<ouiY0Mo8jBBE+2*m7dgx@9P1ZfNBo@{I!SS+aV#{Z_QPeDkLnb5z99%+chYW%K6-gG'
    'd>(a$Zeo~JfF1+!=%f)_J6mlCN|1YB0}Rg%u~CYp-S$I1tZm~RoYSR_hPuTw@V+HAKP?qI3lE8j@ru{M1#llAf>`|%rgjEHj~it5'
    'Yc5FyEY8e3j?0@J+{`j!XuXYP`6`e0VGm?O;{pQNDE6N89VlTMBw3sUD*Wqn?kKks?f4RyB?I<gcRevMC_l|7-i63sV{rT=CqS!g'
    'P2EPf2ER8*1zIp)N~8V<g_N;}@X-AGU2`SnW*7M#;bXq1D>iuECiP93Rc8&a`1@Aw(nPEgnPg#u{JDS0e?@-1H+ly9ABNE4r)>CA'
    'ej<Vjs=GSQ0%=R8_vp)ncocI#vVo$v!Jx4M+1SnWQERn)rkOwUrd%`T7N8hPw1cb7+*Wrd3Ds4&d@EH%B6rgE9D?am6NqwW>XGMB'
    '$YuF5yVqjmyG=eWbz+X60iql^;Q@ES2meufOYa$NsyJ$nQo@g93bEN7I2oMRPLbKq(~B6{ZCZ^WzBO#US6-2Yrtjn!hO5C3`7%Mo'
    'FB)~cc%nEu()Dc(h%auIHqGjb0N)J~d?ehf-R1Z}zr>aA3Zb^Yl_TcEn<H9jN1{$acS;Hs^{e}*zZ(jayy~}mWQE~mytXrzKy+{l'
    'XK<S`%oF^=h>E5{KNapF(x5pk!;=*EDs^MGA@rq2xAp#C&PXg`oO+3_&Im=da6tkWj)#Dku&A+I$Uo(;@QM2^*`JgdyIj_2RrzYS'
    'fr&xJ=tl#oSebeT-3X&vQ2n*qwI~`(n^u`7w;|?^DbZg~;Ksk?Fi&Hvj0Z}Ch-zTTBS`M_je;cqW&?ZeD^DMb^(?JJrEA<v8_3rA'
    '4wjg@esRdzqw^O^9W&Eq!sa@%-aus~yjRC4BBq_a$-Y#)H27FmEYU<Ao3O27X-v~^dx5E$Ec^IVer%;J4YjoFFp@#mBHwg*l|jH}'
    'P?p&(@*e<(|HN&?t`h=P9iwqXm)Cnn>s^34ARy2s89?^MB$RWA?5{hP6AJ3y%!f(y%KjR98Q-_Nk^xW<CMw__AKqg_B5E`L9<5bd'
    'nF}Sc5swO+^qYS$8&Y-2<nRM+qD{m-N1Xi|RQlelsSLfGW|9l-aF5#EXaF>eylSUedE1}Ah;`R}KL4oDNDbmMo?qj}vOfsI**Lx('
    'vVx@_x*S5!Uq9WWj&Pboij$>sNYw(aa{6^iKGzkQ<FC7o<#$KDWJjM9caJWY<CJdmTJ`tw*Xz@U55bTrhnd?bUqD%evgr_&O+sBV'
    '46R#8Dwc+)v|hv?R9Cgqm_f*nS!sBlII{~Y<7in*b`(RjCIHCizqqsb0KyHvr^qA^ekgM_hHtQ|dTf-vsqt+>IzN|KwHb<=dPN{M'
    'B1XEOY)!IDEsKahf}?WfhJ~;@W@fSwmolmX8;0^QttjjK^d?VXb_umJM8{E(S?>9&dq^WLu86{twbcVlQyd!13E75Q110M61TIx_'
    'CtyNNrmnm`)@fi&ag4xIq?ElNs%A0riYX-e1?y^uV79709K4EoF3C=#=`zRSmx36YDUW=$pnm>2L7h;$ZY1#;gWrkKyFGwHT`vqC'
    'Sq0=ai7$CU+nNJZZ!~6$JE1;-vwnZ>r>?5=3o{X`axy9p_7l4>?lNBvtg8moyd?wAdxeYSYt=SY5H}maIIb3ep=OXrvfMv{vnS!I'
    'TO=}Cu=dFp7H*JldsFGHk0rHz&@Vw0BGublA2Sk9R?t*9G09~yX2{g+IC-*@HbiS&C?;0Tnc#_rYKrY744}Db@s!x_k(J=b>6?Z|'
    '6obejYt{SYD{S1`biADmhpk4r^T8-_3*gV>BwPC7&!jOseD7anuJJY2DS?adjFUIF6-p*ShD$1x1m|@Cq#dP^m%?Qf?g2FWtle6}'
    'w#o}>e;&-0ZR*x&f?}%#o>ouxcu4S%DecRAkKzAza<Jn;_L=%;B&t`5_3U5#I0S<zfd`X^lgWmVt-?S*_U+m7rIONg6$S^ittLr_'
    '_4-#sl+1kFXU&)mM+pe(`7;fPhrv;Xjc})#q>&nDY$*sS)JQ6y-+Q#%zL2L1W>Wuhcj{07rWS)T;iTe*Z-Q`$@wxUixgY8Nhf{WJ'
    '6bWp|>$lem8wo<NNoeM`tD}oHBBsD8N~HlRHeD4^xa`{Kl@z(yTl}-Abtkdc{<z8O>Km!+alhgd3@I%cg)&IpZ-`ybfm$-Wy{+y*'
    'z>5+I9elR4NMtVAxTgNYvE@E>8G|V1A#?-HQYA_j-F1KR0$+|Dn@6Oj`7+}+otq*27Ks7~!@0Ok_o#=cPG}xw)5T=17@@aI-tY5v'
    '690d=kv9ogqDe8Y>Fr*;SxUZlTnYPwCFp6A9LbR8CdgRda=Gly8p#&imTkO$RGy50WdX;I4o1MCCVCpL_(l`?Ye1<6lH&9cPH~$R'
    '!BoZ#bfS5@PePl#evR4+<v6R23}kIo1>4g`0e|fr<14xba@Jgd4!;he^t1x~hpHh5t|oFEyruC&+6PhViJ3znjh6qWW&E;Jst)X9'
    'xx=e+7SS)LQ@dOf^G6h~NgTwT&1m7*JluMS?iz9%Gv6G*mMrDp1YM7;K~TLn{vP`HI?E}*1i7Z@2}$ufz3bm`)c^FwldL~nHd0Hw'
    '-4&&iqN)hVF(bo=4N$&7EHQGyoOw5{nHcTzxYYrB<1fRc<4@6C?h>95DK{0k43!rWYkG9%+Z~V**<Jt3@!4-}s4i7*Q*;<tR)p3Q'
    'zC2$W+Y27NNVZklQMNCZ4HlMyt$2`{=FX77azMBH$^g|Tw=Hk7eg!K+CuG86oRiG?APyc1slsPzhVCcjw4R}C%OZ4Dl(EQevo0bG'
    'QsP?V6u4bdVv<j3r<hzg?6pX|1yZd3UhBaw2c~^xFB1_b6E&~kqJS3{Kqt(}K=;usl~Y9pR+V1<?vPR=fxf=o1OOOv18)DO_L`^t'
    '(uF0;-uOb2Xwol&hFNekzTgu74b<ZN=C!wphJfjk<AB&iO_&M_r8&!>OO@+&m}hn5prbL@I(oTe)euRL@QHyX(j8g?Z3eq~(<L0;'
    '|C3I>IT6}~i|Q<(aNE@WyH*ozJW}lrCu#LeY#`m$a&vR0l_?VtR+B}3HimlQJ3qI1lQG@HOXk5O+2xM`nsH!Q%#j+w#GN%!xY)Kl'
    'n=%b1_a1rGC^nB7VB?WkbM3NK&yV;@GD1^@KqVCsmEG1su$h~=4-#c+tKqqGr9<whAfJLi(1raL0fS?hDdjH|k?JHQ87c=kr=+5|'
    '=i~pc7V1-ls-CxJDR!Y<&7tO*c{?YG=%nY`n=y|ZN<{I|*WrF6(5j<SV)ukhkKs4bsH+sk#UNuc$3agaA;eSGp#Whq$|tY&6zr>-'
    'rbg8lb#E2|t9x!RbnBkXtFIz=;XT5HO0s$_1Ot!w+Zu5U-0~G26iv&3Ph0#8z!rW+rv#MzGoV9kfmXf19SMQPhgaq<_!;@j9E3SB'
    'XiSicz@%S+>}x*h{xtf+9?ioZJZcgzv#}G@G!KT|%$%9ReyJCJcZiSlYfY7h)n1Y41!de6BZK2$hI4L0?I4Y;uB`(*=8MjpX|TO@'
    'Xo?qtxyaA+KP|o?(V&k_Yn8$LV!#;+_L?Qq8n(Q)$PY_gIswql6ieZUn%4MNz*|A!61m4MAj9D*f(?mNuDS7a^-304(^Yzq$*;N0'
    'DEEoTLToaoWDz}`W$Mgp@QE}Q+UG9Qs<(JxTXlPYSb2N=0i!GDurqvHVNKvd0lP93A6cis`cI`w(t=#v*Uf4-@>uB)nT|;~N>bEa'
    'qP2^j_9r>E6Ny%cN$tyi37IwVUB9JSC0oc0aozQtyQuES!=A?3%NnD006!nhr+((CYNZCA+FXlpnM5Pa-HV3$f>sZ^GtBqWHbEMd'
    '<?=O&CDOmaRMnm&`64N_f#E{d#K{<N_(q}wWxO;%^?QH}T}P-z4s}REgZ@^wLUF8TK<`%@$)m!SECQr?-%Ft4$6~KBit6dkH|1B{'
    '^qijRdk_yGMp#rz3!ZvX>{RxmP($G$x6KUSe8|-c|4s=miPc-en!jn5Ts2m8oX#Xo?(C+<_KJ^>GrM#elukM8h7#0<8>&u@#FiM;'
    'X0%xfKPiWQqS;CX?K=u9q<WABuKu+uDrkc45HUYCk<;k>x1t9yF#}n)z&Rq1rENFd#DE{t1ioNssd2#O^In;A+tDBqY#SjYj>f@p'
    'EQlwN%*4ptrE4>w7ZYci{{WS;^CoCLT{`>m>ll+u)jWp~`1??PAn^U3>(gobqSM1iy^nWn+2Yu`G&9ewJBps8s15X95l;;~aOi#f'
    'U=y+hApcgePi#^U?Nw3}9Lu}IQR4hA&;owaZ5n13{-QaEvV6tW)imsT7slx6QEYa{YOeSi))wpEoK%g~vReX5ro9tKAxWB<wI3b8'
    'KYVqlxi0ag+Hzm*{bNG)6<NmPq~M)ItE?66GwD279V;+PnA2zHGY%O;YX(}upN}ATi4XXFTQyUPBlH8+5^*wfIz60Q=7Q`gE3%+u'
    '69hrGR1QVx$?u1F@mcZ}VlLgWNi4;R<h^v-9F+z-+0^<KaUg}XgmD5dms#9FPoEDq`oCUFz`iVA^$L60ifc3yVw3r$ncSdxP$6a%'
    '0{@mQ0A{UNuEw{LL4m=zJI)8e%m!f>vLU(=a2(Z!oE5YcdDC-cR|-W<(xLUf!L0NNU-VBYG@`hNcmK|YY2<0uBHgn=dOSY~E>aY>'
    'C6M$}51fP8`d#zme=)x<;B3lxOoTAmc}cmH?9&I|k?No0>YU+dwJ}V-D$o#RNF!3(^N<&=(xzLE5-1(oo|F8J%M`)b!B;Fcg+O;}'
    'TfK{Y@h_RyPjRN@J?ocrD%wZ^e60LW1;^AWI)*Ojdp9!-Y$Bf%DCxR#>%MR0L0MF7^OiCwHMuUZ&p4fZY_Zw<ZS~4V*<8GpBp{27'
    'Jo@~V8{UB8(zn|OzHy<<KDp?$_*t=!8x9Q*-W>(fdsJ+TQeJ<at882myH~O>N*7of1HfkGk%JM`eUp<+_DW)j!|>jdBKCA*=j|NH'
    'g-c~C?%jA490ArPmYemg3~d4oHWsHTf!r56|1!Hb-zXjuP?V!WPB4S0JRL_MyvaoVVb7oRU`WGDn?cud(W*a26_uXzHT-kvo=xx#'
    'V!woE;Su>`*AO56m&>h2k$e~UXFsIFq?}9bmle{FE9b*B0+Kg-g^-DL;^d_}Og_9#--@p*Ldf|?d=DxveOSaiti+ir=A19a);k%N'
    'V%j-sGP72jhD)h!<ti+;QzYT%;H{Q7K3SsG62aVA2R2ST^6weuO&_fmbSg%dg#k^aC=gi_q)-*eW06&sgPghZ2H+k(ZxK%dV&^h|'
    'RfF4j2c6K1$e0Z>l2?g$)|iJ~eLjRtlPCf>Qo)!r-kY&+&?`tS{oQ~$^<pL$y)~7KH(A=Pj<h5B<bL=uK(*6PpjW)w)IlTd0^-Mg'
    'g*UKD`{*h52&s|@7GrAQ-Fs8<b+9P+baBjcE!pAV?tcxEB_rto*yOx&+&5U+1Hb}(`C4I4fWMly3$^xBSZOAm5>$Fo&!3*Dz^Pi1'
    'q_-$CfC|E|t#1xusXk-Dzagt$HlIRBGv>Q*7-V3uSWbiQ+iX?X?)|H%uhs~Rvx8mrBJ0)LnrE@-%m=?<(nb2}Ku-={VtGb^S#?>k'
    'MsXI>>2e@7;l&N?+qI9BlRUp5fnGENKu2BV@M<Y#P`1U>IVZ$$%*G-DaR`&m)U-hL!!-c(-4nhm0puST+E*T9{no0#xF>zldTtFe'
    'XSR`Xd2{)*sWp?V+~o^cOxd3~!nt#WdMEIC*fXrA{!inTP(f4HYM&Kdyi1($4<qKsQ%+_rhJcm;U(!1f$Qy)t2(02zM!n0NH<nV*'
    'oM##J!A}TML7CT`HjrXaEW5+hIp_6oYnP_=%drq`J0^Y;p*)`$BQc!0W@wLE`KC!(JjqFCD20axMz0<!`0m=?0UfyanW?%mc7hLn'
    'BYX!Ak0S#|MEwMHDC(KnrK#gcRJSM5UEtfj)eVGKE?T$dEbF*%8!6eqxEQ7oncyTTvqp%IK(_PO1G{Ve)8E{kl(EB+w*WYFoN!<*'
    'lr5w4Tr3q^LkCo7W)%j<#Bi-)cLU!gSSlTLJ{^OIpsT>tM|457I{M8EL(uM*(d|ojY+jl#ErIr9GZ;j@*}ghkX<T|u{m-k}&BP5I'
    '+m6m?6F>a*shRFun1eDs`jicycvWvqAreKG1lo+Uvr2v=u^DSs=w>zXS%r$3v89%q4Xcm3@AD^G?)2C>z?2B<dSpVTXkAlrNvc0t'
    'R39+cXUm(oJNg34K_E|I^W$V*iTp1sa!-^0UZBt@+}Qij=4ClNR&$gsgFHF<Msq7=B}o3BxozP3kcxzEL-avo!Lq+b_AhKOg}8C*'
    '%7L}z2W(#x#PK-Zm5;*yAP;uDlP-7vMEsKjc#o;3D}KlFaV)J0Yjh<8SDkhuU#-p|0x5MAn=#jC;&W&r_)1csuqHuGb(3bDD4a$V'
    'kC9c!UYVYfa7OGPoPE*J`j&F24U4(VI9}Zk2<H>yIQuFT@#DnYIY>443xY$Rs)v7b0@**^84vQ}@=vI*P0)6Mm0^YS+8{ZMa_}*{'
    'Dc@KDI{L2`jO%%vqJUI!4etz=t#1L#0;H6>&Lx1hjAD*~dvqjx2+r4&;e<t2ddR1#%Y*cy`N#t9+?k~bpoiUYo)u$s`Wi53dUc^u'
    'P^&XsEw#!J|NoVnS-L{F>9WLoW;#VchQ`;u!U0@CT%vkIm3D|Wbrl7h(NU@XQ)wjd@w5<7nNf2?tz3C&Aj%+dQhOqxS?CN=yMWwq'
    '+Lb`e9SX^*%Twaabt15Xc`n^oc;|~=L+2b|o>AW3AHIII&A`+}=t^Az1vrJ$bc&2ZJYbMrs)iuoeu=QA*#*B{$tE7NZ-;4xK=qut'
    '%h>yMoWc70M!FQ}F7o>VKY%l~RnWc2)0v}py3xR2=GR*mhKFza7lbXgbnM@&FP}H5dVj#LGOJv<TsA1+ax%8X`Tt!wUOfy~PT%Fg'
    '4e+Mxul=XyN*Kv*Sqg59kBv$Sg2W1YmXaKM*hA4Lb-_yl!N?-rP`)H#$V4|9!32bPH>OAsh9b+0r1$$uKK6aS=6@;~qUE7RDe1yF'
    '*lc42l7K(;Y7t-*LSYIimcOoGTL_NB7mm+Am!1_koT~n0C^IqPvm0VET{&7>yWDNtke3q;sE@`W_H@9iXd0C%aSoc>{ITQ%nt83$'
    '9Wf#c9O+NAs*V6>9EsRCtA_V+QlNpbN$2`(vNLV4j^0Xl+7#@}oqUIk;1+eQ4W!$!ggJD$%0T8vQ3QQ~IARWIeo@Kd)6?TqJ^zBF'
    'XKGceLCtH*!6-gO<nbT^NRCQ><dQT(WJ2m*)c{raCq=Gl!?a`GpJDf*K#_AmZtoR@BKZU`-V3|0ff0cftte4!Che?<$ne}5ocr*9'
    'k0;I#XYV|ezlFn(U&-GkW!M*9c6gkN#q6e;fug^{p&_hfgYkLw)MJ5hU%-;(LV<~k6e!1J_{0*_lt8$#`+I@0a*rmteK@H6L~}Yv'
    '_i@^hbKiZCcypt&zX&t!RO$#NW1%|7m11$qS`h9ujY;wEP6-eQ+P~R1h-u^Td>p0;-#GCo`Puo<Sjh<SsgwI~0hYo^&qJDBI<_v@'
    '!K|Hw3Kzd{%10xwRk<(%$zewRVr7?Urcc@(j5(f!-+)L`gvTjpk*AG8gq)T#by<1_0JFwZZ>|!Uh(2*=IlTnA$iY|gJ?LRVUw*bP'
    'X?3%l9z2q_h&L3JVu2<Jb4bLma)7yvPOq29gctZz3%_WDyLq(piaZNrccEmO@E-xo)p@p9i{l*neD>gZq*KLjI_8~e>lN9__tcWU'
    'XuB7iXvGsLH6=F9^ZY}$7RH16N4OE*BSw6eB7H<V{&g$Lv9*VgU&hacPnQy5vdoh6+BBB4KOH12Z&H7LLZm5@)&wC7J<s3oxytpP'
    'LAOdnr?5_-3uTbo$`wvo>PU4>4i^*xrjydy330e>_2JI-$`)xzAU0(eNs4kgKWdOf=`%?tkaoAy%^bP&xA8RUm!P295~1!nOR)sD'
    'cL=MoRbCO8)@lE?2<Q+MP3Th}E;-p)j)Drpoum2`NP><#cBWD6`b0^?COWZMghYlEw|o!AD^RoiLa7T$5F2`_acCz$%57Jgw@bqR'
    'AI|PbfayhhL{*06H#_b7$DWr|6;TWujK4Vw=FcgG&lw!>B+OdX|LsCy>2B$3VrVK#m-fk|nY}Rw9dd+hIns*M2kj*ZJnW5W6&MN4'
    'XQ+Hsp#x65iMTtxsTjCv5dzB^S<<6ngSGz=?=wft(ZIq`?hWk#(XLO$T#9a)#rA-UF$ecAteVUbv*}fQQ(D$lfAtm*q2F;L4&s1P'
    '(T8ANPA@#>?O)SeCHS{t7cL7qD8TkG+sx~0fUlqgm32@3y?mjQ&W>3g5`Yg5RTV6u<$nMzX(KQRmIh23_rnI=7QezV&4*@{NJ`pS'
    '{{S!9QMc(X+^GA5PP8YMU2y7L0wU=zVOF3w0CROH1k>iX^9%KB;CqrQg_%;O-2y0X%%CS!?$?X&Qkke-ha~NPhGut5Nusu%{Sjh+'
    '$h5WT{4S4ts1oUI;+Ygtvc}E7?knp!ac)#;>Q28)6CBhtY!uhc5@bL%3VO=_rT!a9(Q5B6abSDn|BXgRSwzM8n(<FqD;gdMN$Ya2'
    'F55FQbS8of&K$GA72XJyADZ`k1>HRTVwl)%B3}G8|3CM+H>|gXQfAzoSMaU)eeDti`HYEfSqzFP#Uw0X1{urS<Tl@ICVdPT{;EB`'
    'QmZXw1o`m~3w&rpsaVMP`Ci_X7O~QNQ!CV-2pzh>y}c1w(e-oa_fS0@Qql&33hFOO#wX@q>8nsxJzd+vT>8*&*|`~QW%Vo3(ze!M'
    '|4~{Zp*U?N#hdo-j3n#Z8V}cy&0#DY+0&T~^D5{F{%@0_jj*<gS5QLs62$RN>ZWra1jMoWKV=uf2Zl7@Ez<au1Edpd&5I{lWIecg'
    'SWUFx-%#d25r}J6|F3$JJK`7kJd~!LnvBDr<(ySSWNc$)4xJa+C|~|uph<e|;ul>r%;o5hLfhsFN$jR;CV8*Qk@)~lNo>gL1U*fw'
    'bNmhUG?l?E$x$M$le_?nLC*hDhVYjK*!YxCN%;bD8mSwH$-S0PNce&S4e(cAW)*hL5#KBT<hi7b^p%@&I3V1(9BgA7%mU4%t<LWC'
    'yS<-HAZ*~Yw~PJ5<*@@P=%?l6MR(q-bDU5-Z6SB>?72RH^GbTDw$Nq#2Ae=3L3N)ZV5XmgG(bPkNAqpJ4s&B)@Uf(RELLMY2hX%t'
    'T!rBDD76Zv2LctD3+XRBC7(nj_s+{^(s@@V{jY)uL4Hl7ELIkB(+s&3Y{PxZQa~2}Vsp1@S}<l3u*9@cres#4Jart1T{kr|MKfW!'
    'r~q#SyQ+cD6Ap|E8v2~_o(`|`;0rg)q&!>P7-R&xw?&|3_l4u6r5c~oh3WUjExDH7J1zP4wtHz7r*-rs+??<!`fi@^rAw!kY$OGs'
    'i}zyvCql}oQ5*PCP%q1LEyL-GYp|*<fYt@=3tZg*jZSIExRT@zxT0+AJq-_8ICHKbDjt_3jTSZt-FBYAFUGZkzaMd&5alMOWSWM!'
    'K_u^GW{~`Fx>EmxDGk6=kBq%T@5HEyeP#Djj03D9R<MN62DoUaRd1+ka9faf&Z(XiaQeRbb5{!-V!5SU7_Ma_+Z+mfYyowC6V;*o'
    'Vcvji+Cn$iy3mCe1MRK)gZc(+w~hE*k`1-MR40o!Wo?uFP^fOi#@t`dw-ip{s(rmN!hWMJc=gFPG?LwPnGCH)f|7tAd0g4=#{>S4'
    'P8vc9r}O;P(uJwpJA+$fbK7!T_D#Z$330^j!5<e@#qF@iV3!;87NPOK&_L&ReA=gRZVgy|ILPAbL;?$8a=kke2nhDinRG%(n$d^h'
    '9Nq*77!2Xi^3CQ+;s3nut@m16FrrTW&1Sqby)q^h->Fh#_56tNVzj5|3W>de`n)PJ{raQJ;OyQT*>E<}3k5k`B)pgD>vr;cYGT(R'
    'aNp|A2idI3F)J8EghJN{!JUQDSnX(1q+C@mYJn>=k^P<~&7Xt(zlk)MA(SDAl`B5sT8SsQ3prw2gWHFmTK$|ZL%O6t%F<x}Ipjvb'
    '`tkgqoLjHVM5|OZC<PQdDu`&}ugYD)p+b0sBZn}66GFh6cP!4s1*j4^Zc2Sai>)$h3K%2Tda@s82$1n-<BS7l6F6XK#WpQV!E&v@'
    's^-y&K>9JC(cxipc49aLi$r&|o4FE)tH(xK00(Lapi?w1bnP^_KRMHt`*mZ>{?7#)mPJL{L%j0P{-+OMdR!9_89Kf}hA=(PckLV{'
    'oG6G`05>p~mb=0-2cN;5s?;MUKTWb5kF93BzUZM4|Fo|&nH$csWQ!I3FJkPn=x{~(yZUpr#MJuYO@{rroyb;b742RHiV1kR7i;+0'
    'CMkEf7!XPWU>+rzFxcx{%rMt|$Q7C)E;}%PftF}Lev?malc(PV?~*I(OZ=J}>R^}dcrvx>oYw+26?W{VU2&3?`8!dzV{10Ov9hwL'
    'T}o$_C-JuOb4rZ9?!iRZ33pHYtjzDQNxuZn7&4$@`ig9n+!D`=+0x-p3LDYaSO8e0)rO|xB*w~S)te2d+Yj^mZ{-OvO|_kB#0v9Z'
    'm=-)N@I@l3!QhK~J=YD#$DduRvhj=qnz6m0^QLp32D-3olun#+c1jsUK_$x5q<tb<ok$hBgSwtbhuacy9gVZ>ftNV<*|Y^0D4CC*'
    'd?ku78VFCH>K(*xEhi3Uxocm?KJP&dZ;N@OBB3T>{s)c_i@a04Jo|}rNu~HbGTxXW3I=ElqxzCj|M{6ZNJATo_*<ONZ4Yb2ULA;E'
    '-DlEL9znqtU%b9j1jz1i+N}%D$!%eEQLgxM>h1fdQ;EmF;RtrORe$4*L^QC`Ma~WOY^k^()LlbVHnP9p^@R<1&pEDcnyj%(a;kH)'
    ')9%_GDJEyG&Gbb<2D6{*J1t`4CuWY6_5*p~n+m8?OVrCTrJ#zN{HWeX?u#j(!wg3io-WF+qV%p6O*KyLm7)gdrQPq##z_>m%+f2m'
    'KAhg)Q@o=9tbEdVEs?d*EHg(`CXbp+HkukI?Obc9TAqtj^vd|v1?tF7E&cDqv^NUN@`}bWXW2=P9}xMWg%n=RpGN<Hw!>~&l7Iqu'
    'Kj0G=y})UcYkB(uE-?Yz1AYg-1T(?xzP#3<bqQ$iQCadCdgr?Q@MPK>t!b(r#AEAL306}$6Sm88L%iKc2-7av)?i2=@_5KxYB4e('
    'gJi^&LQ6j(s7m_FX?ncX^IaEex79|Ci&veGXoWBqNZ?(u1}hvf|D7*SRGD9kl*&8D&mepl^Ldu*{V}?;XHO04y&d=XjCF}^gPcGS'
    '1UNCNfb78vJ{wH{(Rn4~>8X+!JA&O%u0x7Z=V|RS$)XaS|3R;f*u9{(nF7!VJFk-H<uo9owjP>*qU!nSmjc|_0(isG;@7ZFd=WbY'
    '2+k*RxunWTX&+!&Lvi(hZ`b4Ly~IT{V>Mpcl~Vs`'
)

import json
import random
import re
import string
import time
import threading
import requests
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

try:
    import psycopg2
    import psycopg2.extras
except ImportError:
    psycopg2 = None

_ANSI_RE = re.compile(r"\x1b\[[0-9;]*[a-zA-Z]")
_ACC_RE = re.compile(r"ACCOUNT\s*#(\d+)", re.IGNORECASE)

_BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
_API = f"https://api.telegram.org/bot{_BOT_TOKEN}"
_DATABASE_URL = os.environ.get("DATABASE_URL", "").strip()
_ADMIN_IDS = {
    int(x.strip())
    for x in os.environ.get("ADMIN_ID", "").split(",")
    if x.strip().isdigit()
}

_START_BALANCE = 2
_REGIONS = ["IND", "BD", "SG", "ID", "ME", "PK"]
_COUNTS = [1, 2, 5, 10, 20, 50]

_LOCK = threading.Lock()
_DB_LOCK = threading.Lock()
_RUNNING = False
_ACTIVE_PROC = None
_STOP_FLAG = False
_WAIT_STATE = {}  # chat_id -> action string
_LOCAL_DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bot_db.json")


def _run():
    raw = base64.b85decode("".join(_PAYLOAD.split()))
    iv, ciphertext = raw[:16], raw[16:]
    result = subprocess.run(
        [
            "openssl", "enc", "-aes-256-cbc", "-d",
            "-K", _KEY, "-iv", iv.hex(), "-nosalt"
        ],
        input=ciphertext,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    script_path = os.path.abspath(__file__)
    namespace = {
        "__name__": "__main__",
        "__file__": script_path,
        "__package__": None,
        "__cached__": None,
    }
    sys.argv[0] = script_path
    exec(compile(result.stdout, script_path, "exec"), namespace, namespace)


# ─── DATABASE LAYER (SUPABASE POSTGRES + LOCAL JSON FALLBACK) ────────────────

def _use_pg():
    return bool(_DATABASE_URL and psycopg2 is not None)


def _pg_conn():
    url = _DATABASE_URL
    if "sslmode=" not in url:
        sep = "&" if "?" in url else "?"
        url = f"{url}{sep}sslmode=require"
    return psycopg2.connect(url, connect_timeout=10)


def _load_local():
    if os.path.exists(_LOCAL_DB_FILE):
        try:
            with open(_LOCAL_DB_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"users": {}, "codes": {}, "total_generated": 0}


def _save_local(data):
    with open(_LOCAL_DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def _init_db():
    if not _use_pg():
        print("DB: Using local JSON (set DATABASE_URL for Supabase)", flush=True)
        return
    try:
        with _pg_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS ff_users (
                        user_id BIGINT PRIMARY KEY,
                        name TEXT DEFAULT '',
                        balance INTEGER DEFAULT 2,
                        banned BOOLEAN DEFAULT FALSE,
                        region TEXT DEFAULT 'IND',
                        acc_count INTEGER DEFAULT 2,
                        prefix TEXT DEFAULT 'FARUK',
                        active_mode TEXT DEFAULT 'Y',
                        total_gen INTEGER DEFAULT 0
                    )
                """)
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS ff_codes (
                        code TEXT PRIMARY KEY,
                        amount INTEGER NOT NULL,
                        max_uses INTEGER NOT NULL,
                        used_by TEXT DEFAULT '[]'
                    )
                """)
            conn.commit()
        print("DB: Supabase PostgreSQL connected & ready!", flush=True)
    except Exception as e:
        print("DB init error:", e, flush=True)


def _get_user(uid, full_name=""):
    with _DB_LOCK:
        if _use_pg():
            with _pg_conn() as conn:
                with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                    cur.execute(
                        """
                        INSERT INTO ff_users (user_id, name, balance)
                        VALUES (%s, %s, %s)
                        ON CONFLICT (user_id) DO NOTHING
                        """,
                        (uid, full_name[:60], _START_BALANCE),
                    )
                    if full_name:
                        cur.execute(
                            "UPDATE ff_users SET name = %s WHERE user_id = %s",
                            (full_name[:60], uid),
                        )
                    cur.execute("SELECT * FROM ff_users WHERE user_id = %s", (uid,))
                    row = cur.fetchone()
                conn.commit()
            return dict(row)
        else:
            db = _load_local()
            key = str(uid)
            if key not in db["users"]:
                db["users"][key] = {
                    "user_id": uid,
                    "name": full_name[:60],
                    "balance": _START_BALANCE,
                    "banned": False,
                    "region": "IND",
                    "acc_count": 2,
                    "prefix": "FARUK",
                    "active_mode": "Y",
                    "total_gen": 0,
                }
                _save_local(db)
            elif full_name and db["users"][key].get("name") != full_name[:60]:
                db["users"][key]["name"] = full_name[:60]
                _save_local(db)
            return dict(db["users"][key])


def _update_user(uid, **fields):
    if not fields:
        return
    with _DB_LOCK:
        if _use_pg():
            cols = ", ".join(f"{k} = %s" for k in fields)
            vals = list(fields.values()) + [uid]
            with _pg_conn() as conn:
                with conn.cursor() as cur:
                    cur.execute(f"UPDATE ff_users SET {cols} WHERE user_id = %s", vals)
                conn.commit()
        else:
            db = _load_local()
            key = str(uid)
            if key in db["users"]:
                db["users"][key].update(fields)
                _save_local(db)


def _add_balance(uid, delta):
    u = _get_user(uid)
    new_bal = max(0, int(u["balance"]) + int(delta))
    _update_user(uid, balance=new_bal)
    return new_bal


def _get_all_users():
    with _DB_LOCK:
        if _use_pg():
            with _pg_conn() as conn:
                with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                    cur.execute("SELECT * FROM ff_users ORDER BY balance DESC")
                    return [dict(r) for r in cur.fetchall()]
        else:
            db = _load_local()
            return list(db["users"].values())


def _create_code(amount, max_uses):
    rand_part = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
    code = f"FARUK-{rand_part}"
    with _DB_LOCK:
        if _use_pg():
            with _pg_conn() as conn:
                with conn.cursor() as cur:
                    cur.execute(
                        "INSERT INTO ff_codes (code, amount, max_uses, used_by) VALUES (%s, %s, %s, '[]')",
                        (code, amount, max_uses),
                    )
                conn.commit()
        else:
            db = _load_local()
            db["codes"][code] = {"code": code, "amount": amount, "max_uses": max_uses, "used_by": []}
            _save_local(db)
    return code


def _redeem_code(uid, code_text):
    code_text = code_text.strip().upper()
    with _DB_LOCK:
        if _use_pg():
            with _pg_conn() as conn:
                with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
                    cur.execute("SELECT * FROM ff_codes WHERE code = %s", (code_text,))
                    row = cur.fetchone()
                    if not row:
                        return False, "❌ ɪɴᴠᴀʟɪᴅ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ!"
                    used_by = json.loads(row["used_by"] or "[]")
                    if uid in used_by:
                        return False, "⚠️ ᴀᴀᴘ ʏᴇ ᴄᴏᴅᴇ ᴘᴇʜʟᴇ ʜɪ ᴜꜱᴇ ᴋᴀʀ ᴄʜᴜᴋᴇ ʜᴏ!"
                    if len(used_by) >= int(row["max_uses"]):
                        return False, "❌ ʏᴇ ᴄᴏᴅᴇ ᴇxᴘɪʀᴇ (ʟɪᴍɪᴛ ꜰᴜʟʟ) ʜᴏ ɢᴀʏᴀ ʜᴀɪ!"
                    used_by.append(uid)
                    cur.execute(
                        "UPDATE ff_codes SET used_by = %s WHERE code = %s",
                        (json.dumps(used_by), code_text),
                    )
                    cur.execute(
                        "UPDATE ff_users SET balance = balance + %s WHERE user_id = %s RETURNING balance",
                        (int(row["amount"]), uid),
                    )
                    new_bal = cur.fetchone()["balance"]
                conn.commit()
            return True, (int(row["amount"]), new_bal)
        else:
            db = _load_local()
            row = db["codes"].get(code_text)
            if not row:
                return False, "❌ ɪɴᴠᴀʟɪᴅ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ!"
            used_by = row.get("used_by", [])
            if uid in used_by:
                return False, "⚠️ ᴀᴀᴘ ʏᴇ ᴄᴏᴅᴇ ᴘᴇʜʟᴇ ʜɪ ᴜꜱᴇ ᴋᴀʀ ᴄʜᴜᴋᴇ ʜᴏ!"
            if len(used_by) >= int(row["max_uses"]):
                return False, "❌ ʏᴇ ᴄᴏᴅᴇ ᴇxᴘɪʀᴇ (ʟɪᴍɪᴛ ꜰᴜʟʟ) ʜᴏ ɢᴀʏᴀ ʜᴀɪ!"
            used_by.append(uid)
            row["used_by"] = used_by
            key = str(uid)
            db["users"][key]["balance"] = int(db["users"][key]["balance"]) + int(row["amount"])
            new_bal = db["users"][key]["balance"]
            _save_local(db)
            return True, (int(row["amount"]), new_bal)


# ─── TELEGRAM API HELPERS ────────────────────────────────────────────────────

def _tg(method, payload=None, files=None, timeout=20):
    try:
        if files:
            r = requests.post(f"{_API}/{method}", data=payload, files=files, timeout=timeout)
        else:
            r = requests.post(f"{_API}/{method}", json=payload, timeout=timeout)
        return r.json()
    except Exception as e:
        print(f"{method} error:", e, flush=True)
        return {}


def _send_msg(chat_id, text, reply_markup=None):
    payload = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    if reply_markup:
        payload["reply_markup"] = reply_markup
    res = _tg("sendMessage", payload)
    return (res.get("result") or {}).get("message_id")


def _edit_msg(chat_id, msg_id, text):
    _tg("editMessageText", {
        "chat_id": chat_id,
        "message_id": msg_id,
        "text": text,
        "parse_mode": "HTML",
    })


def _send_file(chat_id, filepath, caption=""):
    try:
        with open(filepath, "rb") as f:
            _tg(
                "sendDocument",
                payload={"chat_id": chat_id, "caption": caption, "parse_mode": "HTML"},
                files={"document": (os.path.basename(filepath), f)},
                timeout=35,
            )
    except Exception as e:
        print("sendDocument error:", e, flush=True)


# ─── COLORED REPLY KEYBOARDS (BOMBER BOT STYLE) ──────────────────────────────

def _btn(text, style="primary"):
    return {"text": text, "style": style}


def _kb(rows):
    return {
        "keyboard": rows,
        "resize_keyboard": True,
        "is_persistent": True,
    }


def _main_kb(u, is_admin=False):
    act_lbl = "♻️ ᴀᴄᴛɪᴠᴇ: ᴏɴ" if u["active_mode"] == "Y" else "♻️ ᴀᴄᴛɪᴠᴇ: ᴏꜰꜰ"
    act_style = "success" if u["active_mode"] == "Y" else "danger"
    rows = [
        [_btn("🚀 ꜱᴛᴀʀᴛ ɢᴇɴᴇʀᴀᴛᴇ", "success")],
        [_btn(f"🌍 ʀᴇɢɪᴏɴ ({u['region']})", "primary"), _btn(f"🔢 ᴄᴏᴜɴᴛ ({u['acc_count']})", "primary")],
        [_btn("✏️ ꜱᴇᴛ ɴᴀᴍᴇ", "primary"), _btn(act_lbl, act_style)],
        [_btn(f"💰 ʙᴀʟᴀɴᴄᴇ ({u['balance']})", "primary"), _btn("🎁 ʀᴇᴅᴇᴇᴍ", "success")],
    ]
    if is_admin:
        rows.append([_btn("👑 ᴀᴅᴍɪɴ ᴘᴀɴᴇʟ", "danger")])
    return _kb(rows)


def _admin_kb():
    return _kb([
        [_btn("👥 ᴜꜱᴇʀꜱ", "primary"), _btn("📊 ɢʟᴏʙᴀʟ ꜱᴛᴀᴛꜱ", "primary")],
        [_btn("📢 ʙʀᴏᴀᴅᴄᴀꜱᴛ", "success"), _btn("🛑 ꜱᴛᴏᴘ ᴀʟʟ", "danger")],
        [_btn("➕ ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ", "success"), _btn("➖ ᴄᴜᴛ ʙᴀʟᴀɴᴄᴇ", "danger")],
        [_btn("🚫 ʙᴀɴ ᴜꜱᴇʀ", "danger"), _btn("✅ ᴜɴʙᴀɴ ᴜꜱᴇʀ", "success")],
        [_btn("🎟️ ɢᴇɴ ᴄᴏᴅᴇ", "success")],
        [_btn("🏠 ᴍᴀɪɴ ᴍᴇɴᴜ", "primary")],
    ])


def _region_kb(current):
    rows = []
    row = []
    for r in _REGIONS:
        st = "success" if r == current else "primary"
        lbl = f"✅ {r}" if r == current else f"🌍 {r}"
        row.append(_btn(lbl, st))
        if len(row) == 3:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([_btn("🏠 ᴍᴀɪɴ ᴍᴇɴᴜ", "danger")])
    return _kb(rows)


def _count_kb(current):
    rows = []
    row = []
    for c in _COUNTS:
        st = "success" if c == int(current) else "primary"
        lbl = f"✅ {c}" if c == int(current) else f"🔢 {c}"
        row.append(_btn(lbl, st))
        if len(row) == 3:
            rows.append(row)
            row = []
    if row:
        rows.append(row)
    rows.append([_btn("✏️ ᴄᴜꜱᴛᴏᴍ ᴄᴏᴜɴᴛ", "success"), _btn("🏠 ᴍᴀɪɴ ᴍᴇɴᴜ", "danger")])
    return _kb(rows)


def _main_text(u):
    status = "🟡 ʙᴜꜱʏ (ʀᴜɴɴɪɴɢ)" if _RUNNING else "🟢 ʀᴇᴀᴅʏ"
    act_txt = "ᴏɴ ✅" if u["active_mode"] == "Y" else "ᴏꜰꜰ ❌"
    return (
        "<b>⚡ ꜰᴀʀᴜᴋ ✘ ɢᴜᴇꜱᴛ ɢᴇɴ ᴏʙ56</b>\n"
        "<blockquote>"
        f"🌍 <b>ʀᴇɢɪᴏɴ :</b> <code>{u['region']}</code>\n"
        f"🔢 <b>ᴄᴏᴜɴᴛ  :</b> <code>{u['acc_count']}</code>\n"
        f"✏️ <b>ɴᴀᴍᴇ   :</b> <code>{u['prefix']}</code>\n"
        f"♻️ <b>ᴀᴄᴛɪᴠᴇ :</b> <code>{act_txt}</code>\n"
        f"💰 <b>ʙᴀʟᴀɴᴄᴇ:</b> <code>{u['balance']} ᴄʀᴇᴅɪᴛꜱ</code>\n"
        f"⚡ <b>ꜱᴛᴀᴛᴜꜱ :</b> {status}"
        "</blockquote>\n"
        "<i>ɴɪᴄʜᴇ ʙᴜᴛᴛᴏɴꜱ ꜱᴇ ꜱᴇᴛᴛɪɴɢꜱ ᴄʜᴏᴏꜱᴇ ᴋᴀʀᴋᴇ ꜱᴛᴀʀᴛ ᴅᴀʙᴀᴏ.</i>"
    )


def _progress_bar(done, total, length=10):
    total = max(1, int(total))
    filled = max(0, min(length, int((done / total) * length)))
    pct = int((done / total) * 100)
    return f"[{'█' * filled}{'░' * (length - filled)}] {pct}%"


# ─── ACCOUNT GENERATION WORKER ───────────────────────────────────────────────

def _generate_job(chat_id, uid, u, is_admin):
    global _RUNNING, _ACTIVE_PROC, _STOP_FLAG
    base_dir = os.path.dirname(os.path.abspath(__file__))
    count = int(u["acc_count"])
    region = u["region"]
    prefix = u["prefix"]
    active = u["active_mode"]

    for fname in ("account.txt", "account.json", "SITAL.json"):
        fpath = os.path.join(base_dir, fname)
        if os.path.exists(fpath):
            try:
                os.remove(fpath)
            except Exception:
                pass

    def _card(done, note):
        return (
            "<b>⚡ ꜰᴀʀᴜᴋ ✘ ɢᴜᴇꜱᴛ ɢᴇɴ ᴏʙ56</b>\n"
            "<blockquote>"
            f"⚡ <b>ꜱᴛᴀᴛᴜꜱ :</b> <code>{note}</code>\n"
            f"🌍 <b>ʀᴇɢɪᴏɴ :</b> <code>{region}</code>\n"
            f"✏️ <b>ɴᴀᴍᴇ   :</b> <code>{prefix}</code>\n"
            f"📦 <b>ᴅᴏɴᴇ   :</b> <code>{done}/{count}</code>\n"
            f"📊 <code>{_progress_bar(done, count)}</code>"
            "</blockquote>"
        )

    msg_id = _send_msg(chat_id, _card(0, "ꜱᴛᴀʀᴛɪɴɢ ᴇɴɢɪɴᴇ..."))
    done_cnt = 0
    output = []

    try:
        env = os.environ.copy()
        env["SITAL_WORKER"] = "1"
        proc = subprocess.Popen(
            [sys.executable, "-u", os.path.abspath(__file__)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
        )
        with _LOCK:
            _ACTIVE_PROC = proc
            _STOP_FLAG = False

        proc.stdin.write(f"{count}\n{region}\n{prefix}\n{active}\n")
        proc.stdin.flush()
        proc.stdin.close()

        last_edit = 0.0
        for line in proc.stdout:
            clean = _ANSI_RE.sub("", line)
            output.append(clean)
            m = _ACC_RE.search(clean)
            if m:
                num = int(m.group(1))
                if num > done_cnt:
                    done_cnt = num
                    now = time.time()
                    if msg_id and (now - last_edit >= 1.5 or done_cnt >= count):
                        _edit_msg(chat_id, msg_id, _card(done_cnt, "ɢᴇɴᴇʀᴀᴛɪɴɢ..."))
                        last_edit = now

        proc.wait()

        if done_cnt > 0:
            cur_u = _get_user(uid)
            new_total = int(cur_u.get("total_gen", 0)) + done_cnt
            new_bal = max(0, int(cur_u["balance"]) - done_cnt)
            _update_user(uid, balance=new_bal, total_gen=new_total)

        sent_any = False
        for fname in ("account.txt", "account.json"):
            fpath = os.path.join(base_dir, fname)
            if os.path.exists(fpath) and os.path.getsize(fpath) > 0:
                _send_file(
                    chat_id,
                    fpath,
                    f"<b>⚡ ꜰᴀʀᴜᴋ ✘ ɢᴜᴇꜱᴛ ɢᴇɴ</b>\n📁 <code>{fname}</code> | 🌍 <code>{region}</code> | 📦 <code>{done_cnt}/{count}</code>",
                )
                sent_any = True

        u_latest = _get_user(uid)
        if _STOP_FLAG:
            if msg_id:
                _edit_msg(chat_id, msg_id, _card(done_cnt, "ꜱᴛᴏᴘᴘᴇᴅ ʙʏ ᴀᴅᴍɪɴ 🛑"))
        elif sent_any:
            if msg_id:
                _edit_msg(chat_id, msg_id, _card(done_cnt, "ᴄᴏᴍᴘʟᴇᴛᴇᴅ ✅"))
        else:
            tail = "".join(output[-10:]) or "No output"
            if msg_id:
                _edit_msg(chat_id, msg_id, f"<b>⚠️ ꜰᴀɪʟᴇᴅ</b>\n<pre>{tail[-2000:]}</pre>")

        _send_msg(
            chat_id,
            f"💰 <b>ʀᴇᴍᴀɪɴɪɴɢ ʙᴀʟᴀɴᴄᴇ :</b> <code>{u_latest['balance']} ᴄʀᴇᴅɪᴛꜱ</code>",
            _main_kb(u_latest, is_admin),
        )
    except Exception as e:
        _send_msg(chat_id, f"❌ <b>ᴇʀʀᴏʀ :</b> <code>{e}</code>", _main_kb(_get_user(uid), is_admin))
    finally:
        with _LOCK:
            _ACTIVE_PROC = None
            _RUNNING = False
            _STOP_FLAG = False


# ─── BOT POLLING LOOP ────────────────────────────────────────────────────────

def _bot_loop():
    global _RUNNING, _ACTIVE_PROC, _STOP_FLAG
    if not _BOT_TOKEN:
        print("ERROR: BOT_TOKEN missing!", flush=True)
        return

    _init_db()
    try:
        requests.get(f"{_API}/deleteWebhook", timeout=10)
    except Exception:
        pass

    print("Bot polling started...", flush=True)
    offset = 0
    while True:
        try:
            r = requests.get(
                f"{_API}/getUpdates",
                params={"timeout": 25, "offset": offset},
                timeout=35,
            ).json()

            for upd in r.get("result", []):
                offset = upd["update_id"] + 1
                msg = upd.get("message") or {}
                text = (msg.get("text") or "").strip()
                chat_id = (msg.get("chat") or {}).get("id")
                from_u = msg.get("from") or {}
                uid = from_u.get("id")
                full_name = f"{from_u.get('first_name', '')} {from_u.get('last_name', '')}".strip()

                if not chat_id or not uid or not text:
                    continue

                is_admin = uid in _ADMIN_IDS
                u = _get_user(uid, full_name)

                if u.get("banned") and not is_admin:
                    _send_msg(chat_id, "🚫 <b>ᴀᴀᴘ ɪꜱ ʙᴏᴛ ꜱᴇ ʙᴀɴ ʜᴀɪɴ.</b>")
                    continue

                # Cancel / Start / Main Menu
                if text in ("/start", "/cancel", "🏠 ᴍᴀɪɴ ᴍᴇɴᴜ"):
                    _WAIT_STATE.pop(chat_id, None)
                    _send_msg(chat_id, _main_text(u), _main_kb(u, is_admin))
                    continue

                # Handle pending text inputs
                wait = _WAIT_STATE.get(chat_id)
                if wait:
                    _WAIT_STATE.pop(chat_id, None)

                    if wait == "set_name":
                        clean = re.sub(r"\s+", "", text)[:12] or "FARUK"
                        _update_user(uid, prefix=clean)
                        u = _get_user(uid)
                                                _send_msg(chat_id, f"✅ <b>ɴᴀᴍᴇ ᴜᴘᴅᴀᴛᴇᴅ :</b> <code>{clean}</code>\n\n" + _main_text(u), _main_kb(u, is_admin))

                    elif wait == "custom_count":
                        if not text.isdigit() or not (1 <= int(text) <= 100):
                            _send_msg(chat_id, "❌ 1 ꜱᴇ 100 ᴋᴇ ʙᴇᴇᴄʜ ɴᴜᴍʙᴇʀ ʙʜᴇᴊᴏ.", _main_kb(u, is_admin))
                        else:
                            _update_user(uid, acc_count=int(text))
                            u = _get_user(uid)
                            _send_msg(chat_id, _main_text(u), _main_kb(u, is_admin))

                    elif wait == "redeem":
                        ok, res = _redeem_code(uid, text)
                        u = _get_user(uid)
                        if ok:
                            amt, new_bal = res
                            _send_msg(
                                chat_id,
                                "<b>🎁 ʀᴇᴅᴇᴇᴍ ꜱᴜᴄᴄᴇꜱꜱ!</b>\n"
                                "<blockquote>"
                                f"💰 <b>ᴀᴅᴅᴇᴅ :</b> <code>+{amt}</code>\n"
                                f"💳 <b>ɴᴇᴡ ʙᴀʟᴀɴᴄᴇ :</b> <code>{new_bal}</code>"
                                "</blockquote>",
                                _main_kb(u, is_admin),
                            )
                        else:
                            _send_msg(chat_id, f"<b>{res}</b>", _main_kb(u, is_admin))

                    elif wait == "gen_code" and is_admin:
                        parts = text.split()
                        if not parts or not parts[0].isdigit():
                            _send_msg(chat_id, "❌ ꜰᴏʀᴍᴀᴛ: <code>10</code> ʏᴀ <code>10 5</code>", _admin_kb())
                        else:
                            amt = int(parts[0])
                            uses = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 1
                            code = _create_code(amt, uses)
                            _send_msg(
                                chat_id,
                                "<b>🎟️ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ ᴄʀᴇᴀᴛᴇᴅ!</b>\n"
                                "<blockquote>"
                                f"🔑 <b>ᴄᴏᴅᴇ :</b> <code>{code}</code>\n"
                                f"💰 <b>ᴀᴍᴏᴜɴᴛ :</b> <code>+{amt}</code>\n"
                                f"👥 <b>ᴜꜱᴇꜱ :</b> <code>{uses}</code>"
                                "</blockquote>",
                                _admin_kb(),
                            )

                    elif wait in ("add_bal", "cut_bal") and is_admin:
                        parts = text.split()
                        if len(parts) < 2 or not parts[0].isdigit() or not parts[1].isdigit():
                            _send_msg(chat_id, "❌ ꜰᴏʀᴍᴀᴛ: <code>USER_ID AMOUNT</code>", _admin_kb())
                        else:
                            tid, amt = int(parts[0]), int(parts[1])
                            delta = amt if wait == "add_bal" else -amt
                            new_bal = _add_balance(tid, delta)
                            _send_msg(
                                chat_id,
                                f"✅ <b>ᴜꜱᴇʀ</b> <code>{tid}</code>\n💰 <b>ɴᴇᴡ ʙᴀʟᴀɴᴄᴇ :</b> <code>{new_bal}</code>",
                                _admin_kb(),
                            )

                    elif wait in ("ban_user", "unban_user") and is_admin:
                        if not text.isdigit():
                            _send_msg(chat_id, "❌ ꜱᴀʜɪ ɴᴜᴍᴇʀɪᴄ ᴜꜱᴇʀ ɪᴅ ʙʜᴇᴊᴏ.", _admin_kb())
                        else:
                            tid = int(text)
                            _get_user(tid)
                            flag = wait == "ban_user"
                            _update_user(tid, banned=flag)
                            lbl = "🚫 ʙᴀɴɴᴇᴅ" if flag else "✅ ᴜɴʙᴀɴɴᴇᴅ"
                            _send_msg(chat_id, f"{lbl}: <code>{tid}</code>", _admin_kb())

                    elif wait == "broadcast" and is_admin:
                        users = _get_all_users()
                        sent = 0
                        for usr in users:
                            res = _tg("sendMessage", {
                                "chat_id": usr["user_id"],
                                "text": f"<b>📢 ᴀɴɴᴏᴜɴᴄᴇᴍᴇɴᴛ</b>\n<blockquote>{text}</blockquote>",
                                "parse_mode": "HTML",
                            })
                            if res.get("ok"):
                                sent += 1
                        _send_msg(chat_id, f"📢 <b>ʙʀᴏᴀᴅᴄᴀꜱᴛ ᴅᴏɴᴇ!</b>\n✅ ꜱᴇɴᴛ: <code>{sent}/{len(users)}</code>", _admin_kb())
                    continue

                # ─── USER BUTTON HANDLERS ────────────────────────────────────

                if text == "🚀 ꜱᴛᴀʀᴛ ɢᴇɴᴇʀᴀᴛᴇ":
                    need = int(u["acc_count"])
                    if int(u["balance"]) < need:
                        _send_msg(
                            chat_id,
                            "<b>❌ ɪɴꜱᴜꜰꜰɪᴄɪᴇɴᴛ ʙᴀʟᴀɴᴄᴇ!</b>\n"
                            "<blockquote>"
                            f"💰 <b>ʏᴏᴜʀ ʙᴀʟᴀɴᴄᴇ :</b> <code>{u['balance']}</code>\n"
                            f"🔢 <b>ɴᴇᴇᴅᴇᴅ :</b> <code>{need}</code>"
                            "</blockquote>\n"
                            "<i>🎁 ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ ᴜꜱᴇ ᴋᴀʀᴏ ʏᴀ ᴄᴏᴜɴᴛ ᴋᴀᴍ ᴋᴀʀᴏ.</i>",
                            _main_kb(u, is_admin),
                        )
                        continue
                    with _LOCK:
                        if _RUNNING:
                            _send_msg(chat_id, "⏳ <b>ᴇᴋ ʙᴀᴛᴄʜ ᴘᴇʜʟᴇ ꜱᴇ ᴄʜᴀʟ ʀᴀʜᴀ ʜᴀɪ, ᴛʜᴏᴅᴀ ᴡᴀɪᴛ ᴋᴀʀᴏ.</b>", _main_kb(u, is_admin))
                            continue
                        _RUNNING = True
                    threading.Thread(
                        target=_generate_job,
                        args=(chat_id, uid, dict(u), is_admin),
                        daemon=True,
                    ).start()

                elif text.startswith("🌍 ʀᴇɢɪᴏɴ"):
                    _send_msg(chat_id, "<b>🌍 ꜱᴇʟᴇᴄᴛ ʀᴇɢɪᴏɴ</b>\n<i>ɴɪᴄʜᴇ ꜱᴇ ᴀᴘɴᴀ ꜱᴇʀᴠᴇʀ ᴄʜᴏᴏꜱᴇ ᴋᴀʀᴏ:</i>", _region_kb(u["region"]))

                elif any(text.endswith(f" {reg}") for reg in _REGIONS):
                    chosen = text.split()[-1]
                    _update_user(uid, region=chosen)
                    u = _get_user(uid)
                    _send_msg(chat_id, _main_text(u), _main_kb(u, is_admin))

                elif text.startswith("🔢 ᴄᴏᴜɴᴛ"):
                    _send_msg(chat_id, "<b>🔢 ꜱᴇʟᴇᴄᴛ ᴄᴏᴜɴᴛ</b>\n<i>1 ᴀᴄᴄᴏᴜɴᴛ = 1 ᴄʀᴇᴅɪᴛ:</i>", _count_kb(u["acc_count"]))

                elif any(text.endswith(f" {c}") for c in _COUNTS):
                    chosen = int(text.split()[-1])
                    _update_user(uid, acc_count=chosen)
                    u = _get_user(uid)
                    _send_msg(chat_id, _main_text(u), _main_kb(u, is_admin))

                elif text == "✏️ ᴄᴜꜱᴛᴏᴍ ᴄᴏᴜɴᴛ":
                    _WAIT_STATE[chat_id] = "custom_count"
                    _send_msg(chat_id, "<b>✏️ ᴄᴜꜱᴛᴏᴍ ᴄᴏᴜɴᴛ</b>\n<blockquote>1 ꜱᴇ 100 ᴋᴇ ʙᴇᴇᴄʜ ɴᴜᴍʙᴇʀ ʙʜᴇᴊᴏ\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text == "✏️ ꜱᴇᴛ ɴᴀᴍᴇ":
                    _WAIT_STATE[chat_id] = "set_name"
                    _send_msg(chat_id, "<b>✏️ ꜱᴇᴛ ᴀᴄᴄᴏᴜɴᴛ ɴᴀᴍᴇ</b>\n<blockquote>ᴀᴘɴᴀ ɴᴀᴍᴇ ᴘʀᴇꜰɪx ʙʜᴇᴊᴏ (ᴇ.ɢ. <code>FARUK</code>)\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text.startswith("♻️ ᴀᴄᴛɪᴠᴇ:"):
                    new_act = "n" if u["active_mode"] == "Y" else "Y"
                    _update_user(uid, active_mode=new_act)
                    u = _get_user(uid)
                    _send_msg(chat_id, _main_text(u), _main_kb(u, is_admin))

                elif text.startswith("💰 ʙᴀʟᴀɴᴄᴇ"):
                    _send_msg(
                        chat_id,
                        "<b>💰 ʏᴏᴜʀ ᴡᴀʟʟᴇᴛ</b>\n"
                        "<blockquote>"
                        f"🆔 <b>ᴜꜱᴇʀ ɪᴅ :</b> <code>{uid}</code>\n"
                        f"💳 <b>ʙᴀʟᴀɴᴄᴇ :</b> <code>{u['balance']} ᴄʀᴇᴅɪᴛꜱ</code>\n"
                        f"📦 <b>ᴛᴏᴛᴀʟ ɢᴇɴ :</b> <code>{u['total_gen']} ᴀᴄᴄᴏᴜɴᴛꜱ</code>"
                        "</blockquote>",
                        _main_kb(u, is_admin),
                    )

                elif text == "🎁 ʀᴇᴅᴇᴇᴍ":
                    _WAIT_STATE[chat_id] = "redeem"
                    _send_msg(chat_id, "<b>🎁 ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n<blockquote>ᴀᴘɴᴀ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ ʙʜᴇᴊᴏ (ᴇ.ɢ. <code>FARUK-XXXXXX</code>)\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                # ─── ADMIN PANEL HANDLERS ────────────────────────────────────

                elif text == "👑 ᴀᴅᴍɪɴ ᴘᴀɴᴇʟ" and is_admin:
                    _send_msg(chat_id, "<b>👑 ᴀᴅᴍɪɴ ᴘᴀɴᴇʟ</b>\n<i>ꜱᴇʟᴇᴄᴛ ᴀɴʏ ᴀᴅᴍɪɴ ᴀᴄᴛɪᴏɴ ꜰʀᴏᴍ ʙᴇʟᴏᴡ:</i>", _admin_kb())

                elif text == "👥 ᴜꜱᴇʀꜱ" and is_admin:
                    users = _get_all_users()
                    lines = [
                        f"• <code>{x['user_id']}</code> | {x.get('name') or 'User'} | 💰 {x['balance']}"
                        for x in users[:25]
                    ]
                    body = "\n".join(lines) or "No users yet"
                    _send_msg(chat_id, f"<b>👥 ᴛᴏᴘ ᴜꜱᴇʀꜱ ({len(users)})</b>\n<blockquote>{body}</blockquote>", _admin_kb())

                elif text == "📊 ɢʟᴏʙᴀʟ ꜱᴛᴀᴛꜱ" and is_admin:
                    users = _get_all_users()
                    tot_gen = sum(int(x.get("total_gen", 0)) for x in users)
                    tot_bal = sum(int(x.get("balance", 0)) for x in users)
                    banned = sum(1 for x in users if x.get("banned"))
                    db_mode = "Supabase PostgreSQL ✅" if _use_pg() else "Local JSON ⚠️"
                    _send_msg(
                        chat_id,
                        "<b>📊 ɢʟᴏʙᴀʟ ꜱᴛᴀᴛꜱ</b>\n"
                        "<blockquote>"
                        f"👥 <b>ᴛᴏᴛᴀʟ ᴜꜱᴇʀꜱ :</b> <code>{len(users)}</code>\n"
                        f"🚫 <b>ʙᴀɴɴᴇᴅ :</b> <code>{banned}</code>\n"
                        f"📦 <b>ᴛᴏᴛᴀʟ ɢᴇɴᴇʀᴀᴛᴇᴅ :</b> <code>{tot_gen}</code>\n"
                        f"💰 <b>ᴛᴏᴛᴀʟ ᴄʀᴇᴅɪᴛꜱ :</b> <code>{tot_bal}</code>\n"
                        f"🗄️ <b>ᴅᴀᴛᴀʙᴀꜱᴇ :</b> <code>{db_mode}</code>"
                        "</blockquote>",
                        _admin_kb(),
                    )

                elif text == "🎟️ ɢᴇɴ ᴄᴏᴅᴇ" and is_admin:
                    _WAIT_STATE[chat_id] = "gen_code"
                    _send_msg(
                        chat_id,
                        "<b>🎟️ ɢᴇɴᴇʀᴀᴛᴇ ʀᴇᴅᴇᴇᴍ ᴄᴏᴅᴇ</b>\n"
                        "<blockquote>"
                        "ꜱᴇɴᴅ ᴀᴍᴏᴜɴᴛ ᴏʀ ᴀᴍᴏᴜɴᴛ + ᴜꜱᴇꜱ\n"
                        "📌 ᴇxᴀᴍᴘʟᴇ: <code>10</code>\n"
                        "📌 ᴇxᴀᴍᴘʟᴇ: <code>10 5</code>\n"
                        "ᴄᴀɴᴄᴇʟ: /cancel"
                        "</blockquote>",
                    )

                elif text == "➕ ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ" and is_admin:
                    _WAIT_STATE[chat_id] = "add_bal"
                    _send_msg(chat_id, "<b>➕ ᴀᴅᴅ ʙᴀʟᴀɴᴄᴇ</b>\n<blockquote>ꜱᴇɴᴅ: <code>USER_ID AMOUNT</code>\nᴇxᴀᴍᴘʟᴇ: <code>123456789 20</code>\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text == "➖ ᴄᴜᴛ ʙᴀʟᴀɴᴄᴇ" and is_admin:
                    _WAIT_STATE[chat_id] = "cut_bal"
                    _send_msg(chat_id, "<b>➖ ᴄᴜᴛ ʙᴀʟᴀɴᴄᴇ</b>\n<blockquote>ꜱᴇɴᴅ: <code>USER_ID AMOUNT</code>\nᴇxᴀᴍᴘʟᴇ: <code>123456789 5</code>\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text == "🚫 ʙᴀɴ ᴜꜱᴇʀ" and is_admin:
                    _WAIT_STATE[chat_id] = "ban_user"
                    _send_msg(chat_id, "<b>🚫 ʙᴀɴ ᴜꜱᴇʀ</b>\n<blockquote>ᴜꜱᴇʀ ᴋɪ ɴᴜᴍᴇʀɪᴄ ɪᴅ ʙʜᴇᴊᴏ\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text == "✅ ᴜɴʙᴀɴ ᴜꜱᴇʀ" and is_admin:
                    _WAIT_STATE[chat_id] = "unban_user"
                    _send_msg(chat_id, "<b>✅ ᴜɴʙᴀɴ ᴜꜱᴇʀ</b>\n<blockquote>ᴜꜱᴇʀ ᴋɪ ɴᴜᴍᴇʀɪᴄ ɪᴅ ʙʜᴇᴊᴏ\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text == "📢 ʙʀᴏᴀᴅᴄᴀꜱᴛ" and is_admin:
                    _WAIT_STATE[chat_id] = "broadcast"
                    _send_msg(chat_id, "<b>📢 ʙʀᴏᴀᴅᴄᴀꜱᴛ</b>\n<blockquote>ᴊᴏ ᴍᴇꜱꜱᴀɢᴇ ꜱᴀʙᴋᴏ ʙʜᴇᴊɴᴀ ʜᴀɪ ᴡᴏ ʟɪᴋʜᴏ\nᴄᴀɴᴄᴇʟ: /cancel</blockquote>")

                elif text == "🛑 ꜱᴛᴏᴘ ᴀʟʟ" and is_admin:
                    with _LOCK:
                        if _ACTIVE_PROC and _ACTIVE_PROC.poll() is None:
                            _STOP_FLAG = True
                            _ACTIVE_PROC.terminate()
                            _send_msg(chat_id, "🛑 <b>ʀᴜɴɴɪɴɢ ɢᴇɴᴇʀᴀᴛɪᴏɴ ꜱᴛᴏᴘ ᴋᴀʀ ᴅɪ ɢᴀʏɪ ʜᴀɪ!</b>", _admin_kb())
                        else:
                            _send_msg(chat_id, "ℹ️ <b>ᴀʙʜɪ ᴋᴏɪ ɢᴇɴᴇʀᴀᴛɪᴏɴ ɴᴀʜɪ ᴄʜᴀʟ ʀᴀʜɪ.</b>", _admin_kb())

        except Exception as e:
            print("Polling error:", e, flush=True)
            time.sleep(3)


class _HealthHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_GET(self):
        body = b"Bot is running!"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    if os.environ.get("SITAL_WORKER") == "1":
        _run()
    else:
        threading.Thread(target=_bot_loop, daemon=True).start()
        port = int(os.environ.get("PORT", 10000))
        print(f"Render keep-alive server live on port {port}", flush=True)
        ThreadingHTTPServer(("0.0.0.0", port), _HealthHandler).serve_forever()
 
