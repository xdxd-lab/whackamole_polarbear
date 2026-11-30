#!/usr/bin/env python3
"""Draw the original 2560×1440 ice-lake vectors, with deterministic etched detail."""
from pathlib import Path
from random import Random
from lake_art_direction import (mountain_plate, shoreline, foreground, reflection_plate,
                                portrait_terrain, portrait_reflection)

out = Path(__file__).resolve().parents[1] / 'assets' / 'ice-lake'
out.mkdir(parents=True, exist_ok=True)

def draw(name, defs, shapes, *, portrait=False):
    width, height, view = (1440, 2560, "0 0 720 1280") if portrait else (2560, 1440, "0 0 2560 1440")
    (out / (name + '.svg')).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="{view}">\n'
        + (f'<defs>{defs}</defs>\n' if defs else '') + '\n'.join(shapes) + '\n</svg>\n'
    )

def path(d, style):
    return f'<path d="{d}" {style}/>'

def poly(points, style):
    pts = ' '.join(f'{x:.1f},{y:.1f}' for x,y in points)
    return f'<polygon points="{pts}" {style}/>'

def grad(name, a, b, x='0', y='1'):
    return f'<linearGradient id="{name}" x2="{x}" y2="{y}"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

# The backdrop uses authored peaks, not randomly repeated triangular ridges.
draw('mountains',*mountain_plate())

# Fixed lake sheet: broad ice plates catch blue light while snow drifts bleach their
# surface. The middle 560 canvas px also carry complete motifs: background-size:cover
# cuts the panorama down to approximately that section on most upright phones.
ice_rng = Random(4375)
edge_d = 'M0 867Q196 858 339 874T635 875Q781 852 935 878T1220 881Q1397 867 1500 872T1813 884Q2032 856 2160 875T2560 867V1440H0Z'
defs = (grad('frozen','#dfedf5','#a7c9de') +
        grad('powder','#fffeff','#dbebf3', '.16') +
        grad('shelf','#fafefe','#9ec9df', '.19') +
        grad('bevel','#e8f8fa','#a8cada', '.35') +
        '<radialGradient id="blue" cx=".44" cy=".69" r=".7"><stop stop-color="#86b8d5"/><stop offset=".52" stop-color="#b7dbe8"/><stop offset="1" stop-color="#e7f1f6"/></radialGradient>' +
        '<radialGradient id="snow-veils"><stop stop-color="#fff" stop-opacity=".82"/><stop offset=".53" stop-color="#f0faff" stop-opacity=".4"/><stop offset="1" stop-color="#eaf5fb" stop-opacity="0"/></radialGradient>' +
        '<clipPath id="lake-bed">' + path(edge_d,'') + '</clipPath>')
shapes = [path(edge_d,'fill="url(#frozen)"'), '<g clip-path="url(#lake-bed)">']

