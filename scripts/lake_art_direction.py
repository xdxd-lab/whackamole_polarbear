"""Hand-painted vector plates for the Lake of Lanterns (2560 × 1440).

This module describes the shapes that must stay recognizable after the game board
covers the middle: three geological silhouettes, a survey hut and an ice cave.
Only the drawing script imports it. There is no runtime SVG scripting or filter.
"""


# Anchor the light plate to the same artwork as the cabin wall.
WIDE_HUT = (189, 788, 1.04)
PORTRAIT_HUT = (462, 1194, .90)


def shape(d, fill, extra=''):
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def ink(d, colour, thick, opacity=1):
    return shape(d, 'none', f'stroke="{colour}" stroke-width="{thick}" opacity="{opacity}" stroke-linejoin="round" stroke-linecap="round"')

def gradient(name, stops, x=0, y=1):
    stops=''.join(f'<stop offset="{p}" stop-color="{colour}"/>' for p,colour in stops)
    return f'<linearGradient id="{name}" x1="0" y1="0" x2="{x}" y2="{y}">{stops}</linearGradient>'

def sym(name, elements):
    return f'<g id="{name}">'+''.join(elements)+'</g>'

def stamp(name,x,y,s=1,sy=None):
    return f'<use href="#{name}" transform="translate({x} {y}) scale({s} {s if sy is None else sy})"/>'

def features():
    defs = gradient('highSnow', [(0,'#fffcf5'),(.34,'#edf4fb'),(1,'#a9c8d8')],.15)
    defs += gradient('coldStone', [(0,'#3d5377'),(.42,'#4c708c'),(1,'#92b5c6')],.28)
    defs += gradient('farMoraine', [(0,'#6788a8'),(1,'#a1c6d1')],.12)
    defs += gradient('slate', [(0,'#6e7590'),(.45,'#7790a8'),(1,'#aec8d4')],.3)
    defs += gradient('horizonS', [(0,'#f5f4f3'),(.42,'#e1eff1'),(1,'#a0c6d2')])
    # Knife ridge. The two horns split into joined buttresses rather than a row of triangles.
    defs += sym('horn', [
      shape('M-15 343Q33 302 68 283L103 242 134 214 161 179 174 148 190 145 209 95 224 74 234 39 252 14 257 4 264 0 273 39 295 70 310 93 320 78 329 79 341 56 358 64 370 102 400 139 410 162 439 189 451 210 463 210 495 247 501 264 548 294 561 306 600 317 643 352 688 373 700 400H-50Z','url(#highSnow)'),
      shape('M260 10L253 62 247 70 246 109 226 132 226 149 210 165 181 232Q156 245 126 280L102 288 77 317 20 349 0 357 71 316 102 274 153 218 176 165 190 153 213 101 226 79 236 44Z','url(#coldStone)'),
      shape('M249 108L254 77 258 54 263 50 269 63 281 117 280 132 294 147 291 164 311 193 310 204 345 245 321 236 291 210 294 230 279 209 277 183 259 163 253 133 237 153Z','#7c94ac'),
      shape('M262 20L270 57 279 68 289 99 302 112 316 152 335 170 348 200 395 244 362 223 337 207 311 178 310 165 290 143 284 124 282 102 270 74Z','#b5bfd1'),
      shape('M342 62L342 89 336 100 335 123 327 134 333 161 351 179 357 192 335 180 309 149 297 139 298 130 286 118 308 110 317 91 327 86Z','url(#slate)'),
      shape('M355 69L362 107 385 146 394 170 420 200 426 217 463 239 475 261 451 246 417 229 396 204 374 180 370 165 357 150 350 123 353 111 347 94Z','#bacbd8'),
      shape('M190 183L202 174 192 200 173 236 170 254 137 287 112 330 79 345 124 287 148 265Z','#7188a0'),
      shape('M232 167Q228 203 214 229L198 242 203 220 187 243 170 269 138 298 166 254 186 234 211 179Z','#e3edf2'),
      shape('M207 245Q237 212 247 183L249 212Q241 227 253 246L289 296 306 307 331 339 368 361 341 351 303 322 256 277 238 253 225 249 214 257Z','#b0c1d1'),
      shape('M244 235Q256 258 277 273L301 303Q323 316 339 337L372 352 391 368Q345 355 320 333L289 308 265 279 250 267Z','#f4f5ef'),
      ink('M238 59l-6 26-11 14-8 25m30-34-4 20-10 13m-25 50-17 36-18 19m-26 47-10 11m201-180-5 14 3 17m39 45 19 26 14 13m-91 60 17 15 8 2', '#d5e2ea',2.4,.78),
      ink('M258 9l5-4 7 35 10 17m46 34 13-24 8-4 8 4', '#fff3d9',4,.92),
    ])
    # A second massive mesa has stacked rock bands and an overhanging cornice.
    defs += sym('mesa',[
      shape('M-55 370Q-22 346 8 316L40 295 57 275 74 266 102 236 127 220 139 205 164 194 176 171 202 154 226 122 234 94 242 89 250 69 267 56 291 54 315 46 335 33 351 16 373 12 395 7 419 10 440 0 452 7 469 34 486 51 502 55 521 79 533 112 553 137 567 142 578 166 606 195 618 204 641 242 664 255 686 275 723 297 745 319 781 329 794 346 833 370 857 395H-60Z','url(#highSnow)'),
      shape('M139 210L166 192 178 167 202 154 227 122 237 92 249 80 252 67 269 60 288 59 264 82 242 94 233 120 217 137 211 161 178 194 171 213 131 250 104 264Z','#7891a7'),
      shape('M295 59L318 48 352 19 370 19 390 10 419 16 439 6 432 22 406 37 365 37 341 50 317 77 300 84 282 121 264 133 238 164 225 166 249 128 264 111 273 84Z','url(#coldStone)'),
      shape('M419 14L437 8 446 17 455 46 484 70 492 84 513 105 518 130 546 160 555 182 531 164 502 138 498 121 476 110 457 85 447 65 433 54 425 29Z','#b9c7d8'),
      shape('M318 87L351 58 371 50 399 49 422 38 423 51 407 79 391 89 382 108 355 121 345 145 319 166 310 168 329 135 346 117 350 94 321 112 311 135 294 144 277 166 249 183 279 139 301 117Z','#7891ac'),
      shape('M284 87L298 71 330 58 342 46 369 39 392 39 408 35 387 44 365 47 335 59 318 72 294 83Z','#f7ece2'),
      shape('M429 70L441 81 455 115 484 143 500 165 532 192 519 189 480 159 460 132 445 117 440 100Z','#9eacc2'),
      shape('M238 179Q277 157 308 151L314 143 311 155 275 168 253 187 230 195 204 222 190 221 210 202Z','#d4cdd0'),
      shape('M181 237Q221 201 253 197L284 180 309 175 283 191 258 198 244 209 212 218 189 239 161 258Z','url(#slate)'),
      shape('M157 260L196 241 217 222 251 213 264 202 279 200 251 223 219 232 201 248 174 264 140 296 120 302Z','#90a9b9'),
      shape('M322 184L347 150 365 139 375 110 390 103 402 83 399 108 388 123 386 141 350 172 330 205 301 225 282 245 259 253Z','#bdccda'),
      shape('M398 155Q417 128 422 105Q424 144 446 163L468 191 482 198 511 233 558 261 532 251 491 228 469 204 448 192 423 164 413 148Z','#b7cbd7'),
      ink('M341 46l20-10 26-2 20-8m-85 59 17-14 24-12m-101 109 32-19m-74 59 22-9 14-10m181-80 10 18 10 9m-14-36 9 19 14 15m95 73 27 23 18 24', '#eef1f0',2.4,.88),
      ink('M251 68l18-11 22-1 22-7 23-15 18-16 19-2 15-6 29 4 24-9', '#fff3dc',4.1,.93)
    ])
    return defs


