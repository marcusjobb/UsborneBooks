# Micropuzzle

**Book**: _[Weird Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q)_   
**Author**: [Usborne Publishing](https://usborne.com/row/books/computer-and-coding-books)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

What's happened? Where are you? Everything appears fairly normal, though you do feel a bit sick. Better take a look round and see if you can find out what's going on. (Hint: try talking to your computer in **two-word sentences**.)

This is a mini-adventure game. If you have never played an adventure before, the object is to escape. You wake up in a yellow front room with 100 moves before the Maximiser self-destructs, and every command you type costs one of them.

## Pseudocode

```plaintext
LOAD the rooms, their exits, the verbs, the nouns and where each object starts
SET room to the yellow front room, time to 100 and bonus to 8
LOOP
    DISPLAY the room, the objects in it, the exits and the last message
    ASK "WHAT WILL YOU DO NOW"
    SPLIT the answer into a verb and a noun
    IF the verb or the noun is not understood THEN prepare a complaint
    SUBTRACT 1 from time
    PERFORM the verb:
        GO, N, S, W, E, U, D -> move if the room has an exit that way
        GET, TAKE, PUT, LEAVE -> move objects between room and pockets
        OPEN, EXAMINE, READ -> look closer, open the bottle or the box
        TIE, CLIMB, POINT, EAT, UNLOCK, TYPE, PRESS -> use the things you found
        I, SCORE -> list what you carry or show your score
END LOOP when the Maximiser works or time is up
DISPLAY the last message and GAME OVER
IF time is left THEN DISPLAY the score
```

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Load rooms, exits, verbs, nouns and objects]
    B --> C[Wake up in the yellow front room with 100 moves]
    C --> D[Show room, objects, exits and message]
    D --> E[Ask what to do]
    E --> F[Split into verb and noun]
    F --> G[Use up one move]
    G --> H[Perform the verb]
    H --> I{Maximiser works?}
    I -->|Yes| J[Show message, GAME OVER and score]
    I -->|No| K{Moves left?}
    K -->|Yes| D
    K -->|No| L[Out of time, GAME OVER]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 GOSUB 3000