# Vary the ice by slabs rather than using curved blue strokes like ripples.
plates = [
 ([(0,907),(103,903),(244,920),(351,923),(477,955),(442,996),(326,1027),(131,1032),(0,1062)],'#e8f4f8',.8),
 ([(8,1068),(173,1033),(321,1037),(445,1007),(532,987),(699,1031),(616,1081),(484,1124),(295,1156),(0,1193)],'#add2e4',.45),
 ([(1,1263),(218,1180),(434,1185),(549,1157),(739,1167),(778,1247),(706,1340),(613,1440),(0,1440)],'#e4f2f7',.84),
 ([(397,917),(615,904),(766,914),(923,905),(1089,925),(1118,957),(1046,992),(913,1000),(839,1019),(681,1026),(535,992)],'#f6fafc',.60),
 ([(714,1041),(836,1017),(1047,991),(1103,967),(1200,973),(1246,1027),(1157,1074),(1114,1142),(937,1221),(817,1244),(712,1189),(617,1138)],'url(#blue)',.66),
 ([(779,1246),(939,1221),(1077,1161),(1135,1155),(1305,1211),(1223,1268),(1135,1305),(1047,1440),(630,1440)],'#f2f7fb',.64),
 ([(1044,1440),(1146,1310),(1264,1245),(1358,1206),(1429,1218),(1503,1284),(1464,1347),(1477,1440)],'url(#blue)',.74),
 ([(1194,969),(1269,949),(1379,947),(1449,925),(1580,922),(1624,982),(1557,1025),(1474,1054),(1361,1043),(1233,1026)],'#f0f8fb',.61),
 ([(1214,1033),(1364,1048),(1479,1058),(1557,1028),(1650,1069),(1659,1124),(1568,1157),(1492,1205),(1429,1218),(1309,1212),(1157,1144)],'#9ac7db',.3),
 ([(1592,950),(1815,915),(1950,925),(2067,912),(2182,928),(2240,997),(2119,1022),(1906,1025),(1841,1059),(1642,1068),(1557,1028)],'#edf7f9',.63),
 ([(1485,1201),(1602,1155),(1756,1150),(1864,1192),(1780,1233),(1925,1325),(1841,1440),(1480,1440),(1467,1344),(1510,1283)],'#e8f5f8',.68),
 ([(2071,1168),(2312,1126),(2466,1148),(2560,1124),(2560,1419),(2273,1440),(2198,1334),(2029,1308),(1940,1242)],'url(#blue)',.73),
]
for pts, fill, op in plates:
    shapes.append(poly(pts, f'fill="{fill}" opacity="{op}"'))
for x,y,rx,ry in [(89,977,263,34),(484,1080,270,73),(1015,1002,292,44),(1217,1137,230,77),
                  (1444,979,248,31),(1585,1343,231,113),(1843,1104,201,57),(2408,1196,355,60),(679,1450,462,138)]:
    shapes.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#snow-veils)"/>')

# Taper inward or sideways, zig-zag into smaller veins, and draw a daylight
# highlight just beside each split: thin fissures in a continuous frozen sheet.
def crack(pts, width, strength=.7):
    joined = ' '.join(f'{x} {y}' for x,y in pts)
    d = f'M{joined}'
    return [path(d, f'fill="none" stroke="#f5fbfe" stroke-width="{width*2.9:.2f}" stroke-linejoin="bevel" transform="translate(0 {-width*1.12:.2f})" opacity="{strength*.82:.2f}"'),
            path(d, f'fill="none" stroke="#5f93b2" stroke-width="{width:.2f}" stroke-linejoin="bevel" opacity="{strength:.2f}"')]