def icefall():
    """A single serpentine glacier: exposed blue arcs are compressed ice."""
    defs="""<linearGradient id="iceRiver" x2=".12" y2="1">
      <stop stop-color="#e9efeb" stop-opacity="0"/>
      <stop offset=".28" stop-color="#d5e3e3" stop-opacity=".24"/>
      <stop offset=".58" stop-color="#bfd6da" stop-opacity=".72"/>
      <stop offset="1" stop-color="#95bac9" stop-opacity=".96"/>
    </linearGradient>
    <linearGradient id="iceSide" x2=".15" y2="1">
      <stop stop-color="#a6bcc8" stop-opacity="0"/>
      <stop offset=".30" stop-color="#a0b9c8" stop-opacity=".08"/>
      <stop offset=".55" stop-color="#91aebe" stop-opacity=".38"/>
      <stop offset="1" stop-color="#8dadbc" stop-opacity=".74"/>
    </linearGradient>
"""
    defs+=gradient('iceBreak',[(0,'#cce4e2'),(.46,'#9fced1'),(.77,'#77adbf'),(1,'#739cb4')],.26)
    paths=[
      # The top is snow-covered and almost merges with the saddle. Compressed
      # lower ice is denser and bluer, then cracked across the cross-valley step.
      shape('M1924 755q32 13 81 9 57 1 98 22l27 20q-32 13-80 1-52-17-104-17l-39-16Z','#9ab7c4','opacity=".29"'),
      shape('M2062 484q10 16 4 43-14 41-49 68-42 31-59 63-13 27 6 45 27 25 100 31 66 10 80 32l18 28-53 13-62-9q-7-19-69-28-56-5-85-27-41-30-20-80 16-39 72-75 41-28 54-57Z','url(#iceSide)','opacity=".82"'),
      shape('M2066 495q5 17-5 40-12 29-48 57-48 34-59 64-14 30 13 49 29 21 101 28 61 10 77 31l18 29-55 12-49-8-16-22q-15-15-73-20-48-7-74-28-32-24-13-69 16-35 60-67 50-36 60-53 7-11 11-29Z','url(#iceRiver)'),
      shape('M1960 636q7-13 23-27l-4 10-12 10-6 14-7 11-9 24q0-22 15-42Zm-20 63q7 14 24 18l14 8-20-4-11-4-13-12Z','#e5eee8','opacity=".61"'),
      shape('M1918 666l11-17-4 20-5 14 2 15 9 11-13-9-5-11Z','#8caebd','opacity=".36"'),
      shape('M1907 693q7 39 78 51 64 6 94 26 11 8 14 19l-12-2q-10-13-33-20-25-8-66-10-71-8-84-40Z','#91b9c6','opacity=".73"'),
      shape('M2025 754q33 5 56 15 18 6 39 6l24-6 17 24-48 13-29-5-10-10q-5-13-25-16l-14-7Z','url(#iceBreak)'),
      shape('M2064 765l26 8 18 1-5 11-10-1-9-7-14-3Zm53 13 22-5 10 15-15 4-7-6-10 3Zm-22 12 17 3 15-3 6 5-19 7-10-3Z','#6e9eb7','opacity=".73"'),
      ink('M2040 565l-14 13-10 12m-10 7-12 14-11 7m-8 11-10 12-7 13m-30 3-5 13-3 14m24 25q10 10 30 13m39 11 16 2 14 5',
          '#92aebf',2.0,.47),
      # Tight transverse cracks compress on the turn. Short, forked strokes
      # read as glacial strain without outlining the whole river like a rail.
      ink('M1934 668l8 2 6-2 6 4m-24 13 11 2 7-4m-9 19 8-3 11 5 8-1m-11 17 13-5 12 4 7-2m6 12 11-5 10 3 5-2m23 13 12-4 14 5 7-4m7 17 14-5 7 4',
          '#7499ae',2.35,.65),
      ink('M1940 694l7-2 7 3m15 19 10 2 11-4m15 14 12-1 8 3m25 12 11-1 9 4m20 7 7 3 12-1',
          '#deebe7',2.1,.72),
      ink('M1942 704q19 24 63 27m29 9q35 4 54 12m25 18q12 3 24-2m-32 17 9 4 16-5m-36-6 4 9 9 3m32-9 5 7', '#d3e8e5',1.9,.67),
      ink('M1986 649l-6-1-6 5m-8 7-8-2-6 9m-20 1 5 7-2 6m-32 6 8 4 5 7m83 36 7 4 5 0m29 1 7 5 9 1m45 21 8 3 11 0', '#7e9cb3',1.5,.56),
    ]
    return defs,paths