20 CLS
30 PRINT "MICRO PUZZLE"
40 PRINT "============"
50 GOSUB 9000+R*10
60 IF R=20 AND F(9)=0 THEN PRINT "YOU ARE CONFRONTED BY A LARGE CAT"
70 FOR I=1 TO G
80 IF L(I)=R AND F(I)=0 THEN GOSUB 7330
90 NEXT I
100 PRINT
110 PRINT "YOU CAN GO ";
112 LET T$=R$(R*4-3 TO R*4)
114 GOSUB 5000
120 FOR I=1 TO LEN T$
125 PRINT T$(I);",";
130 NEXT I
140 PRINT
145 PRINT "------------------"
150 PRINT M$
155 LET M$="WHAT?"
160 IF F(16)=1 THEN PRINT "SELF DESTRUCT COUNTDOWN AT :";TL
170 PRINT "WHAT WILL YOU DO NOW"
175 INPUT Q$
180 LET V$=""
182 LET W$=""
184 LET VB=0
186 LET OB=0
188 LET LI=LEN Q$
190 FOR I=1 TO LI
200 IF Q$(I)=" " AND LEN V$=0 THEN LET V$=Q$( TO I-1)
205 IF LEN V$=0 THEN GOTO 240
210 IF I=LI THEN GOTO 240
215 IF Q$(I+1)=" " THEN GOTO 240
220 LET W$=Q$(I+1 TO )
225 LET I=LI
240 NEXT I
245 IF LEN W$=0 THEN LET V$=Q$
250 IF LEN V$>7 THEN GOTO 270
252 LET P$=V$+"       "
255 FOR I=1 TO NV
260 IF P$( TO 7)=H$(I*7-6 TO I*7) THEN LET VB=I
265 NEXT I
270 GOSUB 440
280 IF VB=0 THEN LET VB=NV+1
290 IF LEN W$>0 AND OB=0 THEN LET M$="THAT IS SILLY"
300 IF LEN W$=0 THEN LET M$="I NEED TWO WORDS"
310 IF VB>NV AND OB>0 THEN LET M$="YOU CANNOT "+Q$
320 IF VB>NV AND OB=0 THEN LET M$="YOU DO NOT MAKE SENSE"
330 IF VB<NV AND OB>0 AND OB<=G THEN LET M$="YOU DO NOT HAVE "+W$
340 LET TL=TL-1
350 IF VB=1 THEN GOSUB 480
352 IF VB>1 AND VB<9 THEN GOSUB 550
354 IF VB=9 THEN GOSUB 760
356 IF VB=10 OR VB=11 THEN GOSUB 790
358 IF VB=12 THEN GOSUB 860
360 IF VB=13 THEN GOSUB 920
362 IF VB=14 THEN GOSUB 970
364 IF VB=15 THEN GOSUB 1080
366 IF VB=16 THEN GOSUB 1100
368 IF VB=17 THEN GOSUB 1180
370 IF VB=18 THEN GOSUB 1250
372 IF VB=19 THEN GOSUB 1320
374 IF VB=20 THEN GOSUB 1340
376 IF VB=21 THEN GOSUB 1370
378 IF VB=22 THEN GOSUB 1400
380 IF VB=23 THEN GOSUB 1460
382 IF VB=24 THEN CLS
384 IF VB=24 THEN GOSUB 1510
390 IF F(14)=0 AND TL>0 THEN GOTO 20
400 IF TL<1 THEN LET M$="YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED."
405 CLS
410 PRINT M$
415 PRINT "GAME OVER"
420 IF TL>0 THEN GOSUB 1510
430 STOP
440 IF LEN W$=0 THEN RETURN
442 IF LEN W$>14 THEN RETURN
444 LET P$=W$+"              "
446 FOR I=1 TO NW
448 IF P$( TO 14)=O$(I*14-13 TO I*14) THEN LET OB=I
450 NEXT I
460 RETURN
480 CLS
485 PRINT "YOU ARE CARRYING:"
490 FOR I=1 TO G
500 IF L(I)=25 THEN GOSUB 7380
510 NEXT I
520 LET M$=""
525 PRINT
530 GOSUB 1550
540 RETURN
550 LET D=0
560 IF OB=0 THEN LET D=VB-2
570 IF OB>24 THEN LET D=OB-24
580 IF R=19 AND D=6 THEN LET D=4
590 IF R=20 AND D=6 THEN LET D=4
600 IF R=20 AND D=5 THEN LET D=3
610 IF F(9)=0 AND R=20 AND D=4 THEN GOTO 6000
620 IF R=2 AND L(1)=25 AND D=3 THEN GOTO 6030
630 IF R=7 AND F(3)=0 THEN GOTO 6060
640 LET F(13)=0
645 LET T$=R$(R*4-3 TO R*4)
647 GOSUB 5000
650 FOR I=1 TO LEN T$
660 LET U$=T$(I)
670 IF U$="N" AND D=1 AND F(13)=0 THEN GOSUB 6090
680 IF U$="S" AND D=2 AND F(13)=0 THEN GOSUB 6130
690 IF U$="W" AND D=3 AND F(13)=0 THEN GOSUB 6170
700 IF U$="E" AND D=4 AND F(13)=0 THEN GOSUB 6210
710 NEXT I
720 LET M$="OK"
730 IF F(13)=0 THEN LET M$="YOU CANNOT GO THAT WAY"
740 IF D<1 THEN LET M$="GO WHERE?"
750 RETURN
760 LET M$="ARE YOU PRACTISING FOR THE OLYMPICS?"
770 IF F(10)=1 AND (R=9 OR R=3) THEN LET M$="IT IS TOO FAR TO JUMP"
780 RETURN
790 IF OB=8 THEN GOTO 6250
800 IF OB>G THEN GOTO 6280
805 IF OB=0 THEN GOTO 6310
810 IF L(OB)<>R THEN LET M$="IT IS NOT HERE"
820 IF F(OB)<>0 THEN LET M$="WHAT "+W$+"?"
830 IF L(OB)=25 THEN LET M$="YOU ALREADY HAVE IT"
840 IF L(OB)=R AND F(OB)=0 THEN GOSUB 6340
850 RETURN
860 GOSUB 7430
865 IF LC<25 THEN RETURN
870 LET M$="NOT REALLY."
875 IF OB<>1 THEN RETURN
880 PRINT "PUT KEY WHERE"
890 INPUT W$
895 IF LEN W$>0 THEN GOSUB 440
900 IF OB=8 OR W$="ON TRAIN" THEN GOSUB 6380
910 RETURN
920 IF F(11)=0 AND L(7)=25 THEN GOSUB 6430
930 IF F(11)=1 AND L(7)=25 AND R=20 THEN GOSUB 6490
940 IF R=21 AND OB=24 THEN GOSUB 6530
950 IF OB=16 THEN GOSUB 970
960 RETURN
970 LET M$="NOTHING OF INTEREST"
980 IF OB=16 AND R=12 THEN GOSUB 6570
990 IF OB=24 AND R=21 THEN LET M$="SOMETHING INSIDE"
1000 IF OB=19 AND R=24 THEN GOSUB 1400
1010 IF OB=23 AND R=12 THEN LET M$="IT IS JUST A BOX WITH PHOTO STUCK ON"
1020 IF OB=7 THEN LET M$="IT CONTAINS A LARGE FLY"
1030 IF OB=9 AND R=20 AND F(9)=0 THEN LET M$="IT BITES AND SCRATCHES."
1040 IF OB=4 THEN GOSUB 1080
1050 IF OB=1 AND L(1)=25 THEN LET M$="THE NUMBER \"111\" IS ENGRAVED ON IT"
1060 IF OB=6 AND L(6)=25 THEN LET M$="THERE IS A BIG RED BUTTON"
1070 RETURN
1080 LET M$="NOTHING OF INTEREST"
1085 IF OB=4 AND L(4)=25 THEN LET M$="TERMINAL PASSWORD=GROCER"
1090 RETURN
1100 IF OB<>5 THEN GOTO 6610
1110 IF L(5)<25 THEN RETURN
1120 LET W$=""
1125 PRINT "TIE THE THREAD TO WHAT"
1130 INPUT W$
1140 IF LEN W$>0 THEN GOSUB 440
1150 LET M$="CANNOT TIE IT TO "+W$
1160 IF OB=13 AND R=9 THEN GOSUB 6640
1170 RETURN
1180 IF OB=5 AND F(5)=0 THEN LET M$="IT IS NOT TIED TO ANYTHING."
1190 IF OB=5 AND R=9 AND F(5)=1 THEN GOTO 6690
1200 IF OB=5 AND R=8 AND F(5)=1 THEN GOSUB 6740
1210 IF OB=13 AND R=9 THEN LET M$="IT IS TOO SMOOTH TO CLIMB"
1220 IF OB=31 AND R=19 THEN GOSUB 6790
1230 IF OB=31 AND R=20 THEN GOSUB 6830
1240 RETURN
1250 IF OB<>6 OR L(6)<>25 THEN RETURN
1260 LET W$=""
1265 PRINT "POINT IT AT WHAT"
1270 INPUT W$
1280 IF LEN W$>0 THEN GOSUB 440
1290 IF OB=22 THEN LET F(6)=1
1300 LET M$="VERY WELL"
1310 RETURN
1320 IF OB=3 AND L(3)=25 THEN GOSUB 6870
1330 RETURN
1340 IF R=24 AND L(1)<25 AND (OB=19 OR OB=17) THEN GOSUB 6910
1350 IF R=24 AND L(1)=25 AND (OB=19 OR OB=17) THEN GOSUB 6960
1360 RETURN
1370 IF OB=3 AND R=7 AND L(3)=25 THEN GOSUB 7000
1375 GOSUB 7430
1380 IF LC=25 THEN GOSUB 7060
1390 RETURN
1400 IF R<>24 THEN GOTO 7100
1410 IF F(12)=0 THEN GOTO 7130
1420 LET M$="THE TERMINAL ECHOES :"+W$
1430 IF OB=18 THEN GOSUB 7160
1440 IF OB=20 THEN LET M$="TERMINAL ID"
1450 RETURN
1460 IF R=14 AND OB=11 AND L(8)=22 THEN GOTO 7200
1470 IF R=14 AND OB=11 AND L(8)=14 THEN GOSUB 7240
1480 IF F(15)=1 THEN LET L(1)=L(8)
1490 IF OB=21 AND F(6)=1 AND L(6)=25 AND R=18 AND F(17)=1 THEN GOSUB 7280
1500 RETURN
1510 LET S=0
1515 FOR I=1 TO G
1520 IF L(I)=25 THEN LET S=S+1
1530 NEXT I
1540 LET S=S+B
1545 PRINT "YOUR SCORE = ";S
1550 IF F(14)=1 THEN RETURN
1552 PRINT "PRESS RETURN TO CONTINUE"
1554 INPUT Q$
1560 RETURN
3000 LET NV=24
3002 LET NW=31
3004 LET G=8
3008 DIM L(8)
3010 DIM F(17)
3100 LET H$="I      GO     N      S      W      E      "
3102 LET H$=H$+"U      D      JUMP   GET    TAKE   PUT    "
3104 LET H$=H$+"OPEN   EXAMINEREAD   TIE    CLIMB  POINT  "
3106 LET H$=H$+"EAT    UNLOCK LEAVE  TYPE   PRESS  SCORE  "
3200 LET R$="SE  SW  SE  SWE WE  SW  NS  NS  "
3202 LET R$=R$+"NE  NW  EW  NW  NS  NE  EW  W   "
3204 LET R$=R$+"S   S   NED EWUDEW  EW  NEW NW  "
3300 LET O$="KEY           CASSETTE      CHEESE        PAPER         "
3302 LET O$=O$+"THREAD        REMOTE-CONTROLBOTTLE        TRAIN         "
3304 LET O$=O$+"CAT           DOOR          SWITCH        TUNNEL        "
3306 LET O$=O$+"TREE          HOLE          MOUSE         VIDEO         "
3308 LET O$=O$+"COMPUTER      GROCER        TERMINAL      111           "
3310 LET O$=O$+"BUTTON        MAXIMISER     TV            BOX           "
3312 LET O$=O$+"NORTH         SOUTH         WEST          EAST          "
3314 LET O$=O$+"UP            DOWN          STOOL         "
3400 LET L(1)=16
3402 LET L(2)=12
3404 LET L(3)=3
3406 LET L(4)=21
3408 LET L(5)=5
3410 LET L(6)=17
3412 LET L(7)=19
3414 LET L(8)=14
3416 LET F(10)=1
3418 LET F(4)=1
3420 LET F(2)=1
3422 LET R=11
3424 LET B=8
3426 LET TL=100
3428 LET M$="YOU AWAKEN.."
3430 RETURN
5000 IF LEN T$=0 THEN RETURN
5010 IF T$(LEN T$)<>" " THEN RETURN
5020 LET T$=T$( TO LEN T$-1)
5030 GOTO 5000
6000 LET M$="THE CAT WILL NOT LET YOU"
6010 RETURN
6030 LET M$="YOU CANNOT TAKE THE KEY THROUGH"
6040 RETURN
6060 LET M$="AN ANGRY MOUSE BARS YOUR WAY"
6070 RETURN
6090 LET R=R-6
6100 LET F(13)=1
6110 RETURN
6130 LET R=R+6
6140 LET F(13)=1
6150 RETURN
6170 LET R=R-1
6180 LET F(13)=1
6190 RETURN
6210 LET R=R+1
6220 LET F(13)=1
6230 RETURN
6250 LET M$=V$+" THE "+W$+" EH? VERY FUNNY."
6260 RETURN
6280 LET M$="I CANNOT GET THE "+W$
6290 RETURN
6310 LET M$="IT IS NOT HERE"
6320 RETURN
6340 LET L(OB)=25
6350 LET M$="YOU HAVE THE "+W$
6360 RETURN
6380 LET M$="WELL DONE."
6390 LET F(15)=1
6400 LET L(1)=R
6410 RETURN
6430 LET F(11)=1
6440 LET F(3)=0
6450 LET L(3)=0
6460 LET M$="A LOUDLY BUZZING FLY FLIES OUT"
6470 RETURN
6490 LET F(9)=1
6500 LET M$=M$+" AND THE CAT CHASES AFTER IT."
6510 RETURN
6530 LET F(4)=0
6540 LET M$="DUST SETTLES"
6550 RETURN
6570 LET F(2)=0
6580 LET M$="IT IS A MICRO - VCR"
6590 RETURN
6610 LET M$="CANNOT TIE "+W$
6620 RETURN
6640 LET F(5)=1
6650 LET L(5)=0
6660 LET M$="IT IS SECURELY TIED."
6670 RETURN
6690 LET R=8
6700 LET F(10)=0
6710 LET M$="OK"
6720 RETURN
6740 LET R=9
6750 LET F(10)=1
6760 LET M$="OK"
6770 RETURN
6790 LET OB=30
6800 GOSUB 550
6810 RETURN
6830 LET OB=29
6840 GOSUB 550
6850 RETURN
6870 LET L(3)=0
6880 LET M$="MUNCH CHOMP"
6890 RETURN
6910 LET M$="** TAMPER **"
6920 LET TL=TL-12
6930 LET F(16)=1
6940 RETURN
6960 LET F(12)=1
6970 LET M$="TERMINAL ACTIVE"
6980 RETURN
7000 LET F(3)=1
7010 LET L(3)=0
7020 LET B=B+1
7030 LET M$="THE MOUSE RUNS OFF WITH IT."
7040 RETURN
7060 LET L(OB)=R
7070 LET M$="DONE"
7080 RETURN
7100 LET M$="NOTHING HERE TO TYPE ON."
7110 RETURN
7130 LET M$="THIS TERMINAL IS NON-ACTIVATED"
7140 RETURN
7160 LET M$="CODEWORD ACCEPTED"
7170 LET F(17)=1
7180 RETURN
7200 LET L(8)=14
7210 LET M$="THE TRAIN CHUGS INTO SIGHT AND STOPS HERE"
7220 RETURN
7240 LET L(8)=22
7250 LET M$="THE TRAIN CHUGS AWAY AND INTO A TUNNEL"
7260 RETURN
7280 LET B=B+10
7290 LET M$="THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE"
7300 LET F(14)=1
7310 RETURN
7330 LET T$=O$(I*14-13 TO I*14)
7340 GOSUB 5000
7350 PRINT "THERE IS A ";T$;" HERE."
7360 RETURN
7380 LET T$=O$(I*14-13 TO I*14)
7390 GOSUB 5000
7400 PRINT T$;",";
7410 RETURN
7430 LET LC=0
7440 IF OB>0 AND OB<=G THEN LET LC=L(OB)
7450 RETURN
9010 PRINT "YOU ARE INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE"
9015 RETURN
9020 PRINT "YOU ARE AT A MOUSEHOLE IN A CORNER OF THE ROOM"
9025 RETURN
9030 PRINT "YOU ARE ON THE EDGE OF A HIGH TABLE"
9035 RETURN
9040 PRINT "YOU ARE AT THE BACK OF A HALLWAY"
9045 RETURN
9050 PRINT "YOU ARE IN A STORAGE ROOM"
9055 RETURN
9060 PRINT "YOU ARE IN THE KITCHEN"
9065 RETURN
9070 PRINT "YOU ARE FURTHER DOWN A DARK SMELLY TUNNEL"
9075 RETURN
9080 PRINT "YOU ARE BY A RAILWAY SIDING"
9085 RETURN
9090 PRINT "YOU ARE AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE"
9095 RETURN
9100 PRINT "YOU ARE OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE"
9105 RETURN
9110 PRINT "YOU ARE IN A YELLOW FRONT ROOM"
9115 RETURN
9120 PRINT "YOU ARE BY A TV SET AND A RECORDER"
9125 RETURN
9130 PRINT "YOU ARE AT THE END OF A DARK TUNNEL"
9135 RETURN
9140 PRINT "YOU ARE BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS"
9145 RETURN
9150 PRINT "YOU ARE ALONGSIDE THE WINDING TRACK"
9155 RETURN
9160 PRINT "YOU ARE AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL"
9165 RETURN
9170 PRINT "YOU ARE BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS"
9175 RETURN
9180 PRINT "YOU ARE STANDING ON THE MAXIMISER PAD"
9185 RETURN
9190 PRINT "YOU ARE ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY"
9195 RETURN
9200 PRINT "YOU ARE ON A SHORT STEP STOOL"
9205 RETURN
9210 PRINT "YOU ARE ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS"
9215 RETURN
9220 PRINT "YOU ARE AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES"
9225 RETURN
9230 PRINT "YOU ARE AT THE BASE OF A SWIVEL CHIAR"
9235 RETURN
9240 PRINT "YOU ARE STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK"
9245 RETURN
```

</details>

## Modern Implementations

Every port keeps the book's design: a 24-room grid, one list of verbs and one of nouns, a place for each object (`25` means *you carry it*), a handful of flags, and a parser that splits what you type into two words. The BASIC arrays start at 1, so the rooms, verbs and nouns do too, and the quirks of the original are kept on purpose (the angry mouse blocks every direction, and pressing anything takes the key with the train). The one place the BASIC would stop with a subscript error, `PUT CAT`, is handled quietly. Type in capitals or not, the games shout your words for you.

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Globalization;

// Micro Puzzle: a mini text adventure. Arrays are 1-based like the BASIC original (index 0 is unused).
class Micropuzzle
{
    // Verbs, in the order of the BASIC DATA lines
    const int Inventory = 1, Go = 2, Jump = 9, Get = 10, Take = 11, Put = 12, Open = 13, Examine = 14,
              Read = 15, Tie = 16, Climb = 17, Point = 18, Eat = 19, Unlock = 20, Leave = 21,
              Type = 22, Press = 23, Score = 24, Unknown = 25;

    // Nouns 1-8 are the objects you can carry, the rest are things you can only look at or use
    const int Key = 1, Cassette = 2, Cheese = 3, Paper = 4, Thread = 5, Remote = 6, Bottle = 7, Train = 8,
              Cat = 9, Switch = 11, Tree = 13, Video = 16, Computer = 17, Grocer = 18, Terminal = 19,
              Number111 = 20, Button = 21, Maximiser = 22, Tv = 23, Box = 24, Stool = 31;

    // Flags (F in the BASIC listing). Flags 1-8 hide the object with the same number.
    const int CassetteHidden = 2, MouseFed = 3, PaperHidden = 4, ThreadTied = 5, RemoteAimed = 6,
              CatGone = 9, OnTable = 10, FlyReleased = 11, TerminalOn = 12, Moved = 13, Won = 14,
              KeyOnTrain = 15, Countdown = 16, CodeAccepted = 17;

    const int Items = 8, Carried = 25;

    static readonly string[] Rooms =
    {
        "",
        "INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE",
        "AT A MOUSEHOLE IN A CORNER OF THE ROOM",
        "ON THE EDGE OF A HIGH TABLE",
        "AT THE BACK OF A HALLWAY",
        "IN A STORAGE ROOM",
        "IN THE KITCHEN",
        "FURTHER DOWN A DARK SMELLY TUNNEL",
        "BY A RAILWAY SIDING",
        "AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE",
        "OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE",
        "IN A YELLOW FRONT ROOM",
        "BY A TV SET AND A RECORDER",
        "AT THE END OF A DARK TUNNEL",
        "BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS",
        "ALONGSIDE THE WINDING TRACK",
        "AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL",
        "BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS",
        "STANDING ON THE MAXIMISER PAD",
        "ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY",
        "ON A SHORT STEP STOOL",
        "ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS",
        "AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES",
        "AT THE BASE OF A SWIVEL CHIAR",
        "STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK",
    };

    // The rooms form a grid, six per row. These letters say which ways out each room has.
    static readonly string[] Exits =
    {
        "", "SE", "SW", "SE", "SWE", "WE", "SW", "NS", "NS", "NE", "NW", "EW", "NW",
        "NS", "NE", "EW", "W", "S", "S", "NED", "EWUD", "EW", "EW", "NEW", "NW",
    };

    static readonly string[] Verbs =
    {
        "", "I", "GO", "N", "S", "W", "E", "U", "D", "JUMP", "GET", "TAKE", "PUT", "OPEN",
        "EXAMINE", "READ", "TIE", "CLIMB", "POINT", "EAT", "UNLOCK", "LEAVE", "TYPE", "PRESS", "SCORE",
    };

    static readonly string[] Nouns =
    {
        "", "KEY", "CASSETTE", "CHEESE", "PAPER", "THREAD", "REMOTE-CONTROL", "BOTTLE", "TRAIN", "CAT",
        "DOOR", "SWITCH", "TUNNEL", "TREE", "HOLE", "MOUSE", "VIDEO", "COMPUTER", "GROCER", "TERMINAL",
        "111", "BUTTON", "MAXIMISER", "TV", "BOX", "NORTH", "SOUTH", "WEST", "EAST", "UP", "DOWN", "STOOL",
    };

    // Where each object starts
    static readonly int[] StartRoom = { 0, 16, 12, 3, 21, 5, 17, 19, 14 };

    static int room = 11, bonus = 8, timeLeft = 100;
    static string message = "YOU AWAKEN..";
    static readonly int[] loc = new int[Items + 1];    // L: room of each object, 25 = carried, 0 = gone
    static readonly int[] flag = new int[18];          // F
    static string verbWord = "", nounWord = "";
    static int verb, obj;

    class EndOfInput : Exception { }

    static string Num(int n) => n.ToString(CultureInfo.InvariantCulture);

    // BASIC string functions (1-based, forgiving about the length)
    static string Mid(string s, int start, int len) =>
        start < 1 || start > s.Length ? "" : s.Substring(start - 1, Math.Min(len, s.Length - start + 1));
    static string Left(string s, int n) => n <= 0 ? "" : s.Substring(0, Math.Min(n, s.Length));
    static string Right(string s, int n) => n <= 0 ? "" : s.Substring(s.Length - Math.Min(n, s.Length));

    // Objects outside 1-8 are never carried (the original would stop with a subscript error)
    static int Loc(int o) => o >= 0 && o <= Items ? loc[o] : 0;

    static string Ask()
    {
        Console.Write("> ");
        string? line = Console.ReadLine();
        if (line is null) throw new EndOfInput();
        return line.ToUpperInvariant();
    }

    static void Main()
    {
        for (int i = 1; i <= Items; i++) loc[i] = StartRoom[i];
        flag[OnTable] = 1; flag[PaperHidden] = 1; flag[CassetteHidden] = 1;
        try { Play(); }
        catch (EndOfInput) { }
    }

    static void Play()
    {
        do
        {
            ShowRoom();
            string input = Ask();
            ParseCommand(input);
            timeLeft--;
            if (verb > Inventory + 13) RunLateVerb(); else RunEarlyVerb();
        } while (flag[Won] == 0 && timeLeft > 0);

        if (timeLeft < 1) message = "YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED!";
        Console.WriteLine(message);
        Console.WriteLine("GAME OVER");
        if (timeLeft > 0) ShowScore();
    }

    static void ShowRoom()
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine("MICRO PUZZLE");
        Console.WriteLine("============");
        Console.WriteLine("YOU ARE " + Rooms[room]);
        if (room == 20 && flag[CatGone] == 0) Console.WriteLine("YOU ARE CONFRONTED BY A LARGE CAT");
        for (int i = 1; i <= Items; i++)
            if (loc[i] == room && flag[i] == 0) Console.WriteLine("THERE IS A " + Nouns[i] + " HERE.");
        Console.WriteLine();
        Console.Write("YOU CAN GO ");
        foreach (char c in Exits[room]) Console.Write(c + ",");
        Console.WriteLine();
        Console.WriteLine("------------------");
        Console.WriteLine(message);
        message = "WHAT?";
        if (flag[Countdown] == 1) Console.WriteLine("SELF DESTRUCT COUNTDOWN AT :" + Num(timeLeft));
        Console.WriteLine("WHAT WILL YOU DO NOW");
    }

    // Lines 180-330: split into two words and look them up
    static void ParseCommand(string q)
    {
        verbWord = ""; nounWord = ""; verb = 0; obj = 0;
        int li = q.Length;
        for (int i = 1; i <= li; i++)
        {
            if (Mid(q, i, 1) == " " && verbWord == "") verbWord = Left(q, i - 1);
            if (Mid(q, i + 1, 1) != " " && verbWord != "") { nounWord = Right(q, li - i); i = li; }
        }
        if (nounWord == "") verbWord = q;
        for (int i = 1; i < Verbs.Length; i++)
            if (verbWord == Verbs[i]) verb = i;
        FindNoun();
        if (verb == 0) verb = Unknown;
        if (nounWord != "" && obj == 0) message = "THAT IS SILLY";
        if (nounWord == "") message = "I NEED TWO WORDS";
        if (verb > Score && obj > 0) message = "YOU CAN'T " + q;
        if (verb > Score && obj == 0) message = "YOU DO NOT MAKE SENSE";
        if (verb < Score && obj > 0 && obj <= Items) message = "YOU DO NOT HAVE " + nounWord;
    }

    // Lines 440-470: is the second word a known noun?
    static void FindNoun()
    {
        for (int i = 1; i < Nouns.Length; i++)
            if (nounWord == Nouns[i]) obj = i;
    }

    static void RunEarlyVerb()
    {
        switch (verb)
        {
            case Inventory: ShowInventory(); break;
            case >= Go and <= 8: Walk(); break;
            case Jump: DoJump(); break;
            case Get or Take: DoGet(); break;
            case Put: DoPut(); break;
            case Open: DoOpen(); break;
            case Examine: DoExamine(); break;
        }
    }

    static void RunLateVerb()
    {
        switch (verb)
        {
            case Read: DoRead(); break;
            case Tie: DoTie(); break;
            case Climb: DoClimb(); break;
            case Point: DoPoint(); break;
            case Eat: DoEat(); break;
            case Unlock: DoUnlock(); break;
            case Leave: DoLeave(); break;
            case Type: DoType(); break;
            case Press: DoPress(); break;
            case Score: ShowScore(); break;
        }
    }

    static void ShowInventory()
    {
        Console.WriteLine("YOU ARE CARRYING:");
        for (int i = 1; i <= Items; i++)
            if (loc[i] == Carried) Console.Write(Nouns[i] + ",");
        message = "";
        Console.WriteLine();
        Pause();
    }

    static void Walk()
    {
        int dir = 0;
        if (obj == 0) dir = verb - 2;
        if (obj > 24) dir = obj - 24;
        if (room == 19 && dir == 6) dir = 4;
        if (room == 20 && dir == 6) dir = 4;
        if (room == 20 && dir == 5) dir = 3;
        if (flag[CatGone] == 0 && room == 20 && dir == 4) { message = "THE CAT WILL NOT LET YOU"; return; }
        if (room == 2 && loc[Key] == Carried && dir == 3) { message = "YOU CANNOT TAKE THE KEY THROUGH"; return; }
        if (room == 7 && flag[MouseFed] == 0) { message = "AN ANGRY MOUSE BARS YOUR WAY"; return; }
        flag[Moved] = 0;
        foreach (char c in Exits[room])
        {
            if (flag[Moved] != 0) break;
            if (c == 'N' && dir == 1) { room -= 6; flag[Moved] = 1; }
            else if (c == 'S' && dir == 2) { room += 6; flag[Moved] = 1; }
            else if (c == 'W' && dir == 3) { room -= 1; flag[Moved] = 1; }
            else if (c == 'E' && dir == 4) { room += 1; flag[Moved] = 1; }
        }
        message = "OK";
        if (flag[Moved] == 0) message = "YOU CANNOT GO THAT WAY";
        if (dir < 1) message = "GO WHERE?";
    }

    static void DoJump()
    {
        message = "ARE YOU PRACTISING FOR THE OLYMPICS?";
        if (flag[OnTable] == 1 && (room == 9 || room == 3)) message = "IT IS TOO FAR TO JUMP";
    }

    static void DoGet()
    {
        if (obj == Train) { message = verbWord + " THE " + nounWord + " EH? VERY FUNNY!"; return; }
        if (obj > Items) { message = "I CANNOT GET THE " + nounWord; return; }
        if (loc[obj] != room) message = "IT IS NOT HERE";
        if (flag[obj] != 0) message = "WHAT " + nounWord + "?";
        if (loc[obj] == Carried) message = "YOU ALREADY HAVE IT";
        if (obj > 0 && loc[obj] == room && flag[obj] == 0) { loc[obj] = Carried; message = "YOU HAVE THE " + nounWord; }
    }

    static void DoPut()
    {
        if (Loc(obj) < Carried) return;
        message = "NOT REALLY!";
        if (obj != Key) return;
        Console.WriteLine("PUT KEY WHERE");
        nounWord = Ask();
        if (nounWord != "") FindNoun();
        if (obj == Train || nounWord == "ON " + Nouns[Train])
        {
            message = "WELL DONE!";
            flag[KeyOnTrain] = 1;
            loc[Key] = room;
        }
    }

    static void DoOpen()
    {
        if (flag[FlyReleased] == 0 && loc[Bottle] == Carried)
        {
            flag[FlyReleased] = 1; flag[MouseFed] = 0; loc[Cheese] = 0;
            message = "A LOUDLY BUZZING FLY FLIES OUT";
        }
        if (flag[FlyReleased] == 1 && loc[Bottle] == Carried && room == 20)
        {
            flag[CatGone] = 1;
            message += " AND THE CAT CHASES AFTER IT!";
        }
        if (room == 21 && obj == Box) { flag[PaperHidden] = 0; message = "DUST SETTLES"; }
        if (obj == Video) DoExamine();
    }

    static void DoExamine()
    {
        message = "NOTHING OF INTEREST";
        if (obj == Video && room == 12) { flag[CassetteHidden] = 0; message = "IT IS A MICRO - VCR"; }
        if (obj == Box && room == 21) message = "SOMETHING INSIDE";
        if (obj == Terminal && room == 24) DoType();
        if (obj == Tv && room == 12) message = "IT IS JUST A BOX WITH PHOTO STUCK ON";
        if (obj == Bottle) message = "IT CONTAINS A LARGE FLY";
        if (obj == Cat && room == 20 && flag[CatGone] == 0) message = "IT BITES AND SCRATCHES!";
        if (obj == Paper) DoRead();
        if (obj == Key && loc[Key] == Carried) message = "THE NUMBER '111' IS ENGRAVED ON IT";
        if (obj == Remote && loc[Remote] == Carried) message = "THERE IS A BIG RED BUTTON";
    }

    static void DoRead()
    {
        message = "NOTHING OF INTEREST";
        if (obj == Paper && loc[Paper] == Carried) message = "TERMINAL PASSWORD=" + Nouns[Grocer];
    }

    static void DoTie()
    {
        if (obj != Thread) { message = "CANNOT TIE " + nounWord; return; }
        if (loc[Thread] < Carried) return;
        nounWord = "";
        Console.WriteLine("TIE THE THREAD TO WHAT");
        nounWord = Ask();
        if (nounWord != "") FindNoun();
        message = "CANNOT TIE IT TO " + nounWord;
        if (obj == Tree && room == 9)
        {
            flag[ThreadTied] = 1; loc[Thread] = 0;
            message = "IT IS SECURELY TIED.";
        }
    }

    static void DoClimb()
    {
        if (obj == Thread && flag[ThreadTied] == 0) message = "IT IS NOT TIED TO ANYTHING!";
        if (obj == Thread && room == 9 && flag[ThreadTied] == 1) { room = 8; flag[OnTable] = 0; message = "OK"; return; }
        if (obj == Thread && room == 8 && flag[ThreadTied] == 1) { room = 9; flag[OnTable] = 1; message = "OK"; }
        if (obj == Tree && room == 9) message = "IT IS TOO SMOOTH TO CLIMB";
        if (obj == Stool && room == 19) { obj = 30; Walk(); }   // "down" from the shelf is east, onto the stool
        if (obj == Stool && room == 20) { obj = 29; Walk(); }   // "up" from the stool is west, back to the shelf
    }

    static void DoPoint()
    {
        if (obj != Remote || loc[Remote] != Carried) return;
        nounWord = "";
        Console.WriteLine("POINT IT AT WHAT");
        nounWord = Ask();
        if (nounWord != "") FindNoun();
        if (obj == Maximiser) flag[RemoteAimed] = 1;
        message = "VERY WELL";
    }

    static void DoEat()
    {
        if (obj == Cheese && loc[Cheese] == Carried) { loc[Cheese] = 0; message = "MUNCH CHOMP"; }
    }

    static void DoUnlock()
    {
        bool atLock = (obj == Terminal || obj == Computer) && room == 24;
        if (atLock && loc[Key] < Carried)
        {
            message = "*! TAMPER *!";
            timeLeft -= 12;
            flag[Countdown] = 1;
        }
        if (atLock && loc[Key] == Carried) { flag[TerminalOn] = 1; message = "TERMINAL ACTIVE"; }
    }

    static void DoLeave()
    {
        if (obj == Cheese && room == 7 && loc[Cheese] == Carried)
        {
            flag[MouseFed] = 1; loc[Cheese] = 0; bonus++;
            message = "THE MOUSE RUNS OFF WITH IT.";
        }
        if (Loc(obj) == Carried) { loc[obj] = room; message = "DONE"; }
    }

    static void DoType()
    {
        if (room != 24) { message = "NOTHING HERE TO TYPE ON!"; return; }
        if (flag[TerminalOn] == 0) { message = "THIS TERMINAL IS NON-ACTIVATED"; return; }
        message = "THE TERMINAL ECHOES :" + nounWord;
        if (obj == Grocer) { message = "CODEWORD ACCEPTED"; flag[CodeAccepted] = 1; }
        if (obj == Number111) message = "TERMINAL ID";
    }

    static void DoPress()
    {
        if (room == 14 && obj == Switch && loc[Train] == 22)
        {
            loc[Train] = 14;
            message = "THE TRAIN CHUGS INTO SIGHT AND STOPS HERE";
            return;
        }
        if (room == 14 && obj == Switch && loc[Train] == 14)
        {
            loc[Train] = 22;
            message = "THE TRAIN CHUGS AWAY AND INTO A TUNNEL";
        }
        if (flag[KeyOnTrain] == 1) loc[Key] = loc[Train];
        if (obj == Button && flag[RemoteAimed] == 1 && loc[Remote] == Carried && room == 18 && flag[CodeAccepted] == 1)
        {
            bonus += 10;
            message = "THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE";
            flag[Won] = 1;
        }
    }

    static void ShowScore()
    {
        int score = bonus;
        for (int i = 1; i <= Items; i++)
            if (loc[i] == Carried) score++;
        Console.WriteLine("YOUR SCORE = " + Num(score));
        Pause();
    }

    static void Pause()
    {
        if (flag[Won] != 0) return;
        Console.WriteLine("PRESS RETURN TO CONTINUE");
        Ask();
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Game` runs the loop, `Parser` turns a line into a `Command`, and `CommandRunner` hands it to `Movement`, `Handling`, `Looking` or `Devices`. `Map` knows the rooms, `World` knows what has changed, and the keyboard hides behind `IPlayerInput`. Two hundred lines of BASIC became twenty-two files. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`.

#### Program.cs

```csharp
// Run it with: dotnet run
new Game(new World(), new Terminal(new ConsoleInput(), Console.Out)).Run();
```

#### Game.cs

```csharp
// The game loop: show the room, listen, act, and count down the time
class Game
{
    readonly World world;
    readonly Terminal terminal;
    readonly Looking looking;
    readonly CommandRunner runner;