faults = [
 ([(0,1304),(123,1288),(212,1256),(302,1267),(381,1214),(477,1219),(532,1184),(620,1178),(677,1151),(770,1158),(827,1136)],3.1,.76),
 ([(218,1254),(268,1230),(283,1204),(355,1188),(387,1165),(452,1160)],1.37,.55),
 ([(620,1178),(634,1204),(683,1213),(664,1247),(708,1277),(690,1312),(721,1332)],2.04,.63),
 ([(534,1184),(504,1173),(473,1174),(437,1144),(370,1133)],1.19,.58),
 ([(912,1440),(1007,1380),(1021,1350),(1096,1313),(1117,1273),(1179,1249),(1196,1214),(1249,1194),(1288,1143),(1340,1121),(1362,1087),(1436,1057),(1457,1039),(1506,1031),(1555,1000),(1613,985)],3.68,.77),
 ([(1117,1273),(1088,1251),(1059,1246),(1052,1210),(1011,1195),(1002,1178)],1.76,.65),
 ([(1196,1214),(1168,1200),(1164,1175),(1135,1153),(1119,1121),(1132,1098),(1110,1077),(1073,1062)],1.91,.72),
 ([(1249,1194),(1272,1206),(1345,1204),(1389,1237),(1440,1223),(1472,1235),(1534,1223),(1576,1254),(1621,1255),(1663,1277)],2.45,.67),
 ([(1389,1237),(1394,1269),(1433,1301),(1436,1322),(1472,1353),(1462,1373),(1501,1401),(1506,1440)],2.2,.70),
 ([(1362,1087),(1344,1074),(1327,1070),(1313,1044),(1279,1037),(1271,1015),(1207,993),(1193,968)],1.72,.67),
 ([(1436,1057),(1461,1068),(1508,1065),(1543,1082),(1604,1072),(1635,1085),(1671,1080)],1.28,.57),
 ([(1517,1440),(1608,1402),(1711,1395),(1767,1359),(1823,1354),(1874,1320),(1932,1316),(1968,1285),(2079,1266),(2141,1227),(2208,1228),(2266,1189),(2423,1166),(2560,1174)],3.36,.65),
 ([(1823,1354),(1801,1328),(1759,1303),(1764,1283),(1718,1265),(1727,1245)],1.36,.52),
 ([(2079,1266),(2123,1283),(2188,1278),(2220,1309),(2287,1323),(2355,1377),(2414,1362),(2488,1371),(2560,1412)],2.26,.63),
 ([(2266,1189),(2236,1166),(2241,1139),(2213,1113),(2190,1111),(2159,1074)],1.32,.57),
]
for pts, width, strength in faults:
    shapes.extend(crack(pts,width,strength))
    # Delicate microveins grow from the pronounced fractures.
    factor = 1 if len(pts)>9 else 2
    for i,(x,y) in enumerate(pts[1:-1:factor]):
        if ice_rng.random() < .34:
            continue
        sign = -1 if i%2==0 else 1
        vx,vy=ice_rng.randint(9,36)*sign,ice_rng.randint(8,28)*sign
        shapes.extend(crack([(x,y),(x+vx,y+vy),(x+vx*2,y+vy-10),(x+vx*3,y+vy-5),(x+vx*3+8,y+vy*2)],
                            ice_rng.uniform(.5,1.1),ice_rng.uniform(.27,.59)))

# Small pale facets and angular streaks read as brushed, wind-packed frost,
# increasing in scale toward the camera.
for cx,cy,sw,sh,n in [(59,1063,209,105,27),(427,1293,257,142,41),(908,1115,200,85,30),
                     (1082,1002,117,36,25),(1129,1308,148,124,36),(1413,1195,174,106,41),
                     (1562,1408,237,109,52),(1990,1154,221,98,34),(2484,1307,228,106,30)]:
    for _ in range(n):
        reach=ice_rng.random()**1.28
        f = ice_rng.uniform(-1,1)
        x=round(cx+sw*reach*ice_rng.choice([-1,1]));y=round(cy+sh*f*(1-reach)**.42)
        w=ice_rng.randrange(3,39)*((y-760)/426)
        h=ice_rng.randrange(1,10)*((y-750)/415)
        points = [(x,y),(x+w*.22,y-h*.55),(x+w*.6,y-h*.39),(x+w,y-h*.13),(x+w*.62,y+h*.48),(x+w*.19,y+h*.26)]
        shapes.append(poly(points,f'fill="{ice_rng.choice(["#f8fcfd","#f9ffff","#e9f6fa"])}" opacity="{ice_rng.uniform(.16,.62):.2f}"'))