def mountain_plate():
    glacier_defs, glacier_art = icefall()
    defs=features()+glacier_defs
    # A vast cirque recedes between the flanking foreground shoulders.
    mass = [
      shape('M-50 594Q40 570 94 539L165 527 216 479 250 472 284 436 317 426 345 396 392 437 422 451 500 525 564 550 612 537 666 508 702 471 738 464 778 423 820 442 865 491 899 502 950 470 1000 416 1032 406 1065 374 1087 367 1120 343 1156 369 1200 427 1231 438 1270 481 1310 496 1364 470 1430 427 1488 432 1520 403 1584 451 1619 462 1676 510 1757 505 1802 461 1851 447 1908 393 1935 391 1998 338 2027 349 2068 388 2108 406 2180 471 2253 465 2312 416 2370 431 2414 391 2459 408 2511 446 2580 459V913H-50Z','url(#horizonS)'),
      shape('M376 435l-28-35-23 34-36 20-38 39-44 22-65 57 95-55 29-9 29-33 29-11 26-31 10 17ZM781 431l-35 45-37 10-46 43 81-40 14-3 28-37Zm348-85-10 28-25 26-23 12-49 64-19 6-43 46 74-49 31-40 34-18 13-27 22-18Zm867 1-32 31-37 23-29 10-31 25-29 17 40-13 38-24 30-9 19-21 46-22Z','#9cb3c9','opacity=".81"'),
      # The middle moraine slopes are different heights to preserve an avalanche of depth.
      shape('M-40 725Q190 643 305 605L392 565 492 589 599 555 657 565 729 520 789 529 876 596 937 623 1013 583 1090 518 1124 510 1201 543 1263 593 1328 613 1381 595 1459 552 1566 564 1620 593 1691 601 1753 577 1818 515 1870 536 1904 567 2006 616 2112 597 2205 521 2286 544 2376 591 2496 565 2600 591V918H-40Z','url(#farMoraine)'),
      shape('M602 563l53 9 77-46 52 11 47 43-32-11-33-21-41 18-49 26-29-7-40 12-45 1Zm390 46 95-84 39-8 80 43 27 26-55-24-46-17-32 28-40 13-32 22Zm692-5 64-22 71-61 25 11-17 1-44 38-26 12-33 8Z','#e2e4e5','opacity=".87"'),
      stamp('mesa',-291,412,1.06,1.0),stamp('horn',397,527,.79,.76),
      stamp('horn',867,455,.96,.96),
      # broad central bowl slopes fade into a sinuous glacier.
      shape('M-60 797Q288 752 507 718T890 746Q1034 716 1118 663L1190 645 1223 656 1292 636 1322 651 1370 643 1411 668 1485 639 1608 626 1747 658 1899 705 2240 650 2650 723V926H-60Z','url(#horizonS)'),
      shape('M782 795Q1000 761 1093 721T1254 681Q1312 663 1395 682Q1324 680 1273 703Q1181 743 1129 749Q1034 759 945 787Z','#98bfcd'),
      shape('M895 799Q1069 766 1148 758T1273 718Q1329 690 1388 693Q1328 702 1289 727T1162 771Q1050 781 997 798Z','#d4e6e9'),
      stamp('mesa',1487,489,.89,.84),stamp('horn',1898,313,1.17,1.34),stamp('mesa',2304,550,.76,.73),
      stamp('mesa',-76,303,.94,1.14),
      # Lingering morning haze links nearby landforms, without hiding the upper details.
      shape('M-60 763Q161 740 310 755T610 743Q709 720 864 744L1015 779Q1158 796 1294 779T1563 766Q1731 784 1920 748T2172 750Q2336 771 2610 753V930H-60Z','url(#horizonS)'),
      shape('M-60 813Q122 803 222 789Q331 774 463 795Q348 785 225 802Q151 817-60 831Zm1141 14Q1225 804 1317 812T1510 809Q1455 824 1337 823T1081 831Zm600-20q186-35 300-23l169 8q-135 2-225 1t-244 19Z','#9ebac8','opacity=".72"'),
    ]
    return defs,mass+glacier_art