    public Game(World world, Terminal terminal)
    {
        this.world = world;
        this.terminal = terminal;

        var devices = new Devices(world, terminal);
        looking = new Looking(world, terminal, devices);
        var handling = new Handling(world, terminal, looking);
        runner = new CommandRunner(new Movement(world), handling, looking, devices);
    }

    public void Run()
    {
        try
        {
            Play();
        }
        catch (EndOfInputException)
        {
            // No more input: stop quietly
        }
    }

    void Play()
    {
        do
        {
            RoomView.Show(world, terminal);
            Command command = Parser.Parse(terminal.Ask());
            if (command.Complaint is not null) world.Message = command.Complaint;
            world.TimeLeft--;
            runner.Run(command);
        } while (!world.Won && world.TimeLeft > 0);

        if (world.TimeLeft < 1) world.Message = "YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED!";
        terminal.WriteLine(world.Message);
        terminal.WriteLine("GAME OVER");
        if (world.TimeLeft > 0) looking.ShowScore();
    }
}
```

#### Terminal.cs

```csharp
// Everything the game says and asks goes through here
class Terminal(IPlayerInput input, TextWriter output)
{
    public void Write(string text) => output.Write(text);

    public void WriteLine(string text = "") => output.WriteLine(text);

    public void Clear() => output.Write("\x1b[2J\x1b[H");

    // The BASIC game only understands capital letters, so we shout the player's words for them
    public string Ask()
    {
        output.Write("> ");
        output.Flush();
        string? line = input.ReadLine();
        if (line is null) throw new EndOfInputException();
        return line.ToUpperInvariant();
    }
}
```

#### IPlayerInput.cs

```csharp
interface IPlayerInput
{
    // Returns null when there is no more input
    string? ReadLine();
}
```

#### ConsoleInput.cs

```csharp
class ConsoleInput : IPlayerInput
{
    public string? ReadLine() => Console.ReadLine();
}
```

#### EndOfInputException.cs

```csharp
// Thrown when the player's input runs out, so the game can stop quietly
class EndOfInputException : Exception
{
}
```

#### Parser.cs

```csharp
// Lines 180-330 of the BASIC program: split the line into two words and look them up
static class Parser
{
    public static Command Parse(string line)
    {
        string verbWord = "", nounWord = "";
        int length = line.Length;
        for (int i = 1; i <= length; i++)
        {
            if (Text.Mid(line, i, 1) == " " && verbWord == "") verbWord = Text.Left(line, i - 1);
            if (Text.Mid(line, i + 1, 1) != " " && verbWord != "")
            {
                nounWord = Text.Right(line, length - i);
                i = length;
            }
        }
        if (nounWord == "") verbWord = line;

        Verb verb = Vocabulary.FindVerb(verbWord);
        Noun noun = Vocabulary.FindNoun(nounWord);

        string? complaint = null;
        if (nounWord != "" && noun == Noun.None) complaint = "THAT IS SILLY";
        if (nounWord == "") complaint = "I NEED TWO WORDS";
        if (verb == Verb.Unknown && noun != Noun.None) complaint = "YOU CAN'T " + line;
        if (verb == Verb.Unknown && noun == Noun.None) complaint = "YOU DO NOT MAKE SENSE";
        if (verb != Verb.Unknown && verb != Verb.Score && noun != Noun.None && noun <= Noun.Train)
            complaint = "YOU DO NOT HAVE " + nounWord;

        return new Command(line, verbWord, nounWord, verb, noun, complaint);
    }
}
```

#### Command.cs

```csharp
// What the player typed, split into two words. Complaint is what the game says if it did not get the command.
record Command(string Line, string VerbWord, string NounWord, Verb Verb, Noun Noun, string? Complaint);
```

#### Vocabulary.cs

```csharp
// The words the game understands
static class Vocabulary
{
    static readonly string[] verbWords =
    {
        "I", "GO", "N", "S", "W", "E", "U", "D", "JUMP", "GET", "TAKE", "PUT", "OPEN",
        "EXAMINE", "READ", "TIE", "CLIMB", "POINT", "EAT", "UNLOCK", "LEAVE", "TYPE", "PRESS", "SCORE",
    };

    static readonly string[] nounWords =
    {
        "KEY", "CASSETTE", "CHEESE", "PAPER", "THREAD", "REMOTE-CONTROL", "BOTTLE", "TRAIN", "CAT",
        "DOOR", "SWITCH", "TUNNEL", "TREE", "HOLE", "MOUSE", "VIDEO", "COMPUTER", "GROCER", "TERMINAL",
        "111", "BUTTON", "MAXIMISER", "TV", "BOX", "NORTH", "SOUTH", "WEST", "EAST", "UP", "DOWN", "STOOL",
    };

    public static Verb FindVerb(string word)
    {
        Verb found = Verb.Unknown;
        for (int i = 0; i < verbWords.Length; i++)
            if (word == verbWords[i]) found = (Verb)(i + 1);
        return found;
    }

    public static Noun FindNoun(string word)
    {
        Noun found = Noun.None;
        for (int i = 0; i < nounWords.Length; i++)
            if (word == nounWords[i]) found = (Noun)(i + 1);
        return found;
    }

    // The noun the player typed in answer to a question, or the old one if the answer is not a noun
    public static Noun FindNoun(string word, Noun fallback)
    {
        Noun found = FindNoun(word);
        return found == Noun.None ? fallback : found;
    }

    public static string NameOf(Noun noun) => nounWords[(int)noun - 1];
}
```

#### Verb.cs

```csharp
// The numbers follow the order of the verbs in the BASIC DATA lines
enum Verb
{
    None, Inventory, Go, North, South, West, East, Up, Down, Jump, Get, Take, Put, Open,
    Examine, Read, Tie, Climb, Point, Eat, Unlock, Leave, Type, Press, Score, Unknown
}
```

#### Noun.cs

```csharp
// The numbers follow the order of the nouns in the BASIC DATA lines.
// Key to Bottle (and the train) are things you can carry, North to Down are directions.
enum Noun
{
    None, Key, Cassette, Cheese, Paper, Thread, Remote, Bottle, Train, Cat, Door, Switch, Tunnel, Tree, Hole,
    Mouse, Video, Computer, Grocer, Terminal, Number111, Button, Maximiser, Tv, Box,
    North, South, West, East, Up, Down, Stool
}
```

#### Direction.cs

```csharp
enum Direction
{
    None, North, South, West, East, Up, Down,
    Nowhere // What GO STOOL asks for: the stool is a noun, but not a direction
}
```

#### Text.cs

```csharp
// BASIC's MID$, LEFT$ and RIGHT$: counting from 1, and forgiving about the length
static class Text
{
    public static string Mid(string s, int start, int length) =>
        start < 1 || start > s.Length ? "" : s.Substring(start - 1, Math.Min(length, s.Length - start + 1));

    public static string Left(string s, int count) =>
        count <= 0 ? "" : s.Substring(0, Math.Min(count, s.Length));

    public static string Right(string s, int count) =>
        count <= 0 ? "" : s.Substring(s.Length - Math.Min(count, s.Length));
}
```

#### Map.cs

```csharp
// Twenty-four rooms in a grid, six to a row. North is one row up (minus 6), east is the next room (plus 1).
static class Map
{
    public const int Start = 11;

    static readonly string[] descriptions =
    {
        "INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE",
        "AT A MOUSEHOLE IN A CORNER OF THE ROOM",
        "ON THE EDGE OF A HIGH TABLE",
        "AT THE BACK OF A HALLWAY",
        "IN A STORAGE ROOM",
        "IN THE KITCHEN",
        "FURTHER DOWN A DARK SMELLY TUNNEL",
        "BY A RAILWAY SIDING",
        "AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE",
        "OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE",
        "IN A YELLOW FRONT ROOM",
        "BY A TV SET AND A RECORDER",
        "AT THE END OF A DARK TUNNEL",
        "BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS",
        "ALONGSIDE THE WINDING TRACK",
        "AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL",
        "BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS",
        "STANDING ON THE MAXIMISER PAD",
        "ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY",
        "ON A SHORT STEP STOOL",
        "ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS",
        "AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES",
        "AT THE BASE OF A SWIVEL CHIAR",
        "STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK",
    };

    // The letters say which ways out each room has
    static readonly string[] exits =
    {
        "SE", "SW", "SE", "SWE", "WE", "SW", "NS", "NS", "NE", "NW", "EW", "NW",
        "NS", "NE", "EW", "W", "S", "S", "NED", "EWUD", "EW", "EW", "NEW", "NW",
    };

    public static string Describe(int room) => descriptions[room - 1];

    public static string ExitsOf(int room) => exits[room - 1];

    // The room you end up in, or 0 if there is no way out in that direction
    public static int Step(int room, Direction direction)
    {
        foreach (char exit in ExitsOf(room))
        {
            if (exit == 'N' && direction == Direction.North) return room - 6;
            if (exit == 'S' && direction == Direction.South) return room + 6;
            if (exit == 'W' && direction == Direction.West) return room - 1;
            if (exit == 'E' && direction == Direction.East) return room + 1;
        }
        return 0;
    }
}
```

#### Item.cs

```csharp
// Something you can find, carry and drop
class Item(string name, int location, bool hidden = false)
{
    public const int Carried = 25;
    public const int Gone = 0;

    public string Name { get; } = name;
    public int Location { get; set; } = location;
    public bool Hidden { get; set; } = hidden;

    public bool IsCarried => Location == Carried;
}
```

#### World.cs

```csharp
// Everything that can change during the game
class World
{
    // Index 0 is "nothing": what the BASIC arrays give you for a word that is not an object
    public Item[] Items { get; } =
    {
        new("", Item.Gone),
        new("KEY", 16),
        new("CASSETTE", 12, hidden: true),
        new("CHEESE", 3),
        new("PAPER", 21, hidden: true),
        new("THREAD", 5),
        new("REMOTE-CONTROL", 17),
        new("BOTTLE", 19),
        new("TRAIN", 14),
    };

    public int Room { get; set; } = Map.Start;
    public int Bonus { get; set; } = 8;
    public int TimeLeft { get; set; } = 100;
    public string Message { get; set; } = "YOU AWAKEN..";

    public bool OnTable { get; set; } = true;
    public bool CatGone { get; set; }
    public bool FlyReleased { get; set; }
    public bool TerminalOn { get; set; }
    public bool KeyOnTrain { get; set; }
    public bool Countdown { get; set; }
    public bool CodeAccepted { get; set; }
    public bool Won { get; set; }

    public Item Key => Items[(int)Noun.Key];
    public Item Cheese => Items[(int)Noun.Cheese];
    public Item Paper => Items[(int)Noun.Paper];
    public Item Thread => Items[(int)Noun.Thread];
    public Item Remote => Items[(int)Noun.Remote];
    public Item Bottle => Items[(int)Noun.Bottle];
    public Item Train => Items[(int)Noun.Train];
    public Item Cassette => Items[(int)Noun.Cassette];

    // The BASIC program reuses the flag that hides an object to also mean something else:
    // a hidden cheese is a fed mouse, a hidden thread is a tied thread and a hidden remote is an aimed remote.
    public bool MouseFed { get => Cheese.Hidden; set => Cheese.Hidden = value; }
    public bool ThreadTied { get => Thread.Hidden; set => Thread.Hidden = value; }
    public bool RemoteAimed { get => Remote.Hidden; set => Remote.Hidden = value; }

    public Item ItemFor(Noun noun) => noun >= Noun.Key && noun <= Noun.Train ? Items[(int)noun] : Items[0];
}
```

#### RoomView.cs

```csharp
// Draws the screen the player sees before each command
static class RoomView
{
    public static void Show(World world, Terminal terminal)
    {
        terminal.Clear();
        terminal.WriteLine("MICRO PUZZLE");
        terminal.WriteLine("============");
        terminal.WriteLine("YOU ARE " + Map.Describe(world.Room));
        if (world.Room == 20 && !world.CatGone) terminal.WriteLine("YOU ARE CONFRONTED BY A LARGE CAT");
        for (int i = 1; i < world.Items.Length; i++)
        {
            Item item = world.Items[i];
            if (item.Location == world.Room && !item.Hidden) terminal.WriteLine("THERE IS A " + item.Name + " HERE.");
        }
        terminal.WriteLine();
        terminal.Write("YOU CAN GO ");
        foreach (char exit in Map.ExitsOf(world.Room)) terminal.Write(exit + ",");
        terminal.WriteLine();
        terminal.WriteLine("------------------");
        terminal.WriteLine(world.Message);
        world.Message = "WHAT?";
        if (world.Countdown) terminal.WriteLine("SELF DESTRUCT COUNTDOWN AT :" + world.TimeLeft.ToString(System.Globalization.CultureInfo.InvariantCulture));
        terminal.WriteLine("WHAT WILL YOU DO NOW");
    }
}
```

#### CommandRunner.cs

```csharp
// Sends each command to the class that knows how to do it
class CommandRunner(Movement movement, Handling handling, Looking looking, Devices devices)
{
    public void Run(Command command)
    {
        switch (command.Verb)
        {
            case Verb.Inventory: looking.Inventory(); break;
            case >= Verb.Go and <= Verb.Down: movement.Walk(command); break;
            case Verb.Jump: movement.Jump(); break;
            case Verb.Get or Verb.Take: handling.Get(command); break;
            case Verb.Put: handling.Put(command); break;
            case Verb.Open: handling.Open(command); break;
            case Verb.Examine: looking.Examine(command); break;
            case Verb.Read: looking.Read(command); break;
            case Verb.Tie: handling.Tie(command); break;
            case Verb.Climb: movement.Climb(command); break;
            case Verb.Point: devices.Point(command); break;
            case Verb.Eat: handling.Eat(command); break;
            case Verb.Unlock: devices.Unlock(command); break;
            case Verb.Leave: handling.Leave(command); break;
            case Verb.Type: devices.Type(command); break;
            case Verb.Press: devices.Press(command); break;
            case Verb.Score: looking.ShowScore(); break;
        }
    }
}
```

#### Movement.cs

```csharp
// Walking, jumping and climbing
class Movement(World world)
{
    public void Walk(Command command)
    {
        Direction direction = Direction.None;
        if (command.Noun == Noun.None) direction = (Direction)((int)command.Verb - 2);
        if (command.Noun >= Noun.North) direction = (Direction)((int)command.Noun - 24);
        Move(direction);
    }

    void Move(Direction direction)
    {
        int room = world.Room;
        // On the shelf and on the stool, up and down mean east and west
        if (room == 19 && direction == Direction.Down) direction = Direction.East;
        if (room == 20 && direction == Direction.Down) direction = Direction.East;
        if (room == 20 && direction == Direction.Up) direction = Direction.West;

        if (!world.CatGone && room == 20 && direction == Direction.East)
        {
            world.Message = "THE CAT WILL NOT LET YOU";
            return;
        }
        if (room == 2 && world.Key.IsCarried && direction == Direction.West)
        {
            world.Message = "YOU CANNOT TAKE THE KEY THROUGH";
            return;
        }
        // Not only one way: the angry mouse stops you from going anywhere
        if (room == 7 && !world.MouseFed)
        {
            world.Message = "AN ANGRY MOUSE BARS YOUR WAY";
            return;
        }

        int next = Map.Step(room, direction);
        if (next != 0) world.Room = next;
        world.Message = next != 0 ? "OK" : "YOU CANNOT GO THAT WAY";
        if (direction == Direction.None) world.Message = "GO WHERE?";
    }

    public void Jump()
    {
        world.Message = "ARE YOU PRACTISING FOR THE OLYMPICS?";
        if (world.OnTable && (world.Room == 9 || world.Room == 3)) world.Message = "IT IS TOO FAR TO JUMP";
    }