# Snow interlocking with shoreline: reverse steep / gentle edges, rather than
# a horizontal stripe that could be read as surf.
shapes.extend([
 path('M-10 856L50 863 157 863 217 857 356 873 435 866 483 872 543 865 602 881 681 879 752 867 804 861 880 865 952 880 1031 875 1118 882 1217 880 1287 867 1352 876 1435 867 1497 870 1551 861 1636 875 1687 880 1790 885 1967 864 2048 863 2154 877 2229 870 2318 874 2420 864 2565 869V910L2530 920 2440 918 2358 927 2276 922 2229 914 2160 926 2081 915 1985 925 1941 933 1831 926 1734 936 1640 919 1550 925 1487 915 1392 928 1300 918 1245 927 1170 914 1116 920 1048 929 970 917 912 926 823 911 783 917 701 914 619 929 536 931 465 914 392 929 343 922 280 926 202 911 140 916 96 909 -10 923Z','fill="url(#shelf)"'),
 path('M0 866Q72 862 140 875L212 863 354 879 434 874 480 878 549 871 602 886 690 889 749 873 808 869 895 877 955 886 1034 883 1122 890 1217 885 1288 873 1353 883 1433 875 1498 878 1554 866 1641 884 1694 888 1790 891 1966 873 2052 871 2152 884 2229 878 2320 883 2426 871 2560 876V896Q2495 903 2441 894L2379 905 2301 903 2220 893 2182 902 2093 893 1993 908 1925 904 1851 918 1774 907 1714 911 1642 899 1569 908 1486 892 1407 905 1340 902 1288 893 1243 905 1151 906 1082 900 995 910 907 899 818 897 752 903 693 897 609 911 533 912 467 900 400 908 313 899 268 911 157 900 105 902 0 904Z','fill="url(#powder)"'),
 path('M-20 1425l111-51 68-12 81-28 58 6 103-29 63 12 82-29 67-8 72-33-33 29-57 25-52 52-102 32-64 39-52 28H-20Z','fill="url(#powder)" opacity=".77"'),
 path('M2562 1322l-72 4-108-30-79 9-70-22-128 3-39-17-102-15-67 12 78 12 75 27 106 5 65 40 89 10 77 39 96 16 19 30h60Z','fill="url(#powder)" opacity=".7"'),
 path('M922 1440l52-21 47-9 60-40 71-12 21 10-56 22-36 26-33 24Z','fill="#f0f9fb" opacity=".72"'),
 path('M1488 1440l62-20 60-9 68-25 67-10-49 26-64 18-13 20Z','fill="#f0f9fb" opacity=".69"'),
 '</g>',
])
shore_defs, shore_shapes = shoreline()
near_defs, near_shapes = foreground()
draw('lake', defs + shore_defs + near_defs, shapes + shore_shapes + near_shapes)
draw('reflection', *reflection_plate())
draw('terrain-portrait', *portrait_terrain(), portrait=True)
draw('reflection-portrait', *portrait_reflection(), portrait=True)

# Two depth sheets give the near shelf a quicker apparent speed without
# zooming the horizon. The original frame remains 2560 × 1440.
defs=grad('top','#f8feff','#a5dbec')+grad('edge','#93cce4','#3885aa', '0.6')
def floe_plate(name, landmarks):
    shapes=[]
    for x,y,w in landmarks:
        shapes.append(f'<g transform="translate({x} {y}) scale({w/100:.3f})">')
        shapes.append(poly([(-42,3),(-22,-10),(29,-13),(51,5),(38,18),(-4,20),(-48,11)],'fill="#225a82" opacity=".26"'))
        shapes.append(poly([(-48,-3),(-28,-16),(22,-15),(50,-4),(40,11),(-9,17),(-47,8)],'fill="url(#edge)"'))
        shapes.append(poly([(-48,-3),(-28,-16),(22,-15),(50,-4),(34,5),(-9,9),(-41,5)],'fill="url(#top)"'))
        shapes.append(path('M-40 0L-24 -8 -11 -6 10 -10 26 -7 36 -1 M-32 9l20 4 36-5','fill="none" stroke="#f8ffff" stroke-width="1.12" opacity=".82"'))
        shapes.append(path('M-23 -11l12 5 3 7 18 4m12-17l-7 7 5 5','fill="none" stroke="#5a9cc0" stroke-width=".62" opacity=".5"'))
        shapes.append('</g>')
    draw(name, defs, shapes)

floe_plate('floes', [(38,1054,178), (340,1127,172), (694,1067,114), (948,1092,65),
                     (1114,1117,47), (2371,1089,158), (2143,1183,152), (1834,1076,103),
                     (1587,1103,77)])
floe_plate('floes-near', [(149,1290,287), (520,1370,253), (943,1341,105),
                          (1929,1288,289), (2267,1343,311), (1617,1277,94)])