def shoreline():
    defs=gradient('blueFace',[(0,'#d1f8ee'),(.16,'#9bdada'),(.50,'#56a5bc'),(.84,'#497b9b'),(1,'#546e90')],.13)
    defs+=gradient('litIce',[(0,'#f7faf2'),(.52,'#c8e6e8'),(1,'#8bc6d1')],.22)
    defs+=gradient('cavern',[(0,'#273e5a'),(.32,'#2e5470'),(.74,'#4b8296'),(1,'#769fa9')],.48)
    defs+=gradient('caveWall',[(0,'#41738f'),(.48,'#5a90a3'),(1,'#9dbfc4')],.23)
    defs+=gradient('caveFloor',[(0,'#608a9a'),(.62,'#8cabb5'),(1,'#a6c1c2')],.34)
    defs+=gradient('turf',[(0,'#6f7f8c'),(.35,'#879aa6'),(1,'#b4c9c8')],.27)
    defs+=gradient('paint',[(0,'#ce7353'),(.55,'#ad523e'),(1,'#924d43')],.27)
    # These top/bottom curves are stone strata, not waves on the water. Strong
    # differences in vertical scale make the nearest shelf a separate reading plane.
    defs+=sym('foot',[
      shape('M0 68Q42 57 78 52L123 28 157 24 182 12 207 16 239 10 271 16 290 9 304 11 324 0 362 8 384 5 400 14 437 15 465 28 499 29 531 41 567 45 594 58 627 65 657 78 693 79 712 87Q649 97 565 91L511 99 450 94 396 100 355 94 324 99 259 94 213 98 177 95 119 97 58 91 16 92Z','url(#blueFace)'),
      shape('M1 71L82 56 122 36 156 28 181 18 207 23 241 16 266 26 287 18 306 18 324 10 360 16 379 12 405 21 435 20 466 32 496 33 535 43 571 49 600 63 562 60 533 53 482 56 456 47 413 46 373 39 330 41 308 36 278 48 251 44 209 57 176 56 138 67 75 67Z','#e1f0ee'),
      shape('M4 67Q56 55 82 49L122 30 153 27 179 14 211 18 241 11 270 18 291 10 305 13 324 3 360 10 382 6 403 17 438 16 460 27 499 31 528 41 554 44 534 44 500 37 473 39 450 32 415 32 392 25 362 24 336 19 324 23 302 23 280 32 248 27 210 38 187 36 156 45 132 44 90 58 51 59Z','#fbf7ed'),
      shape('M91 71L125 65 118 90 107 92 109 77 84 82ZM176 60l35-2-12 10-6 21-15 6 5-21ZM255 50l35-5-9 16-1 16-9 17-12-2 6-17 2-13ZM334 45l25-3 14 4-11 9-9 26-10 10-5 3 8-27Zm69 4 29 1-12 13-4 14-9 11-11 6 8-23Zm89 12 21 1-6 9-4 16-13 7 5-17Zm57 2 9 2-7 20-8 5Z','#579bb2','opacity=".79"'),
      ink('M144 70l23-3m47 4 24-6 15-1m37-2 24-4m56 0 19 3m43 1 22 4 18 1m51 9 18 2 35-1', '#b6eee5',2,.9),
      ink('M118 83l21-3m92 1 22-3m44 0 14-2m60 9 27 1m26 2 20 0m33-2 37 2m31-1 31 1', '#637eaa',2.2,.65),
      shape('M-4 90l34 0 35-3 27 4 86 3 30-2 40 2 47-4 43 5 21-2 38 2 40-3 57 1 35-3 37 2 65-2 28 3 60-7 0 6-54 10-72-1-28 2-55-1-43 4-69-2-54 3-55-3-48 1-47-2-74 3-54-3-38 1Z','#b4d2d9')
    ])
    defs+=sym('grotto',[
      shape('M-4 134L36 125 63 103 91 98 120 65 150 54 179 42 209 42 232 25 264 28 288 12 323 9 342 0 367 8 393 4 413 19 446 20 469 35 502 50 526 53 546 66 568 69 591 94 611 98 624 111 655 119 676 140 667 146 623 147 603 155 557 154 530 161 489 159 456 164 416 158 390 161 349 153 314 155 268 151 226 154 189 147 171 150 135 145 110 150 71 144 28 150Z','url(#blueFace)'),
      shape('M47 131Q89 115 114 88L154 66 188 59 217 57 234 42 265 43 298 27 330 29 342 19 370 27 393 24 413 38 450 38 470 53 512 65 538 80 567 85 591 106 557 101 532 93 513 91 496 80 451 75 425 62 392 67 373 54 350 57 323 49 294 60 265 59 247 75 203 73 183 80 154 83 130 102 107 105 80 123Z','url(#litIce)'),
      shape('M59 107L90 96 120 64 150 53 181 41 209 41 229 25 261 27 288 11 322 9 341 0 367 7 392 3 414 18 446 19 467 32 503 48 526 52 548 66 571 71 592 92 560 78 538 76 516 66 493 66 473 53 453 54 432 40 408 42 390 29 367 34 342 24 317 31 296 27 261 44 237 43 214 63 184 59 155 69 133 78 116 94 91 103 79 116Z','#f7f6ea'),
      # Light from upper right catches the cut face. Behind the exterior rim
      # is a thick soffit, then a darker sloping vault and a cold glazed floor.
      shape('M192 150q17-14 28-39 9-18 27-23l15-15 21-5 22 5 21 1 16 12 9 18 11 11 8 24 21 14-36-2-32 5-32-4-28 2-42-5Z','#82b9c1'),
      shape('M204 149q17-13 25-34 8-17 24-26l17-13 16-2 20 6 16 0 15 13 8 17 11 11 9 23 18 8-29 4-32 0-32-5-28 3-32-5Z','url(#caveWall)'),
      shape('M222 149q15-15 23-35 12-13 29-19l13-10 18 3 14 1 12 12 9 18 9 10 6 16 10 8-25 1-22-4-25 1-28 1-23-4Z','url(#cavern)'),
      shape('M226 148q10-11 20-32 10-11 27-18l16-9 16 3 12 0 10 10-15 0-13 8-7 3-11 9-10 16-8 10-18 2Z','#324c67'),
      shape('M232 149l26-10 21 1 16-6 19-2 15 5 13 1 18 13-27-1-22 4-26-4-44 2Z','url(#caveFloor)'),
      shape('M266 145l20-4 15-3 14 1 7 2 16 4-19 2-15-2-18 3-12-1Z','#adc5c8','opacity=".48"'),
      # The stratum ends where it meets the undercut; only one corner has
      # the very thin white edge caught by direct daylight.
      ink('M280 73l11 2 14 3 20 0 13 11 7 15m-91-14 12-9 9-2m67 31 10 11 7 18m-103-27-8 11-6 11',
          '#bfdfd9',2.6,.66),
      ink('M305 82l16 0 13 12 7 14 8 9m8 11 6 15 13 7','#cee4de',3.1,.72),
      ink('M255 122q7-10 20-14l13-7m22 2 11 3 7 7m-51 35 18-3 11 1m17 0 15 2',
          '#57909f',2.0,.49),
      shape('M207 151l31-1 21 2 29-5 29 3 25-2 21 0 11 6-42 1-17 3-26-4-22 2-22-2-23 1Z','#adc9c7'),
      shape('M404 45l16 8-8 24 2 20-9 26-12 21 8-26-1-31-6-8Z','#66afba'),
      shape('M475 59l25 9-7 11-1 19-8 10-3 24-10 11 3-33-5-10 7-13Z','#70b2c0'),
      shape('M152 83l13-4-4 11-12 13-4 17-9 10 4-21Z','#5c99b1'),
      ink('M178 79l30-5 21-7m18 8 13-11 23-3m37-2 13 3m28 10 12 5 17 0m37 11 15 8 26-1m47 19 24 6 20 0', '#d0f2e7',3.2,.88),
      ink('M103 133l21-8m42-9 15-6 20-1m183 19 17 3m49 2 22 3m54 1 17 5 36-1', '#5e81a3',2.7,.68),
      shape('M-8 146l37-6 42 5 23-5 38 5 21-4 33 6 33-2 17 6-40 3-29-3-39 4-42-5-64 4Zm376 13 26-5 23 2 34-3 27 4 38-3 34 2 27-4 29 1 45-10 13 3-31 13-42 1-38 6-32-1-41 5-42-6-29 1Z','#c9e1df'),
    ])
    defs+=sym('hut',[
      # A pop of rescue orange is reserved for inhabited places.
      shape('M-12 7l44-5 38 10-46 6Z','#8fabb8','opacity=".7"'),
      shape('M-2-33L23-31 23 4-2 6Z','#92513f'),
      shape('M23-31l19-17 16 13 1 33-35 6Z','url(#paint)'),
      shape('M-7-34L10-54l33-2 18 18-36 8Z','#596c75'),
      shape('M-8-35L9-54l34-3-17 20-25 6Z','#e3e6dd'),
      shape('M7-52l36-5-2 3-20 4-9 1-16 14-3-1Z','#fcf2e0'),
      shape('M25-33l17-20 18 16-1 6-17-14-15 15Z','#d4ddda'),
      shape('M4-25l10-1v12L4-12Z','#485f6c'),shape('M6-23l6-1v8l-6 1Z','#5c6970'),
      shape('M30-28l9-1v10l-9 1Zm16-1 7-1v10l-7 1Z','#473f4f'),
      shape('M31-27l7-1v8l-7 1Z','#ffe1a2'),
      shape('M40-14l10-1V0l-10 2Z','#754949'),
      shape('M7-55v-12l5-1 3 2v10Z','#687477'),ink('M8-66l7-1','#e9dfcc',2),
      ink('M-1 1l23-1m5-2 10-1','#7d554b',1.5,.9),
      shape('M-9 8l15-5 10 2 12-3 11 2 13-4 11 4-16 4-20 0-14 4Z','#e5edeb'),
    ])
    # A hard-packed trace is nearly white on the surface, with tiny sloped
    # compressions. It's not a lane marker, and it ends before the cliff.
    defs+=sym('access',[
      shape('M-43 23l16-6 8-9 17-3L9-2 22-3 14 3 1 6-11 14-10 3-18 11Z','#bdcfd0','opacity=".53"'),
      shape('M-40 24l16-4 9-10 17-3L15-2l7-1-9 7-10 3-18 6-8 10-20 5Z','#ecf0e9','opacity=".76"'),
      ink('M-30 21l5-1m8-5 4-2m8-4 4-2m7-3 3-2m7-2 3-2','#adbfbd',1.25,.67),
    ])
    defs+=sym('beacon',[
      shape('M-16 3l21-2 9 4-17 4Z','#6b94a2','opacity=".65"'),
      ink('M0 3l-3-50','#657e87',2.8),shape('M-3-47q9-4 18 1l14-2-10 7-16-1-6 3Z','#dd804f'),
      shape('M-9 4l9-4 6 3 8 0-6 5-14 1Z','#eff5ed')
    ])
    pieces=[
      # The glacier's surface is low-contrast because the game lives mid-frame.
      stamp('foot',549,833,1.08,.74),stamp('foot',1070,825,1.08,.86),stamp('foot',1641,828,.92,.8),
      stamp('foot',-94,747,1.18,1.49),stamp('grotto',2010,717,1.10,1.23),
      stamp('grotto',-240,801,.66,.64),stamp('foot',2331,841,.80,.77),
      stamp('access',214,789,.83,.60),stamp('hut',*WIDE_HUT),stamp('beacon',278,782,.83),
      stamp('hut',1545,848,.54),stamp('beacon',985,866,.72),
    ]
    return defs,pieces