    public void Climb(Command command)
    {
        Noun noun = command.Noun;
        if (noun == Noun.Thread && !world.ThreadTied) world.Message = "IT IS NOT TIED TO ANYTHING!";
        if (noun == Noun.Thread && world.Room == 9 && world.ThreadTied)
        {
            world.Room = 8;
            world.OnTable = false;
            world.Message = "OK";
            return;
        }
        if (noun == Noun.Thread && world.Room == 8 && world.ThreadTied)
        {
            world.Room = 9;
            world.OnTable = true;
            world.Message = "OK";
        }
        if (noun == Noun.Tree && world.Room == 9) world.Message = "IT IS TOO SMOOTH TO CLIMB";
        if (noun == Noun.Stool && world.Room == 19) Move(Direction.Down);
        else if (noun == Noun.Stool && world.Room == 20) Move(Direction.Up);
    }
}
```

#### Handling.cs

```csharp
// Picking things up, putting them down and doing things with them
class Handling(World world, Terminal terminal, Looking looking)
{
    public void Get(Command command)
    {
        if (command.Noun == Noun.Train)
        {
            world.Message = command.VerbWord + " THE " + command.NounWord + " EH? VERY FUNNY!";
            return;
        }
        if (command.Noun > Noun.Train)
        {
            world.Message = "I CANNOT GET THE " + command.NounWord;
            return;
        }
        Item item = world.ItemFor(command.Noun);
        if (item.Location != world.Room) world.Message = "IT IS NOT HERE";
        if (item.Hidden) world.Message = "WHAT " + command.NounWord + "?";
        if (item.IsCarried) world.Message = "YOU ALREADY HAVE IT";
        if (command.Noun != Noun.None && item.Location == world.Room && !item.Hidden)
        {
            item.Location = Item.Carried;
            world.Message = "YOU HAVE THE " + command.NounWord;
        }
    }

    public void Put(Command command)
    {
        if (!world.ItemFor(command.Noun).IsCarried) return;
        world.Message = "NOT REALLY!";
        if (command.Noun != Noun.Key) return;

        terminal.WriteLine("PUT KEY WHERE");
        string answer = terminal.Ask();
        Noun target = Vocabulary.FindNoun(answer, command.Noun);
        if (target == Noun.Train || answer == "ON " + Vocabulary.NameOf(Noun.Train))
        {
            world.Message = "WELL DONE!";
            world.KeyOnTrain = true;
            world.Key.Location = world.Room;
        }
    }

    public void Open(Command command)
    {
        // Opening anything while you carry the bottle lets the fly out
        if (!world.FlyReleased && world.Bottle.IsCarried)
        {
            world.FlyReleased = true;
            world.MouseFed = false;
            world.Cheese.Location = Item.Gone;
            world.Message = "A LOUDLY BUZZING FLY FLIES OUT";
        }
        if (world.FlyReleased && world.Bottle.IsCarried && world.Room == 20)
        {
            world.CatGone = true;
            world.Message += " AND THE CAT CHASES AFTER IT!";
        }
        if (world.Room == 21 && command.Noun == Noun.Box)
        {
            world.Paper.Hidden = false;
            world.Message = "DUST SETTLES";
        }
        if (command.Noun == Noun.Video) looking.Examine(command);
    }

    public void Tie(Command command)
    {
        if (command.Noun != Noun.Thread)
        {
            world.Message = "CANNOT TIE " + command.NounWord;
            return;
        }
        if (!world.Thread.IsCarried) return;

        terminal.WriteLine("TIE THE THREAD TO WHAT");
        string answer = terminal.Ask();
        Noun target = Vocabulary.FindNoun(answer, command.Noun);
        world.Message = "CANNOT TIE IT TO " + answer;
        if (target == Noun.Tree && world.Room == 9)
        {
            world.ThreadTied = true;
            world.Thread.Location = Item.Gone;
            world.Message = "IT IS SECURELY TIED.";
        }
    }

    public void Eat(Command command)
    {
        if (command.Noun == Noun.Cheese && world.Cheese.IsCarried)
        {
            world.Cheese.Location = Item.Gone;
            world.Message = "MUNCH CHOMP";
        }
    }

    public void Leave(Command command)
    {
        if (command.Noun == Noun.Cheese && world.Room == 7 && world.Cheese.IsCarried)
        {
            world.MouseFed = true;
            world.Cheese.Location = Item.Gone;
            world.Bonus++;
            world.Message = "THE MOUSE RUNS OFF WITH IT.";
        }
        Item item = world.ItemFor(command.Noun);
        if (item.IsCarried)
        {
            item.Location = world.Room;
            world.Message = "DONE";
        }
    }
}
```

#### Looking.cs

```csharp
// Looking at things, and asking how you are doing
class Looking(World world, Terminal terminal, Devices devices)
{
    public void Examine(Command command)
    {
        Noun noun = command.Noun;
        world.Message = "NOTHING OF INTEREST";
        if (noun == Noun.Video && world.Room == 12)
        {
            world.Cassette.Hidden = false;
            world.Message = "IT IS A MICRO - VCR";
        }
        if (noun == Noun.Box && world.Room == 21) world.Message = "SOMETHING INSIDE";
        if (noun == Noun.Terminal && world.Room == 24) devices.Type(command);
        if (noun == Noun.Tv && world.Room == 12) world.Message = "IT IS JUST A BOX WITH PHOTO STUCK ON";
        if (noun == Noun.Bottle) world.Message = "IT CONTAINS A LARGE FLY";
        if (noun == Noun.Cat && world.Room == 20 && !world.CatGone) world.Message = "IT BITES AND SCRATCHES!";
        if (noun == Noun.Paper) Read(command);
        if (noun == Noun.Key && world.Key.IsCarried) world.Message = "THE NUMBER '111' IS ENGRAVED ON IT";
        if (noun == Noun.Remote && world.Remote.IsCarried) world.Message = "THERE IS A BIG RED BUTTON";
    }

    public void Read(Command command)
    {
        world.Message = "NOTHING OF INTEREST";
        if (command.Noun == Noun.Paper && world.Paper.IsCarried)
            world.Message = "TERMINAL PASSWORD=" + Vocabulary.NameOf(Noun.Grocer);
    }

    public void Inventory()
    {
        terminal.WriteLine("YOU ARE CARRYING:");
        for (int i = 1; i < world.Items.Length; i++)
            if (world.Items[i].IsCarried) terminal.Write(world.Items[i].Name + ",");
        world.Message = "";
        terminal.WriteLine();
        PressReturn();
    }

    public void ShowScore()
    {
        int score = world.Bonus;
        for (int i = 1; i < world.Items.Length; i++)
            if (world.Items[i].IsCarried) score++;
        terminal.WriteLine("YOUR SCORE = " + score.ToString(System.Globalization.CultureInfo.InvariantCulture));
        PressReturn();
    }

    void PressReturn()
    {
        if (world.Won) return;
        terminal.WriteLine("PRESS RETURN TO CONTINUE");
        terminal.Ask();
    }
}
```

#### Devices.cs

```csharp
// The remote control, the terminal and the railway switch
class Devices(World world, Terminal terminal)
{
    public void Point(Command command)
    {
        if (command.Noun != Noun.Remote || !world.Remote.IsCarried) return;

        terminal.WriteLine("POINT IT AT WHAT");
        string answer = terminal.Ask();
        Noun target = Vocabulary.FindNoun(answer, command.Noun);
        if (target == Noun.Maximiser) world.RemoteAimed = true;
        world.Message = "VERY WELL";
    }

    public void Unlock(Command command)
    {
        bool atLock = (command.Noun == Noun.Terminal || command.Noun == Noun.Computer) && world.Room == 24;
        if (atLock && !world.Key.IsCarried)
        {
            world.Message = "*! TAMPER *!";
            world.TimeLeft -= 12;
            world.Countdown = true;
        }
        if (atLock && world.Key.IsCarried)
        {
            world.TerminalOn = true;
            world.Message = "TERMINAL ACTIVE";
        }
    }

    public void Type(Command command)
    {
        if (world.Room != 24)
        {
            world.Message = "NOTHING HERE TO TYPE ON!";
            return;
        }
        if (!world.TerminalOn)
        {
            world.Message = "THIS TERMINAL IS NON-ACTIVATED";
            return;
        }
        world.Message = "THE TERMINAL ECHOES :" + command.NounWord;
        if (command.Noun == Noun.Grocer)
        {
            world.Message = "CODEWORD ACCEPTED";
            world.CodeAccepted = true;
        }
        if (command.Noun == Noun.Number111) world.Message = "TERMINAL ID";
    }

    public void Press(Command command)
    {
        if (world.Room == 14 && command.Noun == Noun.Switch && world.Train.Location == 22)
        {
            world.Train.Location = 14;
            world.Message = "THE TRAIN CHUGS INTO SIGHT AND STOPS HERE";
            return;
        }
        if (world.Room == 14 && command.Noun == Noun.Switch && world.Train.Location == 14)
        {
            world.Train.Location = 22;
            world.Message = "THE TRAIN CHUGS AWAY AND INTO A TUNNEL";
        }
        // Any press takes the key along with the train, even if you are carrying it
        if (world.KeyOnTrain) world.Key.Location = world.Train.Location;
        if (command.Noun == Noun.Button && world.RemoteAimed && world.Remote.IsCarried
            && world.Room == 18 && world.CodeAccepted)
        {
            world.Bonus += 10;
            world.Message = "THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE";
            world.Won = true;
        }
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
# Micro Puzzle: a mini text adventure.
# Lists are 1-based like the BASIC original (index 0 is unused).

# Verbs, in the order of the BASIC DATA lines
INVENTORY, GO, JUMP, GET, TAKE, PUT, OPEN, EXAMINE = 1, 2, 9, 10, 11, 12, 13, 14
READ, TIE, CLIMB, POINT, EAT, UNLOCK, LEAVE, TYPE, PRESS, SCORE, UNKNOWN = range(15, 26)

# Nouns 1-8 are the objects you can carry, the rest are things you can only look at or use
KEY, CASSETTE, CHEESE, PAPER, THREAD, REMOTE, BOTTLE, TRAIN = range(1, 9)
CAT, SWITCH, TREE, VIDEO, COMPUTER, GROCER, TERMINAL = 9, 11, 13, 16, 17, 18, 19
NUMBER_111, BUTTON, MAXIMISER, TV, BOX, STOOL = 20, 21, 22, 23, 24, 31

# Flags (F in the BASIC listing). Flags 1-8 hide the object with the same number.
CASSETTE_HIDDEN, MOUSE_FED, PAPER_HIDDEN, THREAD_TIED, REMOTE_AIMED = 2, 3, 4, 5, 6
CAT_GONE, ON_TABLE, FLY_RELEASED, TERMINAL_ON, MOVED, WON = 9, 10, 11, 12, 13, 14
KEY_ON_TRAIN, COUNTDOWN, CODE_ACCEPTED = 15, 16, 17

ITEMS, CARRIED = 8, 25

ROOMS = [
    "",
    "INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE",
    "AT A MOUSEHOLE IN A CORNER OF THE ROOM",
    "ON THE EDGE OF A HIGH TABLE",
    "AT THE BACK OF A HALLWAY",
    "IN A STORAGE ROOM",
    "IN THE KITCHEN",
    "FURTHER DOWN A DARK SMELLY TUNNEL",
    "BY A RAILWAY SIDING",
    "AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE",
    "OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE",
    "IN A YELLOW FRONT ROOM",
    "BY A TV SET AND A RECORDER",
    "AT THE END OF A DARK TUNNEL",
    "BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS",
    "ALONGSIDE THE WINDING TRACK",
    "AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL",
    "BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS",
    "STANDING ON THE MAXIMISER PAD",
    "ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY",
    "ON A SHORT STEP STOOL",
    "ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS",
    "AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES",
    "AT THE BASE OF A SWIVEL CHIAR",
    "STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK",
]

# The rooms form a grid, six per row. These letters say which ways out each room has.
EXITS = ["", "SE", "SW", "SE", "SWE", "WE", "SW", "NS", "NS", "NE", "NW", "EW", "NW",
         "NS", "NE", "EW", "W", "S", "S", "NED", "EWUD", "EW", "EW", "NEW", "NW"]

VERBS = ["", "I", "GO", "N", "S", "W", "E", "U", "D", "JUMP", "GET", "TAKE", "PUT", "OPEN",
         "EXAMINE", "READ", "TIE", "CLIMB", "POINT", "EAT", "UNLOCK", "LEAVE", "TYPE", "PRESS", "SCORE"]

NOUNS = ["", "KEY", "CASSETTE", "CHEESE", "PAPER", "THREAD", "REMOTE-CONTROL", "BOTTLE", "TRAIN", "CAT",
         "DOOR", "SWITCH", "TUNNEL", "TREE", "HOLE", "MOUSE", "VIDEO", "COMPUTER", "GROCER", "TERMINAL",
         "111", "BUTTON", "MAXIMISER", "TV", "BOX", "NORTH", "SOUTH", "WEST", "EAST", "UP", "DOWN", "STOOL"]

# Where each object starts
START_ROOM = [0, 16, 12, 3, 21, 5, 17, 19, 14]

room, bonus, time_left = 11, 8, 100
message = "YOU AWAKEN.."
loc = START_ROOM[:]                  # L: room of each object, 25 = carried, 0 = gone
flag = [0] * 18                      # F
flag[ON_TABLE] = flag[PAPER_HIDDEN] = flag[CASSETTE_HIDDEN] = 1
verb_word = noun_word = ""
verb = obj = 0


def mid(s, start, length):
    """BASIC MID$ (1-based, forgiving about the length)."""
    return s[start - 1:start - 1 + length] if start >= 1 else ""


def left(s, n):
    return s[:n] if n > 0 else ""


def right(s, n):
    return s[len(s) - n:] if n > 0 else ""


def loc_of(o):
    """Objects outside 1-8 are never carried (the original would stop with a subscript error)."""
    return loc[o] if 0 <= o <= ITEMS else 0


def ask():
    return input("> ").upper()


def play():
    global message, time_left
    while True:
        show_room()
        parse_command(ask())
        time_left -= 1
        if verb > 14:
            run_late_verb()
        else:
            run_early_verb()
        if flag[WON] != 0 or time_left <= 0:
            break

    if time_left < 1:
        message = "YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED!"
    print(message)
    print("GAME OVER")
    if time_left > 0:
        show_score()


def show_room():
    global message
    print("\x1b[2J\x1b[H", end="")
    print("MICRO PUZZLE")
    print("============")
    print("YOU ARE " + ROOMS[room])
    if room == 20 and flag[CAT_GONE] == 0:
        print("YOU ARE CONFRONTED BY A LARGE CAT")
    for i in range(1, ITEMS + 1):
        if loc[i] == room and flag[i] == 0:
            print("THERE IS A " + NOUNS[i] + " HERE.")
    print()
    print("YOU CAN GO ", end="")
    for c in EXITS[room]:
        print(c + ",", end="")
    print()
    print("------------------")
    print(message)
    message = "WHAT?"
    if flag[COUNTDOWN] == 1:
        print("SELF DESTRUCT COUNTDOWN AT :" + str(time_left))
    print("WHAT WILL YOU DO NOW")


def parse_command(q):
    """Lines 180-330: split into two words and look them up."""
    global verb_word, noun_word, verb, obj, message
    verb_word = noun_word = ""
    verb = obj = 0
    li = len(q)
    i = 1
    while i <= li:
        if mid(q, i, 1) == " " and verb_word == "":
            verb_word = left(q, i - 1)
        if mid(q, i + 1, 1) != " " and verb_word != "":
            noun_word = right(q, li - i)
            i = li
        i += 1
    if noun_word == "":
        verb_word = q
    for i in range(1, len(VERBS)):
        if verb_word == VERBS[i]:
            verb = i
    find_noun()
    if verb == 0:
        verb = UNKNOWN
    if noun_word != "" and obj == 0:
        message = "THAT IS SILLY"
    if noun_word == "":
        message = "I NEED TWO WORDS"
    if verb > SCORE and obj > 0:
        message = "YOU CAN'T " + q
    if verb > SCORE and obj == 0:
        message = "YOU DO NOT MAKE SENSE"
    if verb < SCORE and 0 < obj <= ITEMS:
        message = "YOU DO NOT HAVE " + noun_word


def find_noun():
    """Lines 440-470: is the second word a known noun?"""
    global obj
    for i in range(1, len(NOUNS)):
        if noun_word == NOUNS[i]:
            obj = i


def run_early_verb():
    if verb == INVENTORY:
        show_inventory()
    elif GO <= verb <= 8:
        walk()
    elif verb == JUMP:
        do_jump()
    elif verb in (GET, TAKE):
        do_get()
    elif verb == PUT:
        do_put()
    elif verb == OPEN:
        do_open()
    elif verb == EXAMINE:
        do_examine()


def run_late_verb():
    actions = {READ: do_read, TIE: do_tie, CLIMB: do_climb, POINT: do_point, EAT: do_eat,
               UNLOCK: do_unlock, LEAVE: do_leave, TYPE: do_type, PRESS: do_press, SCORE: show_score}
    if verb in actions:
        actions[verb]()


def show_inventory():
    global message
    print("YOU ARE CARRYING:")
    for i in range(1, ITEMS + 1):
        if loc[i] == CARRIED:
            print(NOUNS[i] + ",", end="")
    message = ""
    print()
    pause()


def walk():
    global message, room
    direction = 0
    if obj == 0:
        direction = verb - 2
    if obj > 24:
        direction = obj - 24
    if room == 19 and direction == 6:
        direction = 4
    if room == 20 and direction == 6:
        direction = 4
    if room == 20 and direction == 5:
        direction = 3
    if flag[CAT_GONE] == 0 and room == 20 and direction == 4:
        message = "THE CAT WILL NOT LET YOU"
        return
    if room == 2 and loc[KEY] == CARRIED and direction == 3:
        message = "YOU CANNOT TAKE THE KEY THROUGH"
        return
    if room == 7 and flag[MOUSE_FED] == 0:
        message = "AN ANGRY MOUSE BARS YOUR WAY"
        return
    flag[MOVED] = 0
    for c in EXITS[room]:
        if flag[MOVED] != 0:
            break
        if c == "N" and direction == 1:
            room -= 6
            flag[MOVED] = 1
        elif c == "S" and direction == 2:
            room += 6
            flag[MOVED] = 1
        elif c == "W" and direction == 3:
            room -= 1
            flag[MOVED] = 1
        elif c == "E" and direction == 4:
            room += 1
            flag[MOVED] = 1
    message = "OK"
    if flag[MOVED] == 0:
        message = "YOU CANNOT GO THAT WAY"
    if direction < 1:
        message = "GO WHERE?"


def do_jump():
    global message
    message = "ARE YOU PRACTISING FOR THE OLYMPICS?"
    if flag[ON_TABLE] == 1 and room in (9, 3):
        message = "IT IS TOO FAR TO JUMP"


def do_get():
    global message
    if obj == TRAIN:
        message = verb_word + " THE " + noun_word + " EH? VERY FUNNY!"
        return
    if obj > ITEMS:
        message = "I CANNOT GET THE " + noun_word
        return
    if loc[obj] != room:
        message = "IT IS NOT HERE"
    if flag[obj] != 0:
        message = "WHAT " + noun_word + "?"
    if loc[obj] == CARRIED:
        message = "YOU ALREADY HAVE IT"
    if obj > 0 and loc[obj] == room and flag[obj] == 0:
        loc[obj] = CARRIED
        message = "YOU HAVE THE " + noun_word


def do_put():
    global message, noun_word
    if loc_of(obj) < CARRIED:
        return
    message = "NOT REALLY!"
    if obj != KEY:
        return
    print("PUT KEY WHERE")
    noun_word = ask()
    if noun_word != "":
        find_noun()
    if obj == TRAIN or noun_word == "ON " + NOUNS[TRAIN]:
        message = "WELL DONE!"
        flag[KEY_ON_TRAIN] = 1
        loc[KEY] = room


def do_open():
    global message
    if flag[FLY_RELEASED] == 0 and loc[BOTTLE] == CARRIED:
        flag[FLY_RELEASED] = 1
        flag[MOUSE_FED] = 0
        loc[CHEESE] = 0
        message = "A LOUDLY BUZZING FLY FLIES OUT"
    if flag[FLY_RELEASED] == 1 and loc[BOTTLE] == CARRIED and room == 20:
        flag[CAT_GONE] = 1
        message += " AND THE CAT CHASES AFTER IT!"
    if room == 21 and obj == BOX:
        flag[PAPER_HIDDEN] = 0
        message = "DUST SETTLES"
    if obj == VIDEO:
        do_examine()


def do_examine():
    global message
    message = "NOTHING OF INTEREST"
    if obj == VIDEO and room == 12:
        flag[CASSETTE_HIDDEN] = 0
        message = "IT IS A MICRO - VCR"
    if obj == BOX and room == 21:
        message = "SOMETHING INSIDE"
    if obj == TERMINAL and room == 24:
        do_type()
    if obj == TV and room == 12:
        message = "IT IS JUST A BOX WITH PHOTO STUCK ON"
    if obj == BOTTLE:
        message = "IT CONTAINS A LARGE FLY"
    if obj == CAT and room == 20 and flag[CAT_GONE] == 0:
        message = "IT BITES AND SCRATCHES!"
    if obj == PAPER:
        do_read()
    if obj == KEY and loc[KEY] == CARRIED:
        message = "THE NUMBER '111' IS ENGRAVED ON IT"
    if obj == REMOTE and loc[REMOTE] == CARRIED:
        message = "THERE IS A BIG RED BUTTON"


def do_read():
    global message
    message = "NOTHING OF INTEREST"
    if obj == PAPER and loc[PAPER] == CARRIED:
        message = "TERMINAL PASSWORD=" + NOUNS[GROCER]


def do_tie():
    global message, noun_word
    if obj != THREAD:
        message = "CANNOT TIE " + noun_word
        return
    if loc[THREAD] < CARRIED:
        return
    print("TIE THE THREAD TO WHAT")
    noun_word = ask()
    if noun_word != "":
        find_noun()
    message = "CANNOT TIE IT TO " + noun_word
    if obj == TREE and room == 9:
        flag[THREAD_TIED] = 1
        loc[THREAD] = 0
        message = "IT IS SECURELY TIED."


def do_climb():
    global message, room, obj
    if obj == THREAD and flag[THREAD_TIED] == 0:
        message = "IT IS NOT TIED TO ANYTHING!"
    if obj == THREAD and room == 9 and flag[THREAD_TIED] == 1:
        room = 8
        flag[ON_TABLE] = 0
        message = "OK"
        return
    if obj == THREAD and room == 8 and flag[THREAD_TIED] == 1:
        room = 9
        flag[ON_TABLE] = 1
        message = "OK"
    if obj == TREE and room == 9:
        message = "IT IS TOO SMOOTH TO CLIMB"
    if obj == STOOL and room == 19:    # "down" from the shelf is east, onto the stool
        obj = 30
        walk()
    if obj == STOOL and room == 20:    # "up" from the stool is west, back to the shelf
        obj = 29
        walk()


def do_point():
    global message, noun_word
    if obj != REMOTE or loc[REMOTE] != CARRIED:
        return
    print("POINT IT AT WHAT")
    noun_word = ask()
    if noun_word != "":
        find_noun()
    if obj == MAXIMISER:
        flag[REMOTE_AIMED] = 1
    message = "VERY WELL"


def do_eat():
    global message
    if obj == CHEESE and loc[CHEESE] == CARRIED:
        loc[CHEESE] = 0
        message = "MUNCH CHOMP"


def do_unlock():
    global message, time_left
    at_lock = obj in (TERMINAL, COMPUTER) and room == 24
    if at_lock and loc[KEY] < CARRIED:
        message = "*! TAMPER *!"
        time_left -= 12
        flag[COUNTDOWN] = 1
    if at_lock and loc[KEY] == CARRIED:
        flag[TERMINAL_ON] = 1
        message = "TERMINAL ACTIVE"


def do_leave():
    global bonus, message
    if obj == CHEESE and room == 7 and loc[CHEESE] == CARRIED:
        flag[MOUSE_FED] = 1
        loc[CHEESE] = 0
        bonus += 1
        message = "THE MOUSE RUNS OFF WITH IT."
    if loc_of(obj) == CARRIED:
        loc[obj] = room
        message = "DONE"


def do_type():
    global message
    if room != 24:
        message = "NOTHING HERE TO TYPE ON!"
        return
    if flag[TERMINAL_ON] == 0:
        message = "THIS TERMINAL IS NON-ACTIVATED"
        return
    message = "THE TERMINAL ECHOES :" + noun_word
    if obj == GROCER:
        message = "CODEWORD ACCEPTED"
        flag[CODE_ACCEPTED] = 1
    if obj == NUMBER_111:
        message = "TERMINAL ID"


def do_press():
    global message, bonus
    if room == 14 and obj == SWITCH and loc[TRAIN] == 22:
        loc[TRAIN] = 14
        message = "THE TRAIN CHUGS INTO SIGHT AND STOPS HERE"
        return
    if room == 14 and obj == SWITCH and loc[TRAIN] == 14:
        loc[TRAIN] = 22
        message = "THE TRAIN CHUGS AWAY AND INTO A TUNNEL"
    if flag[KEY_ON_TRAIN] == 1:
        loc[KEY] = loc[TRAIN]
    if (obj == BUTTON and flag[REMOTE_AIMED] == 1 and loc[REMOTE] == CARRIED
            and room == 18 and flag[CODE_ACCEPTED] == 1):
        bonus += 10
        message = "THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE"
        flag[WON] = 1


def show_score():
    score = bonus + sum(1 for i in range(1, ITEMS + 1) if loc[i] == CARRIED)
    print("YOUR SCORE = " + str(score))
    pause()


def pause():
    if flag[WON] != 0:
        return
    print("PRESS RETURN TO CONTINUE")
    ask()


try:
    play()
except EOFError:
    pass
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

// Micro Puzzle: a mini text adventure.
// Arrays are 1-based like the BASIC original (index 0 is unused).
public class Micropuzzle {
    // Verbs, in the order of the BASIC DATA lines
    static final int INVENTORY = 1, GO = 2, JUMP = 9, GET = 10, TAKE = 11, PUT = 12, OPEN = 13, EXAMINE = 14,
            READ = 15, TIE = 16, CLIMB = 17, POINT = 18, EAT = 19, UNLOCK = 20, LEAVE = 21,
            TYPE = 22, PRESS = 23, SCORE = 24, UNKNOWN = 25;

    // Nouns 1-8 are the objects you can carry, the rest are things you can only look at or use
    static final int KEY = 1, CASSETTE = 2, CHEESE = 3, PAPER = 4, THREAD = 5, REMOTE = 6, BOTTLE = 7, TRAIN = 8,
            CAT = 9, SWITCH = 11, TREE = 13, VIDEO = 16, COMPUTER = 17, GROCER = 18, TERMINAL = 19,
            NUMBER_111 = 20, BUTTON = 21, MAXIMISER = 22, TV = 23, BOX = 24, STOOL = 31;

    // Flags (F in the BASIC listing). Flags 1-8 hide the object with the same number.
    static final int CASSETTE_HIDDEN = 2, MOUSE_FED = 3, PAPER_HIDDEN = 4, THREAD_TIED = 5, REMOTE_AIMED = 6,
            CAT_GONE = 9, ON_TABLE = 10, FLY_RELEASED = 11, TERMINAL_ON = 12, MOVED = 13, WON = 14,
            KEY_ON_TRAIN = 15, COUNTDOWN = 16, CODE_ACCEPTED = 17;

    static final int ITEMS = 8, CARRIED = 25;

    static final String[] ROOMS = {
        "",
        "INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE",
        "AT A MOUSEHOLE IN A CORNER OF THE ROOM",
        "ON THE EDGE OF A HIGH TABLE",
        "AT THE BACK OF A HALLWAY",
        "IN A STORAGE ROOM",
        "IN THE KITCHEN",
        "FURTHER DOWN A DARK SMELLY TUNNEL",
        "BY A RAILWAY SIDING",
        "AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE",
        "OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE",
        "IN A YELLOW FRONT ROOM",
        "BY A TV SET AND A RECORDER",
        "AT THE END OF A DARK TUNNEL",
        "BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS",
        "ALONGSIDE THE WINDING TRACK",
        "AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL",
        "BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS",
        "STANDING ON THE MAXIMISER PAD",
        "ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY",
        "ON A SHORT STEP STOOL",
        "ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS",
        "AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES",
        "AT THE BASE OF A SWIVEL CHIAR",
        "STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK",
    };

    // The rooms form a grid, six per row. These letters say which ways out each room has.
    static final String[] EXITS = {
        "", "SE", "SW", "SE", "SWE", "WE", "SW", "NS", "NS", "NE", "NW", "EW", "NW",
        "NS", "NE", "EW", "W", "S", "S", "NED", "EWUD", "EW", "EW", "NEW", "NW",
    };

    static final String[] VERBS = {
        "", "I", "GO", "N", "S", "W", "E", "U", "D", "JUMP", "GET", "TAKE", "PUT", "OPEN",
        "EXAMINE", "READ", "TIE", "CLIMB", "POINT", "EAT", "UNLOCK", "LEAVE", "TYPE", "PRESS", "SCORE",
    };

    static final String[] NOUNS = {
        "", "KEY", "CASSETTE", "CHEESE", "PAPER", "THREAD", "REMOTE-CONTROL", "BOTTLE", "TRAIN", "CAT",
        "DOOR", "SWITCH", "TUNNEL", "TREE", "HOLE", "MOUSE", "VIDEO", "COMPUTER", "GROCER", "TERMINAL",
        "111", "BUTTON", "MAXIMISER", "TV", "BOX", "NORTH", "SOUTH", "WEST", "EAST", "UP", "DOWN", "STOOL",
    };

    // L: room of each object, 25 = carried, 0 = gone. Each object starts in its own room.
    static final int[] loc = {0, 16, 12, 3, 21, 5, 17, 19, 14};
    static final int[] flag = new int[18];          // F

    static int room = 11, bonus = 8, timeLeft = 100;
    static String message = "YOU AWAKEN..";
    static String verbWord = "", nounWord = "";
    static int verb, obj;
    static BufferedReader in;

    static class EndOfInput extends RuntimeException {
        private static final long serialVersionUID = 1L;
    }

    // BASIC string functions (1-based, forgiving about the length)
    static String mid(String s, int start, int len) {
        if (start < 1 || start > s.length()) return "";
        return s.substring(start - 1, Math.min(s.length(), start - 1 + len));
    }

    static String left(String s, int n) {
        return n <= 0 ? "" : s.substring(0, Math.min(n, s.length()));
    }

    static String right(String s, int n) {
        return n <= 0 ? "" : s.substring(s.length() - Math.min(n, s.length()));
    }

    // Objects outside 1-8 are never carried (the original would stop with a subscript error)
    static int locOf(int o) {
        return o >= 0 && o <= ITEMS ? loc[o] : 0;
    }

    static String ask() {
        System.out.print("> ");
        System.out.flush();
        try {
            String line = in.readLine();
            if (line == null) throw new EndOfInput();
            return line.toUpperCase();
        } catch (IOException e) {
            throw new EndOfInput();
        }
    }

    public static void main(String[] args) {
        in = new BufferedReader(new InputStreamReader(System.in));
        flag[ON_TABLE] = 1;
        flag[PAPER_HIDDEN] = 1;
        flag[CASSETTE_HIDDEN] = 1;
        try {
            play();
        } catch (EndOfInput e) {
            // No more input: stop quietly
        }
        System.out.flush();
    }

    static void play() {
        do {
            showRoom();
            parseCommand(ask());
            timeLeft--;
            if (verb > 14) runLateVerb(); else runEarlyVerb();
        } while (flag[WON] == 0 && timeLeft > 0);

        if (timeLeft < 1) message = "YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED!";
        System.out.println(message);
        System.out.println("GAME OVER");
        if (timeLeft > 0) showScore();
    }

    static void showRoom() {
        System.out.print("\033[2J\033[H");
        System.out.println("MICRO PUZZLE");
        System.out.println("============");
        System.out.println("YOU ARE " + ROOMS[room]);
        if (room == 20 && flag[CAT_GONE] == 0) System.out.println("YOU ARE CONFRONTED BY A LARGE CAT");
        for (int i = 1; i <= ITEMS; i++)
            if (loc[i] == room && flag[i] == 0) System.out.println("THERE IS A " + NOUNS[i] + " HERE.");
        System.out.println();
        System.out.print("YOU CAN GO ");
        for (char c : EXITS[room].toCharArray()) System.out.print(c + ",");
        System.out.println();
        System.out.println("------------------");
        System.out.println(message);
        message = "WHAT?";
        if (flag[COUNTDOWN] == 1) System.out.println("SELF DESTRUCT COUNTDOWN AT :" + timeLeft);
        System.out.println("WHAT WILL YOU DO NOW");
    }

    // Lines 180-330: split into two words and look them up
    static void parseCommand(String q) {
        verbWord = "";
        nounWord = "";
        verb = 0;
        obj = 0;
        int li = q.length();
        for (int i = 1; i <= li; i++) {
            if (mid(q, i, 1).equals(" ") && verbWord.isEmpty()) verbWord = left(q, i - 1);
            if (!mid(q, i + 1, 1).equals(" ") && !verbWord.isEmpty()) {
                nounWord = right(q, li - i);
                i = li;
            }
        }
        if (nounWord.isEmpty()) verbWord = q;
        for (int i = 1; i < VERBS.length; i++)
            if (verbWord.equals(VERBS[i])) verb = i;
        findNoun();
        if (verb == 0) verb = UNKNOWN;
        if (!nounWord.isEmpty() && obj == 0) message = "THAT IS SILLY";
        if (nounWord.isEmpty()) message = "I NEED TWO WORDS";
        if (verb > SCORE && obj > 0) message = "YOU CAN'T " + q;
        if (verb > SCORE && obj == 0) message = "YOU DO NOT MAKE SENSE";
        if (verb < SCORE && obj > 0 && obj <= ITEMS) message = "YOU DO NOT HAVE " + nounWord;
    }

    // Lines 440-470: is the second word a known noun?
    static void findNoun() {
        for (int i = 1; i < NOUNS.length; i++)
            if (nounWord.equals(NOUNS[i])) obj = i;
    }

    static void runEarlyVerb() {
        if (verb == INVENTORY) showInventory();
        else if (verb >= GO && verb <= 8) walk();
        else if (verb == JUMP) doJump();
        else if (verb == GET || verb == TAKE) doGet();
        else if (verb == PUT) doPut();
        else if (verb == OPEN) doOpen();
        else if (verb == EXAMINE) doExamine();
    }

    static void runLateVerb() {
        switch (verb) {
            case READ -> doRead();
            case TIE -> doTie();
            case CLIMB -> doClimb();
            case POINT -> doPoint();
            case EAT -> doEat();
            case UNLOCK -> doUnlock();
            case LEAVE -> doLeave();
            case TYPE -> doType();
            case PRESS -> doPress();
            case SCORE -> showScore();
            default -> { }
        }
    }

    static void showInventory() {
        System.out.println("YOU ARE CARRYING:");
        for (int i = 1; i <= ITEMS; i++)
            if (loc[i] == CARRIED) System.out.print(NOUNS[i] + ",");
        message = "";
        System.out.println();
        pause();
    }

    static void walk() {
        int dir = 0;
        if (obj == 0) dir = verb - 2;
        if (obj > 24) dir = obj - 24;
        if (room == 19 && dir == 6) dir = 4;
        if (room == 20 && dir == 6) dir = 4;
        if (room == 20 && dir == 5) dir = 3;
        if (flag[CAT_GONE] == 0 && room == 20 && dir == 4) { message = "THE CAT WILL NOT LET YOU"; return; }
        if (room == 2 && loc[KEY] == CARRIED && dir == 3) { message = "YOU CANNOT TAKE THE KEY THROUGH"; return; }
        if (room == 7 && flag[MOUSE_FED] == 0) { message = "AN ANGRY MOUSE BARS YOUR WAY"; return; }
        flag[MOVED] = 0;
        for (char c : EXITS[room].toCharArray()) {
            if (flag[MOVED] != 0) break;
            if (c == 'N' && dir == 1) { room -= 6; flag[MOVED] = 1; }
            else if (c == 'S' && dir == 2) { room += 6; flag[MOVED] = 1; }
            else if (c == 'W' && dir == 3) { room -= 1; flag[MOVED] = 1; }
            else if (c == 'E' && dir == 4) { room += 1; flag[MOVED] = 1; }
        }
        message = "OK";
        if (flag[MOVED] == 0) message = "YOU CANNOT GO THAT WAY";
        if (dir < 1) message = "GO WHERE?";
    }

    static void doJump() {
        message = "ARE YOU PRACTISING FOR THE OLYMPICS?";
        if (flag[ON_TABLE] == 1 && (room == 9 || room == 3)) message = "IT IS TOO FAR TO JUMP";
    }

    static void doGet() {
        if (obj == TRAIN) { message = verbWord + " THE " + nounWord + " EH? VERY FUNNY!"; return; }
        if (obj > ITEMS) { message = "I CANNOT GET THE " + nounWord; return; }
        if (loc[obj] != room) message = "IT IS NOT HERE";
        if (flag[obj] != 0) message = "WHAT " + nounWord + "?";
        if (loc[obj] == CARRIED) message = "YOU ALREADY HAVE IT";
        if (obj > 0 && loc[obj] == room && flag[obj] == 0) { loc[obj] = CARRIED; message = "YOU HAVE THE " + nounWord; }
    }

    static void doPut() {
        if (locOf(obj) < CARRIED) return;
        message = "NOT REALLY!";
        if (obj != KEY) return;
        System.out.println("PUT KEY WHERE");
        nounWord = ask();
        if (!nounWord.isEmpty()) findNoun();
        if (obj == TRAIN || nounWord.equals("ON " + NOUNS[TRAIN])) {
            message = "WELL DONE!";
            flag[KEY_ON_TRAIN] = 1;
            loc[KEY] = room;
        }
    }

    static void doOpen() {
        if (flag[FLY_RELEASED] == 0 && loc[BOTTLE] == CARRIED) {
            flag[FLY_RELEASED] = 1;
            flag[MOUSE_FED] = 0;
            loc[CHEESE] = 0;
            message = "A LOUDLY BUZZING FLY FLIES OUT";
        }
        if (flag[FLY_RELEASED] == 1 && loc[BOTTLE] == CARRIED && room == 20) {
            flag[CAT_GONE] = 1;
            message += " AND THE CAT CHASES AFTER IT!";
        }
        if (room == 21 && obj == BOX) { flag[PAPER_HIDDEN] = 0; message = "DUST SETTLES"; }
        if (obj == VIDEO) doExamine();
    }

    static void doExamine() {
        message = "NOTHING OF INTEREST";
        if (obj == VIDEO && room == 12) { flag[CASSETTE_HIDDEN] = 0; message = "IT IS A MICRO - VCR"; }
        if (obj == BOX && room == 21) message = "SOMETHING INSIDE";
        if (obj == TERMINAL && room == 24) doType();
        if (obj == TV && room == 12) message = "IT IS JUST A BOX WITH PHOTO STUCK ON";
        if (obj == BOTTLE) message = "IT CONTAINS A LARGE FLY";
        if (obj == CAT && room == 20 && flag[CAT_GONE] == 0) message = "IT BITES AND SCRATCHES!";
        if (obj == PAPER) doRead();
        if (obj == KEY && loc[KEY] == CARRIED) message = "THE NUMBER '111' IS ENGRAVED ON IT";
        if (obj == REMOTE && loc[REMOTE] == CARRIED) message = "THERE IS A BIG RED BUTTON";
    }

    static void doRead() {
        message = "NOTHING OF INTEREST";
        if (obj == PAPER && loc[PAPER] == CARRIED) message = "TERMINAL PASSWORD=" + NOUNS[GROCER];
    }

    static void doTie() {
        if (obj != THREAD) { message = "CANNOT TIE " + nounWord; return; }
        if (loc[THREAD] < CARRIED) return;
        System.out.println("TIE THE THREAD TO WHAT");
        nounWord = ask();
        if (!nounWord.isEmpty()) findNoun();
        message = "CANNOT TIE IT TO " + nounWord;
        if (obj == TREE && room == 9) {
            flag[THREAD_TIED] = 1;
            loc[THREAD] = 0;
            message = "IT IS SECURELY TIED.";
        }
    }

    static void doClimb() {
        if (obj == THREAD && flag[THREAD_TIED] == 0) message = "IT IS NOT TIED TO ANYTHING!";
        if (obj == THREAD && room == 9 && flag[THREAD_TIED] == 1) { room = 8; flag[ON_TABLE] = 0; message = "OK"; return; }
        if (obj == THREAD && room == 8 && flag[THREAD_TIED] == 1) { room = 9; flag[ON_TABLE] = 1; message = "OK"; }
        if (obj == TREE && room == 9) message = "IT IS TOO SMOOTH TO CLIMB";
        if (obj == STOOL && room == 19) { obj = 30; walk(); }   // "down" from the shelf is east, onto the stool
        if (obj == STOOL && room == 20) { obj = 29; walk(); }   // "up" from the stool is west, back to the shelf
    }

    static void doPoint() {
        if (obj != REMOTE || loc[REMOTE] != CARRIED) return;
        System.out.println("POINT IT AT WHAT");
        nounWord = ask();
        if (!nounWord.isEmpty()) findNoun();
        if (obj == MAXIMISER) flag[REMOTE_AIMED] = 1;
        message = "VERY WELL";
    }

    static void doEat() {
        if (obj == CHEESE && loc[CHEESE] == CARRIED) { loc[CHEESE] = 0; message = "MUNCH CHOMP"; }
    }

    static void doUnlock() {
        boolean atLock = (obj == TERMINAL || obj == COMPUTER) && room == 24;
        if (atLock && loc[KEY] < CARRIED) {
            message = "*! TAMPER *!";
            timeLeft -= 12;
            flag[COUNTDOWN] = 1;
        }
        if (atLock && loc[KEY] == CARRIED) { flag[TERMINAL_ON] = 1; message = "TERMINAL ACTIVE"; }
    }

    static void doLeave() {
        if (obj == CHEESE && room == 7 && loc[CHEESE] == CARRIED) {
            flag[MOUSE_FED] = 1;
            loc[CHEESE] = 0;
            bonus++;
            message = "THE MOUSE RUNS OFF WITH IT.";
        }
        if (locOf(obj) == CARRIED) { loc[obj] = room; message = "DONE"; }
    }

    static void doType() {
        if (room != 24) { message = "NOTHING HERE TO TYPE ON!"; return; }
        if (flag[TERMINAL_ON] == 0) { message = "THIS TERMINAL IS NON-ACTIVATED"; return; }
        message = "THE TERMINAL ECHOES :" + nounWord;
        if (obj == GROCER) { message = "CODEWORD ACCEPTED"; flag[CODE_ACCEPTED] = 1; }
        if (obj == NUMBER_111) message = "TERMINAL ID";
    }

    static void doPress() {
        if (room == 14 && obj == SWITCH && loc[TRAIN] == 22) {
            loc[TRAIN] = 14;
            message = "THE TRAIN CHUGS INTO SIGHT AND STOPS HERE";
            return;
        }
        if (room == 14 && obj == SWITCH && loc[TRAIN] == 14) {
            loc[TRAIN] = 22;
            message = "THE TRAIN CHUGS AWAY AND INTO A TUNNEL";
        }
        if (flag[KEY_ON_TRAIN] == 1) loc[KEY] = loc[TRAIN];
        if (obj == BUTTON && flag[REMOTE_AIMED] == 1 && loc[REMOTE] == CARRIED && room == 18 && flag[CODE_ACCEPTED] == 1) {
            bonus += 10;
            message = "THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE";
            flag[WON] = 1;
        }
    }

    static void showScore() {
        int score = bonus;
        for (int i = 1; i <= ITEMS; i++)
            if (loc[i] == CARRIED) score++;
        System.out.println("YOUR SCORE = " + score);
        pause();
    }

    static void pause() {
        if (flag[WON] != 0) return;
        System.out.println("PRESS RETURN TO CONTINUE");
        ask();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`.

#### Main.java

```java
public class Main {
    // Run it with: javac *.java && java Main
    public static void main(String[] args) {
        new Game(new World(), new Terminal(new ConsoleInput(), System.out)).run();
    }
}
```

#### Game.java

```java
// The game loop: show the room, listen, act, and count down the time
class Game {
    private final World world;
    private final Terminal terminal;
    private final Looking looking;
    private final CommandRunner runner;

    Game(World world, Terminal terminal) {
        this.world = world;
        this.terminal = terminal;

        Devices devices = new Devices(world, terminal);
        this.looking = new Looking(world, terminal, devices);
        Handling handling = new Handling(world, terminal, looking);
        this.runner = new CommandRunner(new Movement(world), handling, looking, devices);
    }

    void run() {
        try {
            play();
        } catch (EndOfInputException e) {
            // No more input: stop quietly
        }
    }

    private void play() {
        do {
            RoomView.show(world, terminal);
            Command command = Parser.parse(terminal.ask());
            if (command.complaint() != null) world.message = command.complaint();
            world.timeLeft--;
            runner.run(command);
        } while (!world.won && world.timeLeft > 0);

        if (world.timeLeft < 1) world.message = "YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED!";
        terminal.writeLine(world.message);
        terminal.writeLine("GAME OVER");
        if (world.timeLeft > 0) looking.showScore();
    }
}
```

#### Terminal.java

```java
import java.io.PrintStream;

// Everything the game says and asks goes through here
class Terminal {
    private final PlayerInput input;
    private final PrintStream output;

    Terminal(PlayerInput input, PrintStream output) {
        this.input = input;
        this.output = output;
    }

    void write(String text) {
        output.print(text);
    }

    void writeLine(String text) {
        output.println(text);
    }

    void writeLine() {
        output.println();
    }

    void clear() {
        output.print("\033[2J\033[H");
    }

    // The BASIC game only understands capital letters, so we shout the player's words for them
    String ask() {
        output.print("> ");
        output.flush();
        return input.readLine().orElseThrow(EndOfInputException::new).toUpperCase();
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;

interface PlayerInput {
    // Empty when there is no more input
    Optional<String> readLine();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Optional;

class ConsoleInput implements PlayerInput {
    private final BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));

    @Override
    public Optional<String> readLine() {
        try {
            return Optional.ofNullable(reader.readLine());
        } catch (IOException e) {
            return Optional.empty();
        }
    }
}
```

#### EndOfInputException.java

```java
// Thrown when the player's input runs out, so the game can stop quietly
class EndOfInputException extends RuntimeException {
    private static final long serialVersionUID = 1L;
}
```

#### Parser.java

```java
// Lines 180-330 of the BASIC program: split the line into two words and look them up
final class Parser {
    private Parser() {
    }

    static Command parse(String line) {
        String verbWord = "";
        String nounWord = "";
        int length = line.length();
        for (int i = 1; i <= length; i++) {
            if (Text.mid(line, i, 1).equals(" ") && verbWord.isEmpty()) verbWord = Text.left(line, i - 1);
            if (!Text.mid(line, i + 1, 1).equals(" ") && !verbWord.isEmpty()) {
                nounWord = Text.right(line, length - i);
                i = length;
            }
        }
        if (nounWord.isEmpty()) verbWord = line;

        Verb verb = Vocabulary.findVerb(verbWord);
        Noun noun = Vocabulary.findNoun(nounWord);

        String complaint = null;
        if (!nounWord.isEmpty() && noun == Noun.NONE) complaint = "THAT IS SILLY";
        if (nounWord.isEmpty()) complaint = "I NEED TWO WORDS";
        if (verb == Verb.UNKNOWN && noun != Noun.NONE) complaint = "YOU CAN'T " + line;
        if (verb == Verb.UNKNOWN && noun == Noun.NONE) complaint = "YOU DO NOT MAKE SENSE";
        if (verb != Verb.UNKNOWN && verb != Verb.SCORE && noun != Noun.NONE && noun.compareTo(Noun.TRAIN) <= 0)
            complaint = "YOU DO NOT HAVE " + nounWord;

        return new Command(line, verbWord, nounWord, verb, noun, complaint);
    }
}
```

#### Command.java

```java
// What the player typed, split into two words.
// The complaint is what the game says if it did not get the command, or null.
record Command(String line, String verbWord, String nounWord, Verb verb, Noun noun, String complaint) {
}
```

#### Vocabulary.java

```java
// The words the game understands
final class Vocabulary {
    private static final String[] VERB_WORDS = {
        "I", "GO", "N", "S", "W", "E", "U", "D", "JUMP", "GET", "TAKE", "PUT", "OPEN",
        "EXAMINE", "READ", "TIE", "CLIMB", "POINT", "EAT", "UNLOCK", "LEAVE", "TYPE", "PRESS", "SCORE",
    };

    private static final String[] NOUN_WORDS = {
        "KEY", "CASSETTE", "CHEESE", "PAPER", "THREAD", "REMOTE-CONTROL", "BOTTLE", "TRAIN", "CAT",
        "DOOR", "SWITCH", "TUNNEL", "TREE", "HOLE", "MOUSE", "VIDEO", "COMPUTER", "GROCER", "TERMINAL",
        "111", "BUTTON", "MAXIMISER", "TV", "BOX", "NORTH", "SOUTH", "WEST", "EAST", "UP", "DOWN", "STOOL",
    };

    private Vocabulary() {
    }

    static Verb findVerb(String word) {
        Verb found = Verb.UNKNOWN;
        for (int i = 0; i < VERB_WORDS.length; i++)
            if (word.equals(VERB_WORDS[i])) found = Verb.values()[i + 1];
        return found;
    }

    static Noun findNoun(String word) {
        Noun found = Noun.NONE;
        for (int i = 0; i < NOUN_WORDS.length; i++)
            if (word.equals(NOUN_WORDS[i])) found = Noun.values()[i + 1];
        return found;
    }

    // The noun the player typed in answer to a question, or the old one if the answer is not a noun
    static Noun findNoun(String word, Noun fallback) {
        Noun found = findNoun(word);
        return found == Noun.NONE ? fallback : found;
    }

    static String nameOf(Noun noun) {
        return NOUN_WORDS[noun.ordinal() - 1];
    }
}
```

#### Verb.java

```java
// The order follows the verbs in the BASIC DATA lines
enum Verb {
    NONE, INVENTORY, GO, NORTH, SOUTH, WEST, EAST, UP, DOWN, JUMP, GET, TAKE, PUT, OPEN,
    EXAMINE, READ, TIE, CLIMB, POINT, EAT, UNLOCK, LEAVE, TYPE, PRESS, SCORE, UNKNOWN
}
```

#### Noun.java

```java
// The order follows the nouns in the BASIC DATA lines.
// KEY to BOTTLE (and the train) are things you can carry, NORTH to DOWN are directions.
enum Noun {
    NONE, KEY, CASSETTE, CHEESE, PAPER, THREAD, REMOTE, BOTTLE, TRAIN, CAT, DOOR, SWITCH, TUNNEL, TREE, HOLE,
    MOUSE, VIDEO, COMPUTER, GROCER, TERMINAL, NUMBER_111, BUTTON, MAXIMISER, TV, BOX,
    NORTH, SOUTH, WEST, EAST, UP, DOWN, STOOL
}
```

#### Direction.java

```java
enum Direction {
    NONE, NORTH, SOUTH, WEST, EAST, UP, DOWN,
    NOWHERE // What GO STOOL asks for: the stool is a noun, but not a direction
}
```

#### Text.java

```java
// BASIC's MID$, LEFT$ and RIGHT$: counting from 1, and forgiving about the length
final class Text {
    private Text() {
    }

    static String mid(String s, int start, int length) {
        if (start < 1 || start > s.length()) return "";
        return s.substring(start - 1, Math.min(s.length(), start - 1 + length));
    }

    static String left(String s, int count) {
        return count <= 0 ? "" : s.substring(0, Math.min(count, s.length()));
    }

    static String right(String s, int count) {
        return count <= 0 ? "" : s.substring(s.length() - Math.min(count, s.length()));
    }
}
```

#### Map.java

```java
// Twenty-four rooms in a grid, six to a row. North is one row up (minus 6), east is the next room (plus 1).
final class Map {
    static final int START = 11;

    private static final String[] DESCRIPTIONS = {
        "INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE",
        "AT A MOUSEHOLE IN A CORNER OF THE ROOM",
        "ON THE EDGE OF A HIGH TABLE",
        "AT THE BACK OF A HALLWAY",
        "IN A STORAGE ROOM",
        "IN THE KITCHEN",
        "FURTHER DOWN A DARK SMELLY TUNNEL",
        "BY A RAILWAY SIDING",
        "AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE",
        "OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE",
        "IN A YELLOW FRONT ROOM",
        "BY A TV SET AND A RECORDER",
        "AT THE END OF A DARK TUNNEL",
        "BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS",
        "ALONGSIDE THE WINDING TRACK",
        "AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL",
        "BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS",
        "STANDING ON THE MAXIMISER PAD",
        "ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY",
        "ON A SHORT STEP STOOL",
        "ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS",
        "AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES",
        "AT THE BASE OF A SWIVEL CHIAR",
        "STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK",
    };

    // The letters say which ways out each room has
    private static final String[] EXITS = {
        "SE", "SW", "SE", "SWE", "WE", "SW", "NS", "NS", "NE", "NW", "EW", "NW",
        "NS", "NE", "EW", "W", "S", "S", "NED", "EWUD", "EW", "EW", "NEW", "NW",
    };

    private Map() {
    }

    static String describe(int room) {
        return DESCRIPTIONS[room - 1];
    }

    static String exitsOf(int room) {
        return EXITS[room - 1];
    }

    // The room you end up in, or 0 if there is no way out in that direction
    static int step(int room, Direction direction) {
        for (char exit : exitsOf(room).toCharArray()) {
            if (exit == 'N' && direction == Direction.NORTH) return room - 6;
            if (exit == 'S' && direction == Direction.SOUTH) return room + 6;
            if (exit == 'W' && direction == Direction.WEST) return room - 1;
            if (exit == 'E' && direction == Direction.EAST) return room + 1;
        }
        return 0;
    }
}
```

#### Item.java

```java
// Something you can find, carry and drop
class Item {
    static final int CARRIED = 25;
    static final int GONE = 0;

    final String name;
    int location;
    boolean hidden;

    Item(String name, int location, boolean hidden) {
        this.name = name;
        this.location = location;
        this.hidden = hidden;
    }

    Item(String name, int location) {
        this(name, location, false);
    }

    boolean isCarried() {
        return location == CARRIED;
    }
}
```

#### World.java

```java
// Everything that can change during the game
class World {
    // Index 0 is "nothing": what the BASIC arrays give you for a word that is not an object
    final Item[] items = {
        new Item("", Item.GONE),
        new Item("KEY", 16),
        new Item("CASSETTE", 12, true),
        new Item("CHEESE", 3),
        new Item("PAPER", 21, true),
        new Item("THREAD", 5),
        new Item("REMOTE-CONTROL", 17),
        new Item("BOTTLE", 19),
        new Item("TRAIN", 14),
    };

    int room = Map.START;
    int bonus = 8;
    int timeLeft = 100;
    String message = "YOU AWAKEN..";

    boolean onTable = true;
    boolean catGone;
    boolean flyReleased;
    boolean terminalOn;
    boolean keyOnTrain;
    boolean countdown;
    boolean codeAccepted;
    boolean won;

    Item key() { return items[Noun.KEY.ordinal()]; }
    Item cassette() { return items[Noun.CASSETTE.ordinal()]; }
    Item cheese() { return items[Noun.CHEESE.ordinal()]; }
    Item paper() { return items[Noun.PAPER.ordinal()]; }
    Item thread() { return items[Noun.THREAD.ordinal()]; }
    Item remote() { return items[Noun.REMOTE.ordinal()]; }
    Item bottle() { return items[Noun.BOTTLE.ordinal()]; }
    Item train() { return items[Noun.TRAIN.ordinal()]; }

    // The BASIC program reuses the flag that hides an object to also mean something else:
    // a hidden cheese is a fed mouse, a hidden thread is a tied thread and a hidden remote is an aimed remote.
    boolean mouseFed() { return cheese().hidden; }
    void setMouseFed(boolean fed) { cheese().hidden = fed; }
    boolean threadTied() { return thread().hidden; }
    void setThreadTied(boolean tied) { thread().hidden = tied; }
    boolean remoteAimed() { return remote().hidden; }
    void setRemoteAimed(boolean aimed) { remote().hidden = aimed; }

    Item itemFor(Noun noun) {
        boolean carryable = noun.compareTo(Noun.KEY) >= 0 && noun.compareTo(Noun.TRAIN) <= 0;
        return carryable ? items[noun.ordinal()] : items[0];
    }
}
```

#### RoomView.java

```java
// Draws the screen the player sees before each command
final class RoomView {
    private RoomView() {
    }

    static void show(World world, Terminal terminal) {
        terminal.clear();
        terminal.writeLine("MICRO PUZZLE");
        terminal.writeLine("============");
        terminal.writeLine("YOU ARE " + Map.describe(world.room));
        if (world.room == 20 && !world.catGone) terminal.writeLine("YOU ARE CONFRONTED BY A LARGE CAT");
        for (int i = 1; i < world.items.length; i++) {
            Item item = world.items[i];
            if (item.location == world.room && !item.hidden) terminal.writeLine("THERE IS A " + item.name + " HERE.");
        }
        terminal.writeLine();
        terminal.write("YOU CAN GO ");
        for (char exit : Map.exitsOf(world.room).toCharArray()) terminal.write(exit + ",");
        terminal.writeLine();
        terminal.writeLine("------------------");
        terminal.writeLine(world.message);
        world.message = "WHAT?";
        if (world.countdown) terminal.writeLine("SELF DESTRUCT COUNTDOWN AT :" + world.timeLeft);
        terminal.writeLine("WHAT WILL YOU DO NOW");
    }
}
```

#### CommandRunner.java

```java
// Sends each command to the class that knows how to do it
class CommandRunner {
    private final Movement movement;
    private final Handling handling;
    private final Looking looking;
    private final Devices devices;

    CommandRunner(Movement movement, Handling handling, Looking looking, Devices devices) {
        this.movement = movement;
        this.handling = handling;
        this.looking = looking;
        this.devices = devices;
    }

    void run(Command command) {
        switch (command.verb()) {
            case INVENTORY -> looking.inventory();
            case GO, NORTH, SOUTH, WEST, EAST, UP, DOWN -> movement.walk(command);
            case JUMP -> movement.jump();
            case GET, TAKE -> handling.get(command);
            case PUT -> handling.put(command);
            case OPEN -> handling.open(command);
            case EXAMINE -> looking.examine(command);
            case READ -> looking.read(command);
            case TIE -> handling.tie(command);
            case CLIMB -> movement.climb(command);
            case POINT -> devices.point(command);
            case EAT -> handling.eat(command);
            case UNLOCK -> devices.unlock(command);
            case LEAVE -> handling.leave(command);
            case TYPE -> devices.type(command);
            case PRESS -> devices.press(command);
            case SCORE -> looking.showScore();
            default -> { }
        }
    }
}
```

#### Movement.java

```java
// Walking, jumping and climbing
class Movement {
    private final World world;

    Movement(World world) {
        this.world = world;
    }

    void walk(Command command) {
        Direction direction = Direction.NONE;
        if (command.noun() == Noun.NONE) direction = directionNumber(command.verb().ordinal() - 2);
        if (command.noun().compareTo(Noun.NORTH) >= 0) direction = directionNumber(command.noun().ordinal() - 24);
        move(direction);
    }

    private Direction directionNumber(int number) {
        return Direction.values()[number];
    }

    private void move(Direction direction) {
        int room = world.room;
        // On the shelf and on the stool, up and down mean east and west
        if (room == 19 && direction == Direction.DOWN) direction = Direction.EAST;
        if (room == 20 && direction == Direction.DOWN) direction = Direction.EAST;
        if (room == 20 && direction == Direction.UP) direction = Direction.WEST;

        if (!world.catGone && room == 20 && direction == Direction.EAST) {
            world.message = "THE CAT WILL NOT LET YOU";
            return;
        }
        if (room == 2 && world.key().isCarried() && direction == Direction.WEST) {
            world.message = "YOU CANNOT TAKE THE KEY THROUGH";
            return;
        }
        // Not only one way: the angry mouse stops you from going anywhere
        if (room == 7 && !world.mouseFed()) {
            world.message = "AN ANGRY MOUSE BARS YOUR WAY";
            return;
        }

        int next = Map.step(room, direction);
        if (next != 0) world.room = next;
        world.message = next != 0 ? "OK" : "YOU CANNOT GO THAT WAY";
        if (direction == Direction.NONE) world.message = "GO WHERE?";
    }

    void jump() {
        world.message = "ARE YOU PRACTISING FOR THE OLYMPICS?";
        if (world.onTable && (world.room == 9 || world.room == 3)) world.message = "IT IS TOO FAR TO JUMP";
    }

    void climb(Command command) {
        Noun noun = command.noun();
        if (noun == Noun.THREAD && !world.threadTied()) world.message = "IT IS NOT TIED TO ANYTHING!";
        if (noun == Noun.THREAD && world.room == 9 && world.threadTied()) {
            world.room = 8;
            world.onTable = false;
            world.message = "OK";
            return;
        }
        if (noun == Noun.THREAD && world.room == 8 && world.threadTied()) {
            world.room = 9;
            world.onTable = true;
            world.message = "OK";
        }
        if (noun == Noun.TREE && world.room == 9) world.message = "IT IS TOO SMOOTH TO CLIMB";
        if (noun == Noun.STOOL && world.room == 19) move(Direction.DOWN);
        else if (noun == Noun.STOOL && world.room == 20) move(Direction.UP);
    }
}
```

#### Handling.java

```java
// Picking things up, putting them down and doing things with them
class Handling {
    private final World world;
    private final Terminal terminal;
    private final Looking looking;

    Handling(World world, Terminal terminal, Looking looking) {
        this.world = world;
        this.terminal = terminal;
        this.looking = looking;
    }

    void get(Command command) {
        if (command.noun() == Noun.TRAIN) {
            world.message = command.verbWord() + " THE " + command.nounWord() + " EH? VERY FUNNY!";
            return;
        }
        if (command.noun().compareTo(Noun.TRAIN) > 0) {
            world.message = "I CANNOT GET THE " + command.nounWord();
            return;
        }
        Item item = world.itemFor(command.noun());
        if (item.location != world.room) world.message = "IT IS NOT HERE";
        if (item.hidden) world.message = "WHAT " + command.nounWord() + "?";
        if (item.isCarried()) world.message = "YOU ALREADY HAVE IT";
        if (command.noun() != Noun.NONE && item.location == world.room && !item.hidden) {
            item.location = Item.CARRIED;
            world.message = "YOU HAVE THE " + command.nounWord();
        }
    }

    void put(Command command) {
        if (!world.itemFor(command.noun()).isCarried()) return;
        world.message = "NOT REALLY!";
        if (command.noun() != Noun.KEY) return;

        terminal.writeLine("PUT KEY WHERE");
        String answer = terminal.ask();
        Noun target = Vocabulary.findNoun(answer, command.noun());
        if (target == Noun.TRAIN || answer.equals("ON " + Vocabulary.nameOf(Noun.TRAIN))) {
            world.message = "WELL DONE!";
            world.keyOnTrain = true;
            world.key().location = world.room;
        }
    }

    void open(Command command) {
        // Opening anything while you carry the bottle lets the fly out
        if (!world.flyReleased && world.bottle().isCarried()) {
            world.flyReleased = true;
            world.setMouseFed(false);
            world.cheese().location = Item.GONE;
            world.message = "A LOUDLY BUZZING FLY FLIES OUT";
        }
        if (world.flyReleased && world.bottle().isCarried() && world.room == 20) {
            world.catGone = true;
            world.message += " AND THE CAT CHASES AFTER IT!";
        }
        if (world.room == 21 && command.noun() == Noun.BOX) {
            world.paper().hidden = false;
            world.message = "DUST SETTLES";
        }
        if (command.noun() == Noun.VIDEO) looking.examine(command);
    }

    void tie(Command command) {
        if (command.noun() != Noun.THREAD) {
            world.message = "CANNOT TIE " + command.nounWord();
            return;
        }
        if (!world.thread().isCarried()) return;

        terminal.writeLine("TIE THE THREAD TO WHAT");
        String answer = terminal.ask();
        Noun target = Vocabulary.findNoun(answer, command.noun());
        world.message = "CANNOT TIE IT TO " + answer;
        if (target == Noun.TREE && world.room == 9) {
            world.setThreadTied(true);
            world.thread().location = Item.GONE;
            world.message = "IT IS SECURELY TIED.";
        }
    }

    void eat(Command command) {
        if (command.noun() == Noun.CHEESE && world.cheese().isCarried()) {
            world.cheese().location = Item.GONE;
            world.message = "MUNCH CHOMP";
        }
    }

    void leave(Command command) {
        if (command.noun() == Noun.CHEESE && world.room == 7 && world.cheese().isCarried()) {
            world.setMouseFed(true);
            world.cheese().location = Item.GONE;
            world.bonus++;
            world.message = "THE MOUSE RUNS OFF WITH IT.";
        }
        Item item = world.itemFor(command.noun());
        if (item.isCarried()) {
            item.location = world.room;
            world.message = "DONE";
        }
    }
}
```

#### Looking.java

```java
// Looking at things, and asking how you are doing
class Looking {
    private final World world;
    private final Terminal terminal;
    private final Devices devices;

    Looking(World world, Terminal terminal, Devices devices) {
        this.world = world;
        this.terminal = terminal;
        this.devices = devices;
    }

    void examine(Command command) {
        Noun noun = command.noun();
        world.message = "NOTHING OF INTEREST";
        if (noun == Noun.VIDEO && world.room == 12) {
            world.cassette().hidden = false;
            world.message = "IT IS A MICRO - VCR";
        }
        if (noun == Noun.BOX && world.room == 21) world.message = "SOMETHING INSIDE";
        if (noun == Noun.TERMINAL && world.room == 24) devices.type(command);
        if (noun == Noun.TV && world.room == 12) world.message = "IT IS JUST A BOX WITH PHOTO STUCK ON";
        if (noun == Noun.BOTTLE) world.message = "IT CONTAINS A LARGE FLY";
        if (noun == Noun.CAT && world.room == 20 && !world.catGone) world.message = "IT BITES AND SCRATCHES!";
        if (noun == Noun.PAPER) read(command);
        if (noun == Noun.KEY && world.key().isCarried()) world.message = "THE NUMBER '111' IS ENGRAVED ON IT";
        if (noun == Noun.REMOTE && world.remote().isCarried()) world.message = "THERE IS A BIG RED BUTTON";
    }

    void read(Command command) {
        world.message = "NOTHING OF INTEREST";
        if (command.noun() == Noun.PAPER && world.paper().isCarried())
            world.message = "TERMINAL PASSWORD=" + Vocabulary.nameOf(Noun.GROCER);
    }

    void inventory() {
        terminal.writeLine("YOU ARE CARRYING:");
        for (int i = 1; i < world.items.length; i++)
            if (world.items[i].isCarried()) terminal.write(world.items[i].name + ",");
        world.message = "";
        terminal.writeLine();
        pressReturn();
    }

    void showScore() {
        int score = world.bonus;
        for (int i = 1; i < world.items.length; i++)
            if (world.items[i].isCarried()) score++;
        terminal.writeLine("YOUR SCORE = " + score);
        pressReturn();
    }

    private void pressReturn() {
        if (world.won) return;
        terminal.writeLine("PRESS RETURN TO CONTINUE");
        terminal.ask();
    }
}
```

#### Devices.java

```java
// The remote control, the terminal and the railway switch
class Devices {
    private final World world;
    private final Terminal terminal;

    Devices(World world, Terminal terminal) {
        this.world = world;
        this.terminal = terminal;
    }

    void point(Command command) {
        if (command.noun() != Noun.REMOTE || !world.remote().isCarried()) return;

        terminal.writeLine("POINT IT AT WHAT");
        String answer = terminal.ask();
        Noun target = Vocabulary.findNoun(answer, command.noun());
        if (target == Noun.MAXIMISER) world.setRemoteAimed(true);
        world.message = "VERY WELL";
    }

    void unlock(Command command) {
        boolean atLock = (command.noun() == Noun.TERMINAL || command.noun() == Noun.COMPUTER) && world.room == 24;
        if (atLock && !world.key().isCarried()) {
            world.message = "*! TAMPER *!";
            world.timeLeft -= 12;
            world.countdown = true;
        }
        if (atLock && world.key().isCarried()) {
            world.terminalOn = true;
            world.message = "TERMINAL ACTIVE";
        }
    }

    void type(Command command) {
        if (world.room != 24) {
            world.message = "NOTHING HERE TO TYPE ON!";
            return;
        }
        if (!world.terminalOn) {
            world.message = "THIS TERMINAL IS NON-ACTIVATED";
            return;
        }
        world.message = "THE TERMINAL ECHOES :" + command.nounWord();
        if (command.noun() == Noun.GROCER) {
            world.message = "CODEWORD ACCEPTED";
            world.codeAccepted = true;
        }
        if (command.noun() == Noun.NUMBER_111) world.message = "TERMINAL ID";
    }

    void press(Command command) {
        if (world.room == 14 && command.noun() == Noun.SWITCH && world.train().location == 22) {
            world.train().location = 14;
            world.message = "THE TRAIN CHUGS INTO SIGHT AND STOPS HERE";
            return;
        }
        if (world.room == 14 && command.noun() == Noun.SWITCH && world.train().location == 14) {
            world.train().location = 22;
            world.message = "THE TRAIN CHUGS AWAY AND INTO A TUNNEL";
        }
        // Any press takes the key along with the train, even if you are carrying it
        if (world.keyOnTrain) world.key().location = world.train().location;
        if (command.noun() == Noun.BUTTON && world.remoteAimed() && world.remote().isCarried()
                && world.room == 18 && world.codeAccepted) {
            world.bonus += 10;
            world.message = "THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE";
            world.won = true;
        }
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

// Micro Puzzle: a mini text adventure.
// Arrays are 1-based like the BASIC original (index 0 is unused).

// Verbs, in the order of the BASIC DATA lines
constexpr int INVENTORY = 1, GO = 2, JUMP = 9, GET = 10, TAKE = 11, PUT = 12, OPEN = 13, EXAMINE = 14,
              READ = 15, TIE = 16, CLIMB = 17, POINT = 18, EAT = 19, UNLOCK = 20, LEAVE = 21,
              TYPE = 22, PRESS = 23, SCORE = 24, UNKNOWN = 25;

// Nouns 1-8 are the objects you can carry, the rest are things you can only look at or use
constexpr int KEY = 1, CASSETTE = 2, CHEESE = 3, PAPER = 4, THREAD = 5, REMOTE = 6, BOTTLE = 7, TRAIN = 8,
              CAT = 9, SWITCH = 11, TREE = 13, VIDEO = 16, COMPUTER = 17, GROCER = 18, TERMINAL = 19,
              NUMBER_111 = 20, BUTTON = 21, MAXIMISER = 22, TV = 23, BOX = 24, STOOL = 31;

// Flags (F in the BASIC listing). Flags 1-8 hide the object with the same number.
constexpr int CASSETTE_HIDDEN = 2, MOUSE_FED = 3, PAPER_HIDDEN = 4, THREAD_TIED = 5, REMOTE_AIMED = 6,
              CAT_GONE = 9, ON_TABLE = 10, FLY_RELEASED = 11, TERMINAL_ON = 12, MOVED = 13, WON = 14,
              KEY_ON_TRAIN = 15, COUNTDOWN = 16, CODE_ACCEPTED = 17;

constexpr int ITEMS = 8, CARRIED = 25;

const std::string ROOMS[] = {
    "",
    "INSIDE THE MOUSEHOLE - IT IS VERY DARK IN HERE",
    "AT A MOUSEHOLE IN A CORNER OF THE ROOM",
    "ON THE EDGE OF A HIGH TABLE",
    "AT THE BACK OF A HALLWAY",
    "IN A STORAGE ROOM",
    "IN THE KITCHEN",
    "FURTHER DOWN A DARK SMELLY TUNNEL",
    "BY A RAILWAY SIDING",
    "AT THE BASE OF A TALL PLASTIC TREE ON THE EDGE OF A HIGH TABLE",
    "OUTSIDE THE OPEN DOOR OF AN ODDLY PROPORTIONED HOUSE",
    "IN A YELLOW FRONT ROOM",
    "BY A TV SET AND A RECORDER",
    "AT THE END OF A DARK TUNNEL",
    "BY A LARGE SWITCH CONNECTED TO THE RAILWAY TRACKS",
    "ALONGSIDE THE WINDING TRACK",
    "AT THE END OF THE LINE-THE TRACK DISAPPEARS THROUGH A HOLE IN THE WALL",
    "BELOW A WHOLE WALL OF OVERSIZED VIDEO SCREENS",
    "STANDING ON THE MAXIMISER PAD",
    "ON A SHELF OF DISTURBING APPARATUS - THERE IS A STOOL NEARBY",
    "ON A SHORT STEP STOOL",
    "ON THE FLOOR OF AN OVERTURNED BOX OF BROKEN ELECTRONIC PARTS",
    "AT A HOLE IN THE WALL FROM WHICH A RAILWAY LINE EMERGES",
    "AT THE BASE OF A SWIVEL CHIAR",
    "STANDING ON A COMPUTER TERMINAL WITH A SECRURITY LOCK",
};

// The rooms form a grid, six per row. These letters say which ways out each room has.
const std::string EXITS[] = {
    "", "SE", "SW", "SE", "SWE", "WE", "SW", "NS", "NS", "NE", "NW", "EW", "NW",
    "NS", "NE", "EW", "W", "S", "S", "NED", "EWUD", "EW", "EW", "NEW", "NW",
};

const std::string VERBS[] = {
    "", "I", "GO", "N", "S", "W", "E", "U", "D", "JUMP", "GET", "TAKE", "PUT", "OPEN",
    "EXAMINE", "READ", "TIE", "CLIMB", "POINT", "EAT", "UNLOCK", "LEAVE", "TYPE", "PRESS", "SCORE",
};

const std::string NOUNS[] = {
    "", "KEY", "CASSETTE", "CHEESE", "PAPER", "THREAD", "REMOTE-CONTROL", "BOTTLE", "TRAIN", "CAT",
    "DOOR", "SWITCH", "TUNNEL", "TREE", "HOLE", "MOUSE", "VIDEO", "COMPUTER", "GROCER", "TERMINAL",
    "111", "BUTTON", "MAXIMISER", "TV", "BOX", "NORTH", "SOUTH", "WEST", "EAST", "UP", "DOWN", "STOOL",
};

constexpr int VERB_COUNT = 24, NOUN_COUNT = 31;

// L: room of each object, 25 = carried, 0 = gone. Each object starts in its own room.
int loc[ITEMS + 1] = {0, 16, 12, 3, 21, 5, 17, 19, 14};
int flag[18] = {};  // F

int room = 11, bonus = 8, timeLeft = 100;
std::string message = "YOU AWAKEN..";
std::string verbWord, nounWord;
int verb = 0, obj = 0;

struct EndOfInput {};

// BASIC string functions (1-based, forgiving about the length)
std::string mid(const std::string& s, int start, int len) {
    if (start < 1 || start > static_cast<int>(s.size())) return "";
    return s.substr(start - 1, len);
}

std::string left(const std::string& s, int n) {
    return n <= 0 ? "" : s.substr(0, n);
}

std::string right(const std::string& s, int n) {
    int size = static_cast<int>(s.size());
    return n <= 0 ? "" : s.substr(size - std::min(n, size));
}

// Objects outside 1-8 are never carried (the original would stop with a subscript error)
int locOf(int o) {
    return o >= 0 && o <= ITEMS ? loc[o] : 0;
}

std::string ask() {
    std::cout << "> " << std::flush;
    std::string line;
    if (!std::getline(std::cin, line)) throw EndOfInput();
    std::transform(line.begin(), line.end(), line.begin(),
                   [](unsigned char c) { return static_cast<char>(std::toupper(c)); });
    return line;
}

void pause() {
    if (flag[WON] != 0) return;
    std::cout << "PRESS RETURN TO CONTINUE\n";
    ask();
}

void showScore() {
    int score = bonus;
    for (int i = 1; i <= ITEMS; i++)
        if (loc[i] == CARRIED) score++;
    std::cout << "YOUR SCORE = " << score << "\n";
    pause();
}

void showRoom() {
    std::cout << "\x1b[2J\x1b[H";
    std::cout << "MICRO PUZZLE\n";
    std::cout << "============\n";
    std::cout << "YOU ARE " << ROOMS[room] << "\n";
    if (room == 20 && flag[CAT_GONE] == 0) std::cout << "YOU ARE CONFRONTED BY A LARGE CAT\n";
    for (int i = 1; i <= ITEMS; i++)
        if (loc[i] == room && flag[i] == 0) std::cout << "THERE IS A " << NOUNS[i] << " HERE.\n";
    std::cout << "\n";
    std::cout << "YOU CAN GO ";
    for (char c : EXITS[room]) std::cout << c << ",";
    std::cout << "\n";
    std::cout << "------------------\n";
    std::cout << message << "\n";
    message = "WHAT?";
    if (flag[COUNTDOWN] == 1) std::cout << "SELF DESTRUCT COUNTDOWN AT :" << timeLeft << "\n";
    std::cout << "WHAT WILL YOU DO NOW\n";
}

// Lines 440-470: is the second word a known noun?
void findNoun() {
    for (int i = 1; i <= NOUN_COUNT; i++)
        if (nounWord == NOUNS[i]) obj = i;
}

// Lines 180-330: split into two words and look them up
void parseCommand(const std::string& q) {
    verbWord = "";
    nounWord = "";
    verb = 0;
    obj = 0;
    int li = static_cast<int>(q.size());
    for (int i = 1; i <= li; i++) {
        if (mid(q, i, 1) == " " && verbWord.empty()) verbWord = left(q, i - 1);
        if (mid(q, i + 1, 1) != " " && !verbWord.empty()) {
            nounWord = right(q, li - i);
            i = li;
        }
    }
    if (nounWord.empty()) verbWord = q;
    for (int i = 1; i <= VERB_COUNT; i++)
        if (verbWord == VERBS[i]) verb = i;
    findNoun();
    if (verb == 0) verb = UNKNOWN;
    if (!nounWord.empty() && obj == 0) message = "THAT IS SILLY";
    if (nounWord.empty()) message = "I NEED TWO WORDS";
    if (verb > SCORE && obj > 0) message = "YOU CAN'T " + q;
    if (verb > SCORE && obj == 0) message = "YOU DO NOT MAKE SENSE";
    if (verb < SCORE && obj > 0 && obj <= ITEMS) message = "YOU DO NOT HAVE " + nounWord;
}

void showInventory() {
    std::cout << "YOU ARE CARRYING:\n";
    for (int i = 1; i <= ITEMS; i++)
        if (loc[i] == CARRIED) std::cout << NOUNS[i] << ",";
    message = "";
    std::cout << "\n";
    pause();
}

void walk() {
    int dir = 0;
    if (obj == 0) dir = verb - 2;
    if (obj > 24) dir = obj - 24;
    if (room == 19 && dir == 6) dir = 4;
    if (room == 20 && dir == 6) dir = 4;
    if (room == 20 && dir == 5) dir = 3;
    if (flag[CAT_GONE] == 0 && room == 20 && dir == 4) { message = "THE CAT WILL NOT LET YOU"; return; }
    if (room == 2 && loc[KEY] == CARRIED && dir == 3) { message = "YOU CANNOT TAKE THE KEY THROUGH"; return; }
    if (room == 7 && flag[MOUSE_FED] == 0) { message = "AN ANGRY MOUSE BARS YOUR WAY"; return; }
    flag[MOVED] = 0;
    for (char c : EXITS[room]) {
        if (flag[MOVED] != 0) break;
        if (c == 'N' && dir == 1) { room -= 6; flag[MOVED] = 1; }
        else if (c == 'S' && dir == 2) { room += 6; flag[MOVED] = 1; }
        else if (c == 'W' && dir == 3) { room -= 1; flag[MOVED] = 1; }
        else if (c == 'E' && dir == 4) { room += 1; flag[MOVED] = 1; }
    }
    message = "OK";
    if (flag[MOVED] == 0) message = "YOU CANNOT GO THAT WAY";
    if (dir < 1) message = "GO WHERE?";
}

void doJump() {
    message = "ARE YOU PRACTISING FOR THE OLYMPICS?";
    if (flag[ON_TABLE] == 1 && (room == 9 || room == 3)) message = "IT IS TOO FAR TO JUMP";
}

void doGet() {
    if (obj == TRAIN) { message = verbWord + " THE " + nounWord + " EH? VERY FUNNY!"; return; }
    if (obj > ITEMS) { message = "I CANNOT GET THE " + nounWord; return; }
    if (loc[obj] != room) message = "IT IS NOT HERE";
    if (flag[obj] != 0) message = "WHAT " + nounWord + "?";
    if (loc[obj] == CARRIED) message = "YOU ALREADY HAVE IT";
    if (obj > 0 && loc[obj] == room && flag[obj] == 0) { loc[obj] = CARRIED; message = "YOU HAVE THE " + nounWord; }
}

void doPut() {
    if (locOf(obj) < CARRIED) return;
    message = "NOT REALLY!";
    if (obj != KEY) return;
    std::cout << "PUT KEY WHERE\n";
    nounWord = ask();
    if (!nounWord.empty()) findNoun();
    if (obj == TRAIN || nounWord == "ON " + NOUNS[TRAIN]) {
        message = "WELL DONE!";
        flag[KEY_ON_TRAIN] = 1;
        loc[KEY] = room;
    }
}

void doType() {
    if (room != 24) { message = "NOTHING HERE TO TYPE ON!"; return; }
    if (flag[TERMINAL_ON] == 0) { message = "THIS TERMINAL IS NON-ACTIVATED"; return; }
    message = "THE TERMINAL ECHOES :" + nounWord;
    if (obj == GROCER) { message = "CODEWORD ACCEPTED"; flag[CODE_ACCEPTED] = 1; }
    if (obj == NUMBER_111) message = "TERMINAL ID";
}

void doRead() {
    message = "NOTHING OF INTEREST";
    if (obj == PAPER && loc[PAPER] == CARRIED) message = "TERMINAL PASSWORD=" + NOUNS[GROCER];
}

void doExamine() {
    message = "NOTHING OF INTEREST";
    if (obj == VIDEO && room == 12) { flag[CASSETTE_HIDDEN] = 0; message = "IT IS A MICRO - VCR"; }
    if (obj == BOX && room == 21) message = "SOMETHING INSIDE";
    if (obj == TERMINAL && room == 24) doType();
    if (obj == TV && room == 12) message = "IT IS JUST A BOX WITH PHOTO STUCK ON";
    if (obj == BOTTLE) message = "IT CONTAINS A LARGE FLY";
    if (obj == CAT && room == 20 && flag[CAT_GONE] == 0) message = "IT BITES AND SCRATCHES!";
    if (obj == PAPER) doRead();
    if (obj == KEY && loc[KEY] == CARRIED) message = "THE NUMBER '111' IS ENGRAVED ON IT";
    if (obj == REMOTE && loc[REMOTE] == CARRIED) message = "THERE IS A BIG RED BUTTON";
}

void doOpen() {
    if (flag[FLY_RELEASED] == 0 && loc[BOTTLE] == CARRIED) {
        flag[FLY_RELEASED] = 1;
        flag[MOUSE_FED] = 0;
        loc[CHEESE] = 0;
        message = "A LOUDLY BUZZING FLY FLIES OUT";
    }
    if (flag[FLY_RELEASED] == 1 && loc[BOTTLE] == CARRIED && room == 20) {
        flag[CAT_GONE] = 1;
        message += " AND THE CAT CHASES AFTER IT!";
    }
    if (room == 21 && obj == BOX) { flag[PAPER_HIDDEN] = 0; message = "DUST SETTLES"; }
    if (obj == VIDEO) doExamine();
}

void doTie() {
    if (obj != THREAD) { message = "CANNOT TIE " + nounWord; return; }
    if (loc[THREAD] < CARRIED) return;
    std::cout << "TIE THE THREAD TO WHAT\n";
    nounWord = ask();
    if (!nounWord.empty()) findNoun();
    message = "CANNOT TIE IT TO " + nounWord;
    if (obj == TREE && room == 9) {
        flag[THREAD_TIED] = 1;
        loc[THREAD] = 0;
        message = "IT IS SECURELY TIED.";
    }
}

void doClimb() {
    if (obj == THREAD && flag[THREAD_TIED] == 0) message = "IT IS NOT TIED TO ANYTHING!";
    if (obj == THREAD && room == 9 && flag[THREAD_TIED] == 1) { room = 8; flag[ON_TABLE] = 0; message = "OK"; return; }
    if (obj == THREAD && room == 8 && flag[THREAD_TIED] == 1) { room = 9; flag[ON_TABLE] = 1; message = "OK"; }
    if (obj == TREE && room == 9) message = "IT IS TOO SMOOTH TO CLIMB";
    if (obj == STOOL && room == 19) { obj = 30; walk(); }  // "down" from the shelf is east, onto the stool
    if (obj == STOOL && room == 20) { obj = 29; walk(); }  // "up" from the stool is west, back to the shelf
}

void doPoint() {
    if (obj != REMOTE || loc[REMOTE] != CARRIED) return;
    std::cout << "POINT IT AT WHAT\n";
    nounWord = ask();
    if (!nounWord.empty()) findNoun();
    if (obj == MAXIMISER) flag[REMOTE_AIMED] = 1;
    message = "VERY WELL";
}

void doEat() {
    if (obj == CHEESE && loc[CHEESE] == CARRIED) { loc[CHEESE] = 0; message = "MUNCH CHOMP"; }
}

void doUnlock() {
    bool atLock = (obj == TERMINAL || obj == COMPUTER) && room == 24;
    if (atLock && loc[KEY] < CARRIED) {
        message = "*! TAMPER *!";
        timeLeft -= 12;
        flag[COUNTDOWN] = 1;
    }
    if (atLock && loc[KEY] == CARRIED) { flag[TERMINAL_ON] = 1; message = "TERMINAL ACTIVE"; }
}

void doLeave() {
    if (obj == CHEESE && room == 7 && loc[CHEESE] == CARRIED) {
        flag[MOUSE_FED] = 1;
        loc[CHEESE] = 0;
        bonus++;
        message = "THE MOUSE RUNS OFF WITH IT.";
    }
    if (locOf(obj) == CARRIED) { loc[obj] = room; message = "DONE"; }
}

void doPress() {
    if (room == 14 && obj == SWITCH && loc[TRAIN] == 22) {
        loc[TRAIN] = 14;
        message = "THE TRAIN CHUGS INTO SIGHT AND STOPS HERE";
        return;
    }
    if (room == 14 && obj == SWITCH && loc[TRAIN] == 14) {
        loc[TRAIN] = 22;
        message = "THE TRAIN CHUGS AWAY AND INTO A TUNNEL";
    }
    if (flag[KEY_ON_TRAIN] == 1) loc[KEY] = loc[TRAIN];
    if (obj == BUTTON && flag[REMOTE_AIMED] == 1 && loc[REMOTE] == CARRIED && room == 18 && flag[CODE_ACCEPTED] == 1) {
        bonus += 10;
        message = "THE MAXIMISER BEAM WORKS. YOU ARE RETURNED TO NORMAL SIZE";
        flag[WON] = 1;
    }
}

void runEarlyVerb() {
    if (verb == INVENTORY) showInventory();
    else if (verb >= GO && verb <= 8) walk();
    else if (verb == JUMP) doJump();
    else if (verb == GET || verb == TAKE) doGet();
    else if (verb == PUT) doPut();
    else if (verb == OPEN) doOpen();
    else if (verb == EXAMINE) doExamine();
}

void runLateVerb() {
    switch (verb) {
        case READ: doRead(); break;
        case TIE: doTie(); break;
        case CLIMB: doClimb(); break;
        case POINT: doPoint(); break;
        case EAT: doEat(); break;
        case UNLOCK: doUnlock(); break;
        case LEAVE: doLeave(); break;
        case TYPE: doType(); break;
        case PRESS: doPress(); break;
        case SCORE: showScore(); break;
        default: break;
    }
}

void play() {
    do {
        showRoom();
        parseCommand(ask());
        timeLeft--;
        if (verb > 14) runLateVerb(); else runEarlyVerb();
    } while (flag[WON] == 0 && timeLeft > 0);

    if (timeLeft < 1) message = "YOU HAVE RUN OUT OF TIME. THE MAXIMISER SELF DESTRUCTED!";
    std::cout << message << "\n";
    std::cout << "GAME OVER\n";
    if (timeLeft > 0) showScore();
}

int main() {
    flag[ON_TABLE] = 1;
    flag[PAPER_HIDDEN] = 1;
    flag[CASSETTE_HIDDEN] = 1;
    try {
        play();
    } catch (const EndOfInput&) {
        // No more input: stop quietly
    }
    return 0;
}
```

</details>

## Explanation

The book's program is a small adventure engine. The 24 rooms sit in a grid, six to a row, and each room has a string of exit letters such as `NEW`. Going north means room number minus 6, south plus 6, west minus 1 and east plus 1. Objects live in `L()`: a room number, `25` for *carried* and `0` for *gone*. The flags in `F()` do double duty, because a flag that hides an object also records what happened to it (a hidden cheese is a fed mouse).

Each turn the program splits your line into a verb and a noun (lines 180-220 of the book's listing), looks both up in the word lists (240-270) and writes a default complaint if one is missing (280-330). Then `ON VB GOSUB` jumps to the subroutine for that verb. Every puzzle is a few `IF` lines inside those subroutines, which is why the program is easy to extend: add a verb, add a subroutine.

The ports name the numbers (`Cat`, `Switch`, `Won`, `Carried`) and split the subroutines into methods, but the order of the `IF` lines is the original's, so the games answer exactly like the BASIC does. The OOP versions go one step further and turn `L()` and `F()` into `Item` objects and named properties on `World`.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81 (so its line numbers differ from the ones quoted above), and it was run on the real ZX-81 ROM in the ZEsarUX emulator, through a full winning game and a lost one. The changes: one statement per line (no `:`, so every `IF ... THEN a: b` jumps to a small subroutine at 6000 and up); there is no `DATA`/`READ`, so the verbs, exits and nouns are three strings `H$`, `R$` and `O$` (7, 4 and 14 characters per entry, padded with spaces) that are sliced, and the 24 room descriptions are one `PRINT` line each, picked with `GOSUB 9000+R*10`; there is no `MID$`/`LEFT$`/`RIGHT$` (slices instead) and no `ON VB GOSUB` (a row of `IF VB=n THEN GOSUB`); the ZX-81 evaluates both sides of `AND`, so an object number outside 1-8 is never used as an index into `L()` (the book's program would stop with a subscript error, as the other versions note); the time is `TL` because `L()` holds the object places; the ZX-81 has no `!` or `'`, so `!` became a full stop, `CAN'T` became `CANNOT`, `*! TAMPER *!` became `** TAMPER **` and the engraved `'111'` is shown in double quotes; and the screen cannot scroll, so the inventory, the score and the final message clear the screen first, and a long room text simply wraps at 32 characters.

## Challenges

1. **More Time** – The book suggests putting a higher value for `L` in line 1910 of the book's listing if you can't win in time. Make the number of moves an argument to the program.
2. **Synonyms** – `REMOTE` doesn't work, only `REMOTE-CONTROL`. Let the parser accept more than one word for each noun.
3. **Fair Mouse** – The mouse in the tunnel blocks every direction, even back where you came from. Change it so you can always retreat, and see what else in the game relied on that.
4. **A New Room** – Add a 25th room and a puzzle of your own. Which lists and which `IF` lines do you need to touch?

## Copyright

These programs are adaptations of the original _Usborne Computer Guides_ published in the 1980s. The books are free to download for personal or educational use from [Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Weird Computer Games](./).