def foreground():
    defs=gradient('pressureFace',[(0,'#def6ef'),(.19,'#a8d8d8'),(.47,'#67afbf'),(.72,'#5590ad'),(1,'#627d9b')],.25)
    defs+=gradient('pressureTop',[(0,'#fff9e9'),(.45,'#e5f1ef'),(1,'#acccd8')],.23)
    defs+=gradient('facetBlue',[(0,'#c9f2e9'),(.4,'#80c4cb'),(1,'#5796b3')],.26)
    defs+=gradient('bottomLens',[(0,'#b1d9df'),(.38,'#8fbfcc'),(.68,'#a1c7d5'),(1,'#d5e7e9')],.17)
    # All ice sits in perspective: a wide snow-capped plate, cold translucent
    # cut edge and a reflected green-blue band near the base. No live blur.
    defs+=sym('buckled',[
      shape('M-26 16Q18 4 69-1L125 0 168-9 216-8 242-12 276-5 314-7 348 2 328 10 240 16 198 25 123 29 70 28 18 31-32 26Z','#779bad','opacity=".44"'),
      shape('M-6 1L19-11 63-18 91-27 139-26 165-36 190-39 211-33 241-36 271-29 294-24 316-23 338-12 342-3 327 2 307 2 275 10 242 8 209 16 168 15 142 20 110 17 87 22 60 16 35 18 19 13 1 14Z','url(#pressureFace)'),
      shape('M-6 1L19-11 62-18 91-27 139-26 165-36 190-39 211-33 241-36 271-29 294-24 316-23 338-12 313-9 274-11 243-7 207-9 170 0 139-4 115 2 87 0 62 7 39 4 22 7Z','url(#pressureTop)'),
      shape('M-2-1l23-9 40-8 30-9 48 2 28-9 20-2-13 6-28 7-38 0-29 8-27 3-23 7Z','#fff8ec'),
      shape('M39 7l21 1-1 7-18 1Zm51-4 24 1-6 8-17 5Zm72-4 17-4-5 12-10 6Zm43-5 33 2-9 4-4 8-14-1Zm71 1 29-2-4 5-12 2-4 5-13 0Z','#5d9eaf'),
      ink('M72 10l10-2m37-3 17-4 18 2m43-6 8 2m25 4 20-1 11-3m40 0 12-4','#c8f1e5',2.2,.92),
      ink('M104-20l18 7 15-1 14 5m69-18-9 8 3 5-8 4m-178 10 24-4', '#8fbbc5',1.4,.88)
    ])
    defs+=sym('shard',[
        # Each sharp floe was lifted from a sheet: keep its broad faces planar,
        # with a striated side. Not a fantasy quartz cluster.
        shape('M-10 5L4-2 24-3 39-8 69-7 88-1 98 3 89 9 65 12 40 10 18 16Z','#698e9e','opacity=".6"'),
        shape('M0-1L8-22 44-54 51-63 68-58 66-42 77-19 92-6 87 1 67 3 45 10 27 6 10 10Z','url(#facetBlue)'),
        shape('M2-1L12-21 45-51 51-60 57-57 45-35 30-26 19-6Z','#d9f1e6'),
        shape('M30-3l14-24 12-14 5-14 4 0-3 18 10 24-15 8-10 8Z','#93cbd3'),
        shape('M47-6l7-17 8-10 2 8 9 11-12 6Z','#6cabc4'),
        shape('M12-22l7-11 25-24 6-7 18 3 1 4-16-3-20 23-14 9Z','#fbf6e7'),
        ink('M20-15l19-23 9-8m9 29 6-10m-27 13 6-10','#ecfff2',1.4,.76)
    ])
    defs+=sym('bubble',[
       '<ellipse rx="10" ry="3" fill="#7ca7b8" opacity=".68"/>',
       '<ellipse cy="-1.4" rx="7.8" ry="2.6" fill="#e1f6ee" opacity=".90"/>',
       '<ellipse cx="-1" cy="-2" rx="3.3" ry=".8" fill="#fff"/>',
    ])
    defs+=sym('tracks',[
       # The near animal passes before us. Each pair has a cool hollow and a
       # warm rim at the downhill lip, so they cannot be mistaken for debris.
       shape('M-10-3q-4-5-1-8 4-1 8 5l2 3-2 3-4 0Z','#91aebd'),
       shape('M-15-10q2 6 9 10l4-1-1 2-6 0-6-6Z','#f9f7eb'),
       shape('M2-11q-2-4 1-7 4-1 9 5l3 4-3 3-5-2Z','#88a8b9'),
       shape('M1-15q4 6 12 9l2-2-1 4-4 0-7-5Z','#f9f8ee'),
       shape('M-7 5q-1-5 2-5 3 1 6 5l-1 3-4 0Z','#97b1bf'),
    ])
    art=[
       # A recessed lens opens the ice at the bottom edge without suggesting
       # choppy open water: trapped pale bubbles and branching stress planes.
       shape('M-70 1340L30 1301 114 1298 222 1259 291 1263 364 1231 447 1234 539 1204 612 1212 711 1190 646 1212 557 1222 475 1254 406 1251 315 1287 247 1288 147 1342 67 1356-70 1426Z','url(#bottomLens)'),
       shape('M-40 1385l116-60 66-13 96-43 63-3 82-31 70 3 97-33-74 37-79 0-78 34-72 7-96 47-60 9-131 73Z','#7daebd','opacity=".73"'),
       shape('M2262 1448l-29-40-58-21-11-23-50-9-43-33-71-16-23-20-41-6 25-3 60 15 27 16 70 15 33 26 47 11 28 30 52 18 35 34Z','#a8ced4'),
       shape('M1034 1454l16-28 72-39 79-16 25-24 82-25 60-3 57-20 68 6 27-13 81-6 20 4-90 22-33 17-75 0-46 28-62 7-55 27-39 34-65 9-54 28Z','url(#bottomLens)'),
       shape('M1066 1443l58-36 78-17 41-25 45-16 81-11 58-25 60 4 36-15 31-4-27 8-34 19-64-3-56 24-79 12-46 15-41 25-78 20-45 28Z','#77a9b8','opacity=".65"'),
       shape('M1134 1419l50-13 39-26 57-20 76-10 26-10-22 15-76 10-58 21-39 29-49 11Z','#d9eee6'),
       stamp('buckled',-44,1223,1.48,1.45),stamp('shard',33,1225,1.55,1.56),stamp('shard',136,1215,.75,.69),
       stamp('buckled',2100,1278,1.25,1.35),stamp('shard',2361,1260,1.33,1.2),stamp('shard',2300,1263,.5,.66),
       # On phones the field of view is a narrow slice around the centre; a
       # separate pressure ridge is tucked at the edge of that slice under the HUD.
       stamp('buckled',1464,1403,.77,.81),stamp('shard',1513,1388,.94,.91),stamp('shard',1571,1386,.49,.52),
       stamp('buckled',192,1410,.84,.94),stamp('buckled',1886,1384,.7,.71),
    ]
    for x,y,scale in [(128,1333,.83),(153,1324,1.21),(158,1332,.55),(177,1317,.8),(204,1313,.86),
                      (1153,1431,1.14),(1175,1417,.7),(1186,1424,1.0),(1202,1416,.54),(1212,1409,.94),(1240,1399,.63),
                      (1369,1339,.57),(1386,1335,.63),(1393,1340,.44)]:
        art.append(stamp('bubble',x,y,scale))
    for x,y,s,rot in [(1042,1451,1.07,-18),(1063,1418,1.02,-30),(1093,1384,.88,-34),(1122,1358,.79,-39),
                      (1152,1338,.72,-49),(1185,1325,.56,-63),(1217,1316,.44,-72),(1248,1312,.31,-81)]:
        art.append(f'<g transform="translate({x} {y}) rotate({rot})">{stamp("tracks",0,0,s)}</g>')
    return defs,art


def light_definitions():
    # A spread of colour with transparent edges. Compositing a large CSS blur
    # would create another offscreen buffer; this is just gradients in SVG.
    return """<radialGradient id="greenGlaze">
      <stop stop-color="#a2ecca" stop-opacity=".59"/>
      <stop offset=".36" stop-color="#70d4b9" stop-opacity=".36"/>
      <stop offset=".73" stop-color="#5db7bc" stop-opacity=".14"/>
      <stop offset="1" stop-color="#569eb9" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="mauveGlaze">
      <stop stop-color="#b9ace7" stop-opacity=".42"/>
      <stop offset=".46" stop-color="#9389c8" stop-opacity=".22"/>
      <stop offset="1" stop-color="#8885b4" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="lampGlow">
      <stop stop-color="#ffd899" stop-opacity=".66"/>
      <stop offset=".4" stop-color="#e1a16d" stop-opacity=".36"/>
      <stop offset="1" stop-color="#e1a16d" stop-opacity="0"/>
    </radialGradient>"""


def glints(spec):
    return [f'<ellipse rx="{rx}" ry="{ry}" transform="translate({x} {y}) rotate({rot})" fill="url(#{colour})" opacity="{opacity}"/>'
            for x,y,rx,ry,rot,colour,opacity in spec]


def window_glow(x,y,s):
    # Align precisely over the one warm pane in the survey hut symbol.
    return [f'<g transform="translate({x} {y}) scale({s})">',
            '<ellipse cx="34" cy="-24" rx="12.5" ry="10.8" fill="url(#lampGlow)"/>',
            shape('M32-26l5-.8v6l-5 .8Z','#ffe0a2','opacity=".72"'),
            '<ellipse cx="35" cy="4" rx="17.5" ry="4.5" transform="rotate(2 32 4)" fill="url(#lampGlow)" opacity=".51"/>',
            '</g>']


def reflection_plate():
    """Broken glancing light in the compressed planes of the thick ice sheet."""
    art=glints([
        (58,1239,123,12,-13,'greenGlaze',.56), (213,1207,54,5,-13,'greenGlaze',.34),
        (308,1281,82,11,-17,'greenGlaze',.41), (373,1258,39,5,-18,'greenGlaze',.34),
        (644,1201,118,8,-13,'mauveGlaze',.60), (560,1235,51,7,-15,'mauveGlaze',.62),
        (1122,1419,102,12,-26,'greenGlaze',.57), (1209,1376,42,4,-19,'greenGlaze',.68),
        (1288,1377,72,10,-21,'greenGlaze',.64), (1374,1346,35,5,-16,'greenGlaze',.30),
        (1508,1372,61,13,-11,'mauveGlaze',.54), (1650,1379,86,11,-7,'mauveGlaze',.39),
        (1931,1272,135,8,-9,'mauveGlaze',.68), (2105,1253,51,6,-13,'mauveGlaze',.58),
        (2344,1327,110,12,-19,'greenGlaze',.56), (2456,1289,95,8,-17,'greenGlaze',.58),
    ])
    art.extend(window_glow(*WIDE_HUT))
    return light_definitions(),art


def portrait_terrain():
    hills=features()+shoreline()[0]+foreground()[0]
    hills+=gradient('inletSky',[(0,'#c3d5da'),(.38,'#a9c2d1'),(1,'#d6e2df')],.47)
    hills+=gradient('inletIce',[(0,'#c8e2e3'),(.34,'#d2e9e9'),(.67,'#acd3db'),(1,'#9ebfcb')],.23)
    hills+=gradient('drift',[(0,'#fffaf0'),(.45,'#e2eeee'),(1,'#a9c9d7')],.34)
    hills+=gradient('inletDeep',[(0,'#b2d7da'),(.49,'#8ebccd'),(1,'#689bb4')],.16)
    art=[
      # Recompose, don't stretch the wide terrain: softer shoulders high by
      # the game card, and the viewpoint curves past the shore under the HUD.
      shape('M-40 487l46-33 27 0 28-27 29-12 39-38 32 2 34 19 29 25 25 0 29 22 25 33 23-19 30-5 35-35 30-4 44 21 15 18 29 14 31 33 43-32 47-28 23-5 30-27 35-1 21-19 34 7 18 15 37 12 30 28 37 4 31 18V793H-40Z','url(#inletSky)'),
      stamp('mesa',-239,506,.57,.57),stamp('horn',444,455,.71,.70),
      shape('M-30 693Q31 667 81 675l45-3 38 12 41-13 32 1 27 13 44-7 39 19 32-3 33 11 62 9 53-9 34 5 31-18 39-8 30-20 43-8 27 4 49-10 36 17v164H-30Z','url(#horizonS)'),
      shape('M-30 739Q99 721 162 731q29 3 46 13l30 5 26 8 46-6 28 11 49-8 35 6 50-15 51 1 31-11 57-6 30-15 48 4 54-8 30 17v98H-30Z','#a9c9d2'),
      shape('M-30 772q60-11 100-3l45 2 30-5 26 11 48-4 32 15 50-3 35 13 48-2 37 8 47-3 50-27 27 0 41-15 47 4 44-18 59 1 16 12v561H-30Z','url(#inletIce)'),
      # Shore shelf at game height: use it sparingly in the two thin gutters.
      stamp('foot',-13,738,.58,.49),stamp('foot',563,711,.66,.72),stamp('foot',308,763,.44,.39),
      shape('M-20 908l94-10 35-8 73 4 89-19 36 5 92-13 21 3 83-17 39 2 94-17 90-3 24 13-38 16-54 7-37 13-96 1-33 13-90 4-49 14-103 0-45 10-106 0-65 14-141 2Z','#e2eeee','opacity=".55"'),
      shape('M-25 1123l72-21 62-2 48-25 77-3 39-14 65-4 31-10 45-2 33-14 57 3 27-14 64 0 48-24 37-1 70-27v65l-82 24-84 17-54-1-34 16-45-1-53 15-56-4-55 24-65 4-42 20-85 8-46 17-46 2-63 21Z','url(#drift)'),
      shape('M-30 1209l81-28 49-1 46-16 85-8 42-20 65-5 54-23 55 4 50-14 50 1 34-17 54 1 50-13 40-4 52-27v66l-67 15-31 17-89 1-57 25-62 7-45 22-69 6-43 26-64 9-101 38H-38Z','url(#inletDeep)'),
      shape('M-23 1237l74-20 46-1 37-16 43-1 30-9 50 4 21-13 33 1 49-19 25 0 34-15 58 3 68-24 28 2 44-11 32 0 43-12 10 0-41 17-41 3-48 12-27 1-58 23-63 1-42 20-29 0-43 19-39 1-24 13-52-3-26 12-49 5-36 17H-22Z','#d5e8e5','opacity=".77"'),
      shape('M-22 1284l61-17 75-7 26-12 50 1 77-20 34-1 84-37 70-5 44-23 36 3 49-15 54 2 82-26v165Z','url(#drift)'),
      stamp('grotto',5,1121,.45,.55),
      stamp('foot',515,1053,.45,.44),
      stamp('buckled',500,1188,.77,.84),stamp('shard',574,1186,.89,.94),stamp('shard',622,1186,.43,.60),
      stamp('shard',121,1247,.40,.63),stamp('buckled',39,1280,.64,.55),
      # The hut sits below the credits at typical phone heights. Its little
      # raised drift links it to the near slope, not the open sheet of ice.
      shape('M382 1212l40-19 41-9 33 3 22-10 38 1 21 8-17 10-34 2-26 11-30-3-29 9-46-1Z','url(#drift)'),
      shape('M395 1209l30-13 38-7 33 2 21-8 39-3 17 7-31 4-25-2-28 9-33 0-36 11Z','#e6eeeb'),
      stamp('access',485,1193,.86,.79),stamp('hut',*PORTRAIT_HUT),stamp('beacon',527,1189,.55),
      ink('M42 1261l29-8 24 1 21-10m161-12 22-4 19-14 33-3 18-13 41-2 17-12m-133 24-22-8-18 1m188-8 27-6 15-10 26-5m32-1 21-2 25-11 26 1', '#598da7',2.2,.62),
      ink('M46 1258l26-7 22 1 18-9m166-13 19-4 21-14 30-3 19-14 40-2 18-11m-132 25-22-8-18 1m188-8 28-6 15-10 25-4m33-1 20-3 24-10 27 0', '#eaf6ef',2.7,.83),
    ]
    for data in [(352,1197,.53),(363,1191,.61),(370,1195,.40),(384,1188,.51),(392,1187,.36),
                 (431,1166,.58),(442,1161,.40),(63,1248,.30),(76,1247,.48)]:
        art.append(stamp('bubble',*data))
    return hills,art


def portrait_reflection():
    art=glints([
        (82,860,68,10,-5,'mauveGlaze',.49),(634,837,75,12,1,'greenGlaze',.62),
        (468,1190,42,7,-17,'mauveGlaze',.55),(391,1208,84,15,-21,'greenGlaze',.59),
        (323,1231,49,7,-19,'greenGlaze',.64),(257,1248,33,5,-14,'greenGlaze',.49),
        (139,1207,64,13,-8,'greenGlaze',.40),(603,1162,78,8,-6,'mauveGlaze',.59),
        (567,1185,34,7,-10,'greenGlaze',.62),(154,1178,55,11,0,'greenGlaze',.32),
    ])
    art.extend(window_glow(*PORTRAIT_HUT))
    return light_definitions(),art
