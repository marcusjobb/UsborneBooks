# Rendezvous

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

Your mission is a complicated one, so read these instructions carefully.

You must collect a case from a locker at the station, hand it over to your contact and get back to the airport before the last plane takes off (your computer will tell you what time this is).

Your computer will tell you where your contact will be at what time. You must leave a message at that place, before he gets there, telling him where and when you will meet him to hand over the case.

You must find out the password before you meet him, and make sure you are not more than 15 minutes late.

Before you can get the case, you must find the key to the locker and also its number. Unfortunately the key is in the hands of enemy agents, whose HQ is at the Hotel. You must find an enemy spy and follow him, hoping he will be careless enough to drop the key (and of course that he won't see you).

The map shows you the places you can go to: Airport, Bus Stop, Bridge, Canal, Church, Park, Cafe, Bank, Cinema, Hotel, Casino, Town Square, Post Office, Police Station, Fairground, Station, Town Hall, Embassy, Gardens and Castle.

### Words you can use

- **TIME** — Tells you what time it is.
- **MOVE** — Asks you where to. You can go anywhere marked on the map.
- **SAY** — The password.
- **EXAMINE** — Anything. (Examine the key to get the number.)
- **READ** — A message.
- **OPEN** — The locker.
- **FOLLOW** — An enemy spy.
- **WAIT** — For any length of time.
- **LEAVE** — A message.
- **SEARCH** — Anywhere (to find the key).
- **HELP** — Reminds you of time and place of meeting.

You can also use any of the names in capital letters on the map. You might need to make a note of the password and locker number (in code of course).

## Pseudocode

```plaintext
SET start hour (9 or 10), last-flight hour (15 or 16), contact hour (1 or 2 hours after start)
SET random places for: message, key, contact (one of the first 18 places, never Gardens or Castle)
SET random password and random locker number (100 to 999)
PLACE the player at the Airport, the enemy agent at the Hotel
SHOW the briefing and the last-flight time

LOOP forever
    SHOW the screen: last message, where you are
    IF the enemy agent is here THEN say so and count one more turn together ELSE reset the count
    IF the message is here and not yet read THEN say so
    IF a note was left AND the contact's hour has arrived
       AND the place matches the note AND now is within 15 minutes after the note's time
       THEN "CONTACT IS HERE"
    IF at the Airport, before the last flight, and the password was said to the contact THEN WIN
    READ a command word
    IF 3 turns with the enemy AND a 1-in-10 roll above 3 AND the word is not MOVE
       THEN "ENEMY AGENT SEES YOU!" and skip this turn
    IF 4 turns with the enemy THEN CAPTURED - lose
    RUN the command: MOVE / SAY / EXAMINE / READ / OPEN / FOLLOW / WAIT / LEAVE / SEARCH / TIME / HELP
       (anything else gives PARDON?)
    ADVANCE the clock by the minutes the command took
    IF a note was left and the contact's hour has arrived THEN the contact is now waiting
    IF the last flight's hour has arrived THEN TOO LATE - lose
    IF a roll is 10 THEN the enemy agent goes back to the Hotel
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Init[Randomize times, places, password, locker number]
    Init --> Brief[Show briefing and last flight]
    Brief --> Loop[Show location, message, enemy agent]
    Loop --> ContactCheck{Note left, contact waiting,<br/>right place and time?}
    ContactCheck -->|Yes| ShowContact["Print: CONTACT IS HERE"]
    ContactCheck -->|No| WinCheck
    ShowContact --> WinCheck{At Airport, before last flight,<br/>password said?}
    WinCheck -->|Yes| Win[Mission success, show spy rating]
    WinCheck -->|No| ReadCmd[Read a command word]
    ReadCmd --> EnemyCheck{Enemy agent with you<br/>3 or 4 turns?}
    EnemyCheck -->|"4 turns"| Lose1["Print: YOU ARE CAPTURED!"]
    EnemyCheck -->|"3 turns, spotted"| Skip["Print: ENEMY AGENT SEES YOU!"]
    Skip --> Loop
    EnemyCheck -->|No| Dispatch[Run the matching command]
    Dispatch --> Clock[Advance the clock]
    Clock --> TimeCheck{Last flight's hour reached?}
    TimeCheck -->|Yes| Lose2["Print: TOO LATE"]
    TimeCheck -->|No| Loop
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 RAND 0
20 GOSUB 5000
30 GOSUB 5300
40 LET P=1
50 LET Y=0
60 LET X=1
70 LET EP=10
80 LET U=0
90 LET UM=0
100 LET SI=0
110 LET NM=0
120 LET DT=0
130 LET S$=""
140 LET B$=""
200 CLS
210 PRINT
220 PRINT "RENDEZVOUS"
230 PRINT "=========="
240 LET NM=NM+1
250 PRINT
260 PRINT
270 PRINT B$
280 PRINT
290 PRINT
300 PRINT "YOU ARE AT THE ";R$(P*14-13 TO P*14)
310 IF EP<>P THEN LET NE=0
320 IF EP=P THEN PRINT "ENEMY AGENT IS HERE"
330 IF EP=P THEN LET NE=NE+1
340 IF P=MP AND F(1)=0 THEN PRINT "MESSAGE FOR YOU HERE"
350 LET F(3)=0
360 LET TM=H*60+M
370 IF F(4)=1 AND SI=P AND UM<=TM AND UM+15>TM THEN LET F(3)=1
380 IF F(3)=1 THEN PRINT "CONTACT IS HERE"
390 IF P=1 AND H<FH AND F(7)=1 THEN GOTO 4000
400 PRINT
410 PRINT
420 PRINT "WHAT NEXT"
430 LET B$=""
440 INPUT I$
445 RAND 0
450 LET V=12
460 IF I$="MOVE" THEN LET V=1
470 IF I$="SAY" THEN LET V=2
480 IF I$="EXAMINE" THEN LET V=3
490 IF I$="READ" THEN LET V=4
500 IF I$="OPEN" THEN LET V=5
510 IF I$="FOLLOW" THEN LET V=6
520 IF I$="WAIT" THEN LET V=7
530 IF I$="LEAVE" THEN LET V=8
540 IF I$="SEARCH" THEN LET V=9
550 IF I$="TIME" THEN LET V=10
560 IF I$="HELP" THEN LET V=11
580 LET RN=INT (RND*10)+1
590 IF NE=3 AND RN>3 AND V<>1 THEN LET B$="ENEMY AGENT SEES YOU."
600 IF NE=3 AND RN>3 AND V<>1 THEN GOTO 200
610 IF NE=4 THEN PRINT "YOU ARE CAPTURED."
620 IF NE=4 THEN STOP
630 GOSUB 1000+V*200
640 LET M=M+DT
650 IF M>59 THEN LET H=H+1
660 IF M>59 THEN LET M=M-60
670 IF F(2)=1 AND H>=CH THEN LET F(4)=1
680 IF H=FH THEN GOTO 4200
690 IF INT (RND*10)+1>9 THEN LET EP=10
700 GOTO 200
1200 PRINT
1210 PRINT "WHERE TO"
1220 INPUT N$
1230 GOSUB 4700
1240 IF NP=0 THEN GOTO 1220
1250 GOSUB 4600
1260 LET P=NP
1270 RETURN
1400 LET DT=5
1410 PRINT
1420 PRINT "SAY WHAT"
1430 INPUT Q$
1440 IF EP<>P THEN GOTO 1470
1450 LET B$="YOU ATTRACTED THE ENEMY AGENT."
1460 RETURN
1470 IF F(3)=1 THEN GOTO 1500
1480 LET B$="NOBODY HEARS YOU"
1490 RETURN
1500 IF Q$=P$ THEN GOTO 1530
1510 LET B$="CONTACT IGNORES YOU."
1520 RETURN
1530 IF F(6)=1 THEN LET B$="YOU MADE CONTACT - HE TAKES THE CASE."
1540 LET F(7)=1
1550 RETURN
1600 LET DT=5
1610 PRINT
1620 PRINT "WHAT DO YOU WANT TO EXAMINE"
1630 INPUT Q$
1640 LET B$="NOTHING SPECIAL."
1650 IF Q$="CASE" THEN LET B$="TOP SECRET."
1660 IF Q$="KEY" THEN LET B$="A NUMBER - "+STR$ (NL)
1670 RETURN
1800 IF P<>MP OR F(1)=1 THEN LET B$="NOTHING TO READ."
1810 IF P<>MP OR F(1)=1 THEN RETURN
1820 LET B$="A WORD - \""+P$+"\""
1830 LET F(1)=1
1840 RETURN
2000 LET DT=5
2010 IF P=16 THEN GOTO 2040
2020 LET B$="NOTHING TO OPEN"
2030 RETURN
2040 IF F(5)=1 THEN GOTO 2070
2050 LET B$="YOU HAVE NO KEY"
2060 RETURN
2070 PRINT
2080 PRINT "WHAT NUMBER LOCKER"
2090 INPUT YN
2100 IF NL=YN THEN GOTO 2130
2110 LET B$="THE KEY DOES NOT FIT"
2120 RETURN
2130 LET B$="LOCKER IS OPEN - YOU HAVE THE   CASE."
2140 LET F(6)=1
2150 RETURN
2200 LET DT=5
2210 IF EP=P THEN GOTO 2240
2220 LET B$="FOLLOW WHO?"
2230 RETURN
2240 LET NP=INT (RND*20)+1
2250 GOSUB 4600
2260 LET P=NP
2270 IF INT (RND*10)+1>8 THEN LET P=KP
2280 IF INT (RND*10)+1>7 THEN GOTO 2310
2290 LET EP=P
2300 LET B$="YOU KEPT HIM IN SIGHT"
2305 RETURN
2310 LET B$="YOU LOST HIM AFTER A WHILE."
2320 RETURN
2400 PRINT
2410 PRINT "HOW MANY MINUTES"
2420 INPUT DT
2430 RETURN
2600 PRINT
2610 PRINT "WHERE DO YOU WANT TO MEET"
2620 INPUT S$
2630 PRINT
2640 PRINT "WHAT TIME (HH.MM)"
2650 INPUT U
2660 LET N$=S$
2670 GOSUB 4700
2680 LET SI=NP
2690 LET UM=INT (U)*60+INT ((U-INT (U))*100+.5)
2700 IF P=CP AND TM<UM AND H<CH THEN LET F(2)=1
2710 LET DT=5
2720 RETURN
2800 LET B$="NOTHING HERE"
2810 LET DT=10
2820 IF P=KP THEN LET B$="YOU FOUND A KEY"
2830 IF P=KP THEN LET F(5)=1
2840 RETURN
3000 LET DT=0
3010 LET B$="TIME IS NOW "+STR$ (H)+"."+STR$ (M)
3020 RETURN
3200 LET DT=5
3210 CLS
3220 IF U=0 THEN GOTO 3260
3230 PRINT
3240 PRINT "MEETING PLACE IS"
3250 PRINT S$;" AT ";U
3260 GOSUB 4300
3270 RETURN
3400 LET DT=0
3410 LET B$="PARDON?"
3420 RETURN
4000 PRINT
4010 PRINT "WELL DONE. YOUR MISSION WAS A   SUCCESS."
4020 LET TL=(FH-H)*60-M
4030 LET S=INT ((20/NM+TL/120)*50)
4040 PRINT
4050 PRINT "YOUR SPY RATING"
4060 PRINT "IS ";S
4070 STOP
4200 PRINT "TOO LATE "
4210 STOP
4300 PRINT "LAST FLIGHT LEAVES"
4310 PRINT "AT ";FH;".00"
4320 PRINT
4330 PRINT "PRESS RETURN TO CONTINUE"
4340 INPUT Q$
4350 RETURN
4600 LET NY=INT ((NP-1)/5)
4610 LET NX=NP-5*NY
4620 LET DX=ABS (X-NX)
4630 LET DY=ABS (Y-NY)
4640 LET X=NX
4650 LET Y=NY
4660 LET D=SQR (DX**2+DY**2)
4670 LET DT=INT (5*D)
4680 RETURN
4700 LET NP=0
4710 IF LEN N$>14 THEN RETURN
4720 LET N$=N$+"              "
4730 FOR I=1 TO 20
4740 IF N$(1 TO 14)=R$(I*14-13 TO I*14) THEN LET NP=I
4750 NEXT I
4760 RETURN
5000 LET R$=""
5010 LET R$=R$+"AIRPORT       "
5020 LET R$=R$+"BUS STOP      "
5030 LET R$=R$+"BRIDGE        "
5040 LET R$=R$+"CANAL         "
5050 LET R$=R$+"CHURCH        "
5060 LET R$=R$+"PARK          "
5070 LET R$=R$+"CAFE          "
5080 LET R$=R$+"BANK          "
5090 LET R$=R$+"CINEMA        "
5100 LET R$=R$+"HOTEL         "
5110 LET R$=R$+"CASINO        "
5120 LET R$=R$+"TOWN SQUARE   "
5130 LET R$=R$+"POST OFFICE   "
5140 LET R$=R$+"POLICE STATION"
5150 LET R$=R$+"FAIRGROUND    "
5160 LET R$=R$+"STATION       "
5170 LET R$=R$+"TOWN HALL     "
5180 LET R$=R$+"EMBASSY       "
5190 LET R$=R$+"GARDENS       "
5200 LET R$=R$+"CASTLE        "
5210 DIM F(7)
5220 RETURN
5300 LET H=INT (RND*2)+9
5310 LET M=0
5320 LET FH=INT (RND*2)+15
5330 LET CH=INT (RND*2)+1+H
5340 CLS
5350 PRINT
5360 PRINT
5370 LET NE=0
5380 LET MP=INT (RND*18)+1
5390 LET KP=INT (RND*18)+1
5400 LET EP=INT (RND*18)+1
5410 LET CP=INT (RND*18)+1
5420 LET K=INT (RND*6)+1
5430 IF K=1 THEN LET P$="CUSTARD"
5440 IF K=2 THEN LET P$="KIPPER"
5450 IF K=3 THEN LET P$="KOALA"
5460 IF K=4 THEN LET P$="CRUMPET"
5470 IF K=5 THEN LET P$="CROSSWORD"
5480 IF K=6 THEN LET P$="KANGAROO"
5500 LET NL=INT (RND*900)+100
5510 PRINT "RENDEZVOUS"
5520 PRINT "=========="
5530 PRINT
5540 PRINT "COLLECT MESSAGE FROM"
5550 PRINT "THE ";R$(MP*14-13 TO MP*14)
5560 PRINT "CONTACT WILL COLLECT"
5570 PRINT "FROM THE ";R$(CP*14-13 TO CP*14)
5580 PRINT "AT ";CH;".00"
5590 GOSUB 4300
5600 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Globalization;

class Rendezvous
{
    static readonly Random Rnd = new();

    static readonly string[] Places =
    {
        "", "AIRPORT", "BUS STOP", "BRIDGE", "CANAL", "CHURCH",
        "PARK", "CAFE", "BANK", "CINEMA", "HOTEL",
        "CASINO", "TOWN SQUARE", "POST OFFICE", "POLICE STATION", "FAIRGROUND",
        "STATION", "TOWN HALL", "EMBASSY", "GARDENS", "CASTLE",
    };

    static readonly string[] Verbs =
    {
        "", "MOVE", "SAY", "EXAMINE", "READ", "OPEN", "FOLLOW", "WAIT", "LEAVE", "SEARCH", "TIME", "HELP",
    };

    static readonly string[] Passwords = { "CUSTARD", "KIPPER", "KOALA", "CRUMPET", "CROSSWORD", "KANGAROO" };

    // The same variables as the BASIC program
    static int p, x, y, ep, ne, nm, h, m, dt, fh, ch, mp, kp, cp, nl;
    static double u, t1;
    static string meetPlace = "", message = "", password = "";
    static readonly int[] f = new int[8]; // F(1) to F(7): flags for the mission

    static int Fna(int n) => Rnd.Next(n) + 1;

    static void Main()
    {
        SetUp();
        p = 1; y = 0; x = 1; ep = 10; // You start at the airport, the enemy at the hotel
        u = 0; nm = 0;

        while (true)
        {
            Console.Write("\x1b[2J\x1b[H"); // CLS
            Console.WriteLine();
            Console.WriteLine("RENDEZVOUS");
            Console.WriteLine("==========");
            nm++;
            Console.WriteLine();
            Console.WriteLine();
            Console.WriteLine(message);
            Console.WriteLine();
            Console.WriteLine();
            Console.WriteLine($"YOU ARE AT THE {Places[p]}");

            if (ep == p) { Console.WriteLine("ENEMY AGENT IS HERE"); ne++; }
            if (ep != p) ne = 0;
            if (p == mp && f[1] == 0) Console.WriteLine("MESSAGE FOR YOU HERE");

            f[3] = 0;
            t1 = h + m / 100.0;
            if (f[4] == 1 && Places[p] == meetPlace && u <= t1 && u + 0.15 > t1)
            {
                Console.WriteLine("CONTACT IS HERE");
                f[3] = 1;
            }

            if (p == 1 && h < fh && f[7] == 1) { Success(); return; }

            Console.WriteLine();
            Console.WriteLine();
            Console.WriteLine("WHAT NEXT");
            message = "";
            string command = AskText();

            int v = 0;
            for (int i = 1; i <= 11; i++)
                if (command == Verbs[i]) v = i;
            if (v == 0) v = 12;

            if (ne == 3 && Fna(10) > 3 && v != 1) { message = "ENEMY AGENT SEES YOU!"; continue; }
            if (ne == 4) { Console.WriteLine("YOU ARE CAPTURED!"); return; }

            switch (v)
            {
                case 1: Move(); break;
                case 2: Say(); break;
                case 3: Examine(); break;
                case 4: ReadMessage(); break;
                case 5: OpenLocker(); break;
                case 6: Follow(); break;
                case 7: Wait(); break;
                case 8: Leave(); break;
                case 9: Search(); break;
                case 10: Time(); break;
                case 11: Help(); break;
                default: dt = 0; message = "PARDON?"; break;
            }

            m += dt;
            if (m > 59) { m -= 60; h++; }
            if (f[2] == 1 && h >= ch) f[4] = 1;
            if (h == fh) { Console.WriteLine("TOO LATE "); return; }
            if (Fna(10) > 9) ep = 10;
        }
    }

    static void Move()
    {
        int np = 0;
        while (np == 0)
        {
            Console.WriteLine();
            Console.WriteLine("WHERE TO");
            string place = AskText();
            for (int i = 1; i <= 20; i++)
                if (place == Places[i]) np = i;
        }
        Travel(np);
        p = np;
    }

    static void Say()
    {
        dt = 5;
        Console.WriteLine();
        Console.WriteLine("SAY WHAT");
        string words = AskText();
        if (ep == p) { message = "YOU ATTRACTED THE ENEMY AGENT!"; return; }
        if (f[3] == 0) { message = "NOBODY HEARS YOU"; return; }
        if (words != password) { message = "CONTACT IGNORES YOU!"; return; }
        if (f[6] == 1) message = "YOU MADE CONTACT - HE TAKES THE CASE!";
        f[7] = 1;
    }

    static void Examine()
    {
        dt = 5;
        Console.WriteLine();
        Console.WriteLine("WHAT DO YOU WANT TO EXAMINE");
        string thing = AskText();
        if (thing == "CASE") { message = "TOP SECRET!"; return; }
        if (thing == "KEY") { message = $"A NUMBER - {nl}"; return; }
        message = "NOTHING SPECIAL!";
    }

    // Like the book, READ does not set the time it takes: the last one is used again
    static void ReadMessage()
    {
        if (p != mp || f[1] == 1) { message = "NOTHING TO READ!"; return; }
        message = $"A WORD - '{password}'";
        f[1] = 1;
    }

    static void OpenLocker()
    {
        dt = 5;
        if (p != 16) { message = "NOTHING TO OPEN"; return; }
        if (f[5] == 0) { message = "YOU HAVE NO KEY"; return; }
        Console.WriteLine();
        Console.WriteLine("WHAT NUMBER LOCKER");
        double number = AskNumber();
        if (nl != number) { message = "THE KEY DOES NOT FIT"; return; }
        message = "LOCKER IS OPEN - YOU HAVE THE CASE!";
        f[6] = 1;
    }

    static void Follow()
    {
        dt = 5;
        if (ep != p) { message = "FOLLOW WHO?"; return; }
        int np = Fna(20);
        Travel(np);
        p = np;
        if (Fna(10) > 8) p = kp; // He leads you to the key
        if (Fna(10) > 7) { message = "YOU LOST HIM AFTER A WHILE!"; return; }
        ep = p;
        message = "YOU KEPT HIM IN SIGHT";
    }

    static void Wait()
    {
        Console.WriteLine();
        Console.WriteLine("HOW MANY MINUTES");
        dt = AskWholeNumber();
    }

    static void Leave()
    {
        Console.WriteLine();
        Console.WriteLine("WHERE DO YOU WANT TO MEET");
        meetPlace = AskText();
        Console.WriteLine();
        Console.WriteLine("WHAT TIME (HH.MM)");
        u = AskNumber();
        if (p == cp && t1 < u && h < ch) f[2] = 1;
        dt = 5;
    }

    static void Search()
    {
        message = "NOTHING HERE";
        dt = 10;
        if (p == kp) { message = "YOU FOUND A KEY"; f[5] = 1; }
    }

    static void Time()
    {
        dt = 0;
        message = $"TIME IS NOW {h}.{m}";
    }

    static void Help()
    {
        dt = 5;
        if (u != 0)
        {
            Console.WriteLine();
            Console.WriteLine("MEETING PLACE IS");
            Console.WriteLine($"{meetPlace} AT {Basic(u)}");
        }
        LastFlight();
    }

    static void Success()
    {
        Console.WriteLine();
        Console.WriteLine("WELL DONE. YOUR MISSION WAS A SUCCESS!");
        int timeLeft = (fh - h) * 60 - m;
        int rating = (int)Math.Floor((20.0 / nm + timeLeft / 120.0) * 50);
        Console.WriteLine();
        Console.WriteLine("YOUR SPY RATING");
        Console.WriteLine($"IS {rating}");
    }

    // Distance on the 5 x 4 map decides how many minutes a journey takes
    static void Travel(int np)
    {
        int ny = (np - 1) / 5;
        int nx = np - 5 * ny;
        int dx = Math.Abs(x - nx), dy = Math.Abs(y - ny);
        x = nx; y = ny;
        double d = Math.Sqrt(dx * dx + dy * dy);
        dt = (int)(5 * d);
    }

    static void SetUp()
    {
        h = Fna(2) + 8; m = 0;
        fh = Fna(2) + 14;
        ch = Fna(2) + h;
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine();
        ne = 0;
        mp = Fna(18); kp = Fna(18);
        ep = Fna(18); cp = Fna(18);
        password = Passwords[Fna(6) - 1];
        nl = Fna(900) + 99;
        Console.WriteLine("RENDEZVOUS");
        Console.WriteLine("==========");
        Console.WriteLine();
        Console.WriteLine("COLLECT MESSAGE FROM");
        Console.WriteLine($"THE {Places[mp]}");
        Console.WriteLine("CONTACT WILL COLLECT");
        Console.WriteLine($"FROM THE {Places[cp]}");
        Console.WriteLine($"AT {ch}.00");
        LastFlight();
    }

    static void LastFlight()
    {
        Console.WriteLine("LAST FLIGHT LEAVES");
        Console.WriteLine($"AT {fh}.00");
        Console.WriteLine();
        Console.WriteLine("PRESS RETURN TO CONTINUE");
        AskText();
    }

    // INPUT: when the input runs out, the game ends quietly
    static string AskText()
    {
        Console.Write("? ");
        string? line = Console.ReadLine();
        if (line is null) Environment.Exit(0);
        return line.Trim().ToUpperInvariant();
    }

    static double AskNumber()
    {
        while (true)
        {
            string text = AskText();
            if (double.TryParse(text, NumberStyles.Float, CultureInfo.InvariantCulture, out double number)
                && double.IsFinite(number))
                return number;
            Console.WriteLine("? REDO FROM START");
        }
    }

    static int AskWholeNumber()
    {
        while (true)
        {
            string text = AskText();
            if (int.TryParse(text, NumberStyles.Integer, CultureInfo.InvariantCulture, out int number))
                return number;
            Console.WriteLine("? REDO FROM START");
        }
    }

    // Prints a number the way BASIC does: 12.3, not 12.30 or 12.0
    static string Basic(double n) => n.ToString("0.##########", CultureInfo.InvariantCulture);
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same mission, rebuilt with one class per file. `Mission` holds the secrets, `Clock` keeps the time, `City` knows the map, `Commands` has one method per word you can type, and `RendezvousGame` runs the loop. The input hides behind `IPlayerInput`, so the game never has to know about the keyboard. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same mission.

#### Program.cs

```csharp
// Pick a seed to replay the same mission: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new RendezvousGame(new ConsoleInput(), random);
game.Run();
```

#### RendezvousGame.cs

```csharp
// The game loop: show where you are, take an order, let the clock run.
public class RendezvousGame
{
    private readonly IPlayerInput input;
    private readonly Random random;
    private readonly Clock clock;
    private readonly Mission mission;
    private readonly Spy spy = new();
    private readonly EnemyAgent enemy = new();
    private readonly Commands commands;
    private int turns;

    public RendezvousGame(IPlayerInput input, Random random)
    {
        this.input = input;
        this.random = random;
        clock = new Clock(random.Next(1, 3) + 8);
        mission = new Mission(random, clock.Hour);
        commands = new Commands(mission, spy, enemy, clock, input, random);
    }

    public GameOutcome Run()
    {
        if (!Briefing()) return GameOutcome.NoMoreInput;

        while (true)
        {
            ShowScene();

            if (spy.Place == City.Airport && clock.Hour < mission.LastFlightHour && mission.Contacted)
            {
                ShowRating();
                return GameOutcome.Success;
            }

            Console.WriteLine();
            Console.WriteLine();
            string? order = input.AskText("WHAT NEXT");
            if (order is null) return GameOutcome.NoMoreInput;
            commands.Message = "";

            // Hang around the enemy for too long and things go wrong
            if (enemy.TurnsWithYou == 3 && random.Next(1, 11) > 3 && order != "MOVE")
            {
                commands.Message = "ENEMY AGENT SEES YOU!";
                continue;
            }
            if (enemy.TurnsWithYou == 4)
            {
                Console.WriteLine("YOU ARE CAPTURED!");
                return GameOutcome.Captured;
            }

            int? minutes = commands.Run(order);
            if (minutes is null) return GameOutcome.NoMoreInput;

            clock.Advance(minutes.Value);
            if (mission.NoteLeft && clock.Hour >= mission.ContactHour) mission.ContactWaiting = true;
            if (clock.Hour == mission.LastFlightHour)
            {
                Console.WriteLine("TOO LATE ");
                return GameOutcome.TooLate;
            }
            if (random.Next(1, 11) > 9) enemy.GoBackToHotel();
        }
    }

    private bool Briefing()
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine("RENDEZVOUS");
        Console.WriteLine("==========");
        Console.WriteLine();
        Console.WriteLine("COLLECT MESSAGE FROM");
        Console.WriteLine($"THE {City.NameOf(mission.MessagePlace)}");
        Console.WriteLine("CONTACT WILL COLLECT");
        Console.WriteLine($"FROM THE {City.NameOf(mission.ContactPlace)}");
        Console.WriteLine($"AT {mission.ContactHour}.00");
        return commands.ShowLastFlight();
    }

    private void ShowScene()
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine("RENDEZVOUS");
        Console.WriteLine("==========");
        turns++;
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine(commands.Message);
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine($"YOU ARE AT THE {City.NameOf(spy.Place)}");

        if (enemy.Watch(spy.Place)) Console.WriteLine("ENEMY AGENT IS HERE");
        if (spy.Place == mission.MessagePlace && !mission.MessageRead) Console.WriteLine("MESSAGE FOR YOU HERE");

        mission.ContactHere = mission.ContactWaiting && mission.IsMeetingNow(City.NameOf(spy.Place), clock.Reading);
        if (mission.ContactHere) Console.WriteLine("CONTACT IS HERE");
    }

    private void ShowRating()
    {
        Console.WriteLine();
        Console.WriteLine("WELL DONE. YOUR MISSION WAS A SUCCESS!");
        int minutesLeft = (mission.LastFlightHour - clock.Hour) * 60 - clock.Minute;
        int rating = (int)Math.Floor((20.0 / turns + minutesLeft / 120.0) * 50);
        Console.WriteLine();
        Console.WriteLine("YOUR SPY RATING");
        Console.WriteLine($"IS {rating}");
    }
}
```

#### Commands.cs

```csharp
using System.Globalization;

// One method per word you can type. Each returns how many minutes it took,
// or null when there is no more input.
public class Commands(Mission mission, Spy spy, EnemyAgent enemy, Clock clock, IPlayerInput input, Random random)
{
    private int lastMinutes;

    // What the next screen will show at the top
    public string Message { get; set; } = "";

    public int? Run(string order)
    {
        int? minutes = order switch
        {
            "MOVE" => Move(),
            "SAY" => Say(),
            "EXAMINE" => Examine(),
            "READ" => lastMinutes, // Like the book: READ takes as long as the last order did
            "OPEN" => Open(),
            "FOLLOW" => Follow(),
            "WAIT" => input.AskWholeNumber("\nHOW MANY MINUTES"),
            "LEAVE" => Leave(),
            "SEARCH" => Search(),
            "TIME" => Time(),
            "HELP" => Help(),
            _ => Pardon(),
        };
        if (order == "READ") Read();
        if (minutes is not null) lastMinutes = minutes.Value;
        return minutes;
    }

    public bool ShowLastFlight()
    {
        Console.WriteLine("LAST FLIGHT LEAVES");
        Console.WriteLine($"AT {mission.LastFlightHour}.00");
        Console.WriteLine();
        return input.AskText("PRESS RETURN TO CONTINUE") is not null;
    }

    private int? Move()
    {
        int? place = null;
        while (place is null)
        {
            string? name = input.AskText("\nWHERE TO");
            if (name is null) return null;
            place = City.Find(name);
        }
        return spy.TravelTo(place.Value);
    }

    private int? Say()
    {
        string? words = input.AskText("\nSAY WHAT");
        if (words is null) return null;

        if (enemy.Place == spy.Place) Message = "YOU ATTRACTED THE ENEMY AGENT!";
        else if (!mission.ContactHere) Message = "NOBODY HEARS YOU";
        else if (words != mission.Password) Message = "CONTACT IGNORES YOU!";
        else
        {
            // The book's quirk: the right password is enough, case or no case
            if (mission.HasCase) Message = "YOU MADE CONTACT - HE TAKES THE CASE!";
            mission.Contacted = true;
        }
        return 5;
    }

    private int? Examine()
    {
        string? thing = input.AskText("\nWHAT DO YOU WANT TO EXAMINE");
        if (thing is null) return null;

        Message = thing switch
        {
            "CASE" => "TOP SECRET!",
            "KEY" => $"A NUMBER - {mission.LockerNumber}", // Even if you don't have the key
            _ => "NOTHING SPECIAL!",
        };
        return 5;
    }

    private void Read()
    {
        if (spy.Place != mission.MessagePlace || mission.MessageRead)
        {
            Message = "NOTHING TO READ!";
            return;
        }
        Message = $"A WORD - '{mission.Password}'";
        mission.MessageRead = true;
    }

    private int? Open()
    {
        if (spy.Place != City.Station) { Message = "NOTHING TO OPEN"; return 5; }
        if (!mission.HasKey) { Message = "YOU HAVE NO KEY"; return 5; }

        double? number = input.AskNumber("\nWHAT NUMBER LOCKER");
        if (number is null) return null;

        if (number.Value != mission.LockerNumber) Message = "THE KEY DOES NOT FIT";
        else
        {
            Message = "LOCKER IS OPEN - YOU HAVE THE CASE!";
            mission.HasCase = true;
        }
        return 5;
    }

    private int? Follow()
    {
        if (enemy.Place != spy.Place) { Message = "FOLLOW WHO?"; return 5; }

        // The trip takes as long as the distance says, not five minutes
        int minutes = spy.TravelTo(random.Next(1, 21));
        if (random.Next(1, 11) > 8) spy.Place = mission.KeyPlace; // He leads you to the key

        if (random.Next(1, 11) > 7) Message = "YOU LOST HIM AFTER A WHILE!";
        else
        {
            enemy.Place = spy.Place;
            Message = "YOU KEPT HIM IN SIGHT";
        }
        return minutes;
    }

    private int? Leave()
    {
        string? place = input.AskText("\nWHERE DO YOU WANT TO MEET");
        if (place is null) return null;
        double? time = input.AskNumber("\nWHAT TIME (HH.MM)");
        if (time is null) return null;

        mission.MeetPlace = place;
        mission.MeetTime = time.Value;
        // The note only counts if it is left at the right place, for a later time, before the contact comes
        if (spy.Place == mission.ContactPlace && clock.Reading < time.Value && clock.Hour < mission.ContactHour)
            mission.NoteLeft = true;
        return 5;
    }

    private int? Search()
    {
        Message = "NOTHING HERE";
        if (spy.Place == mission.KeyPlace)
        {
            Message = "YOU FOUND A KEY";
            mission.HasKey = true;
        }
        return 10;
    }

    private int? Time()
    {
        Message = $"TIME IS NOW {clock}";
        return 0;
    }

    private int? Help()
    {
        if (mission.MeetTime != 0)
        {
            Console.WriteLine();
            Console.WriteLine("MEETING PLACE IS");
            Console.WriteLine($"{mission.MeetPlace} AT {mission.MeetTime.ToString("0.##########", CultureInfo.InvariantCulture)}");
        }
        return ShowLastFlight() ? 5 : null;
    }

    private int? Pardon()
    {
        Message = "PARDON?";
        return 0;
    }
}
```

#### City.cs

```csharp
// The town on the map: 20 places in a grid, five across and four down.
public static class City
{
    public const int Airport = 1;
    public const int Hotel = 10;
    public const int Station = 16;

    private static readonly string[] Places =
    [
        "AIRPORT", "BUS STOP", "BRIDGE", "CANAL", "CHURCH",
        "PARK", "CAFE", "BANK", "CINEMA", "HOTEL",
        "CASINO", "TOWN SQUARE", "POST OFFICE", "POLICE STATION", "FAIRGROUND",
        "STATION", "TOWN HALL", "EMBASSY", "GARDENS", "CASTLE",
    ];

    public static string NameOf(int place) => Places[place - 1];

    // Returns null if there is no such place
    public static int? Find(string name)
    {
        int index = Array.IndexOf(Places, name);
        return index < 0 ? null : index + 1;
    }

    public static MapSpot SpotOf(int place)
    {
        int row = (place - 1) / 5;
        return new MapSpot(place - 5 * row, row);
    }
}
```

#### MapSpot.cs

```csharp
// A square on the map. Five minutes per square, as the crow flies.
public readonly record struct MapSpot(int X, int Y)
{
    public int MinutesTo(MapSpot other)
    {
        int dx = X - other.X, dy = Y - other.Y;
        return (int)(5 * Math.Sqrt(dx * dx + dy * dy));
    }
}
```

#### Spy.cs

```csharp
// You. Place is where the game says you are, Spot is where you are on the map.
// They only differ when an enemy agent leads you to the key (a quirk from the book).
public class Spy
{
    public int Place { get; set; } = City.Airport;
    private MapSpot spot = City.SpotOf(City.Airport);

    // Returns how many minutes the journey took
    public int TravelTo(int place)
    {
        MapSpot target = City.SpotOf(place);
        int minutes = spot.MinutesTo(target);
        spot = target;
        Place = place;
        return minutes;
    }
}
```

#### EnemyAgent.cs

```csharp
// The enemy agent starts at the hotel, their HQ, and sometimes goes back there.
public class EnemyAgent
{
    public int Place { get; set; } = City.Hotel;

    // How many turns in a row you have been in the same place as the agent
    public int TurnsWithYou { get; private set; }

    // Returns true if the agent is where you are
    public bool Watch(int spyPlace)
    {
        TurnsWithYou = Place == spyPlace ? TurnsWithYou + 1 : 0;
        return Place == spyPlace;
    }

    public void GoBackToHotel() => Place = City.Hotel;
}
```

#### Clock.cs

```csharp
// The time of day, in whole hours and minutes.
public class Clock(int startHour)
{
    public int Hour { get; private set; } = startHour;
    public int Minute { get; private set; }

    // 10.25 means 25 past 10, the same way you type a meeting time
    public double Reading => Hour + Minute / 100.0;

    public void Advance(int minutes)
    {
        // Like the book, this only wraps once: a long WAIT can give 10.95
        Minute += minutes;
        if (Minute > 59)
        {
            Minute -= 60;
            Hour++;
        }
    }

    // Like the book: 10.5 means 10.05
    public override string ToString() => $"{Hour}.{Minute}";
}
```

#### Mission.cs

```csharp
// The secrets of this mission, and how far you have come.
public class Mission
{
    private static readonly string[] Passwords =
        ["CUSTARD", "KIPPER", "KOALA", "CRUMPET", "CROSSWORD", "KANGAROO"];

    public int LastFlightHour { get; }
    public int ContactHour { get; }
    public int MessagePlace { get; }
    public int KeyPlace { get; }
    public int ContactPlace { get; }
    public string Password { get; }
    public int LockerNumber { get; }

    public bool MessageRead { get; set; }
    public bool NoteLeft { get; set; }
    public bool ContactWaiting { get; set; }
    public bool ContactHere { get; set; }
    public bool HasKey { get; set; }
    public bool HasCase { get; set; }
    public bool Contacted { get; set; }

    public string MeetPlace { get; set; } = "";
    public double MeetTime { get; set; }

    public Mission(Random random, int startHour)
    {
        LastFlightHour = random.Next(1, 3) + 14;
        ContactHour = random.Next(1, 3) + startHour;
        MessagePlace = random.Next(1, 19);
        KeyPlace = random.Next(1, 19);
        ContactPlace = random.Next(1, 19);
        Password = Passwords[random.Next(Passwords.Length)];
        LockerNumber = random.Next(1, 901) + 99;
    }

    // The contact waits a quarter of an hour (15 on the clock) from the meeting time
    public bool IsMeetingNow(string placeName, double time) =>
        placeName == MeetPlace && MeetTime <= time && MeetTime + 0.15 > time;
}
```

#### IPlayerInput.cs

```csharp
// The game only asks questions. Where the answers come from
// (keyboard, test, AI player) is somebody else's problem.
// Every method returns null when there is no more input.
public interface IPlayerInput
{
    string? AskText(string question);
    double? AskNumber(string question);
    int? AskWholeNumber(string question);
}
```

#### ConsoleInput.cs

```csharp
using System.Globalization;

public class ConsoleInput : IPlayerInput
{
    public string? AskText(string question)
    {
        Console.WriteLine(question);
        return ReadAnswer();
    }

    // Like BASIC: keep asking until the answer is a number
    public double? AskNumber(string question)
    {
        Console.WriteLine(question);
        while (true)
        {
            string? answer = ReadAnswer();
            if (answer is null) return null;
            if (double.TryParse(answer, NumberStyles.Float, CultureInfo.InvariantCulture, out double number)
                && double.IsFinite(number))
                return number;
            Console.WriteLine("? REDO FROM START");
        }
    }

    public int? AskWholeNumber(string question)
    {
        Console.WriteLine(question);
        while (true)
        {
            string? answer = ReadAnswer();
            if (answer is null) return null;
            if (int.TryParse(answer, NumberStyles.Integer, CultureInfo.InvariantCulture, out int number))
                return number;
            Console.WriteLine("? REDO FROM START");
        }
    }

    private static string? ReadAnswer()
    {
        Console.Write("? ");
        return Console.ReadLine()?.Trim().ToUpperInvariant();
    }
}
```

#### GameOutcome.cs

```csharp
public enum GameOutcome
{
    Success,
    TooLate,
    Captured,
    NoMoreInput,
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import math
import random
import sys

PLACES = ["", "AIRPORT", "BUS STOP", "BRIDGE", "CANAL", "CHURCH",
          "PARK", "CAFE", "BANK", "CINEMA", "HOTEL",
          "CASINO", "TOWN SQUARE", "POST OFFICE", "POLICE STATION", "FAIRGROUND",
          "STATION", "TOWN HALL", "EMBASSY", "GARDENS", "CASTLE"]
VERBS = ["", "MOVE", "SAY", "EXAMINE", "READ", "OPEN", "FOLLOW", "WAIT", "LEAVE", "SEARCH", "TIME", "HELP"]
PASSWORDS = ["CUSTARD", "KIPPER", "KOALA", "CRUMPET", "CROSSWORD", "KANGAROO"]


def fna(n):
    return random.randint(1, n)


def ask_text():
    """INPUT: when the input runs out, the game ends quietly."""
    try:
        return input("? ").strip().upper()
    except EOFError:
        sys.exit(0)


def ask_number():
    while True:
        text = ask_text()
        try:
            number = float(text)
            if math.isfinite(number):
                return number
        except ValueError:
            pass
        print("? REDO FROM START")


def ask_whole_number():
    while True:
        text = ask_text()
        try:
            return int(text)
        except ValueError:
            print("? REDO FROM START")


def basic(n):
    """Prints a number the way BASIC does: 12.3, not 12.30 or 12.0."""
    return f"{n:.10f}".rstrip("0").rstrip(".")


def clear_screen():
    print("\x1b[2J\x1b[H", end="")


# The same variables as the BASIC program
s = {"f": [0] * 8}  # F(1) to F(7): flags for the mission


def last_flight():
    print("LAST FLIGHT LEAVES")
    print(f"AT {s['fh']}.00")
    print()
    print("PRESS RETURN TO CONTINUE")
    ask_text()


def set_up():
    s["h"] = fna(2) + 8
    s["m"] = 0
    s["fh"] = fna(2) + 14
    s["ch"] = fna(2) + s["h"]
    clear_screen()
    print()
    print()
    s["ne"] = 0
    s["mp"], s["kp"] = fna(18), fna(18)
    s["ep"], s["cp"] = fna(18), fna(18)
    s["password"] = PASSWORDS[fna(6) - 1]
    s["nl"] = fna(900) + 99
    print("RENDEZVOUS")
    print("==========")
    print()
    print("COLLECT MESSAGE FROM")
    print(f"THE {PLACES[s['mp']]}")
    print("CONTACT WILL COLLECT")
    print(f"FROM THE {PLACES[s['cp']]}")
    print(f"AT {s['ch']}.00")
    last_flight()


def travel(np):
    """Distance on the 5 x 4 map decides how many minutes a journey takes."""
    ny = (np - 1) // 5
    nx = np - 5 * ny
    dx, dy = abs(s["x"] - nx), abs(s["y"] - ny)
    s["x"], s["y"] = nx, ny
    s["dt"] = int(5 * math.sqrt(dx * dx + dy * dy))


def move():
    np = 0
    while np == 0:
        print()
        print("WHERE TO")
        place = ask_text()
        for i in range(1, 21):
            if place == PLACES[i]:
                np = i
    travel(np)
    s["p"] = np


def say():
    s["dt"] = 5
    print()
    print("SAY WHAT")
    words = ask_text()
    if s["ep"] == s["p"]:
        s["message"] = "YOU ATTRACTED THE ENEMY AGENT!"
        return
    if s["f"][3] == 0:
        s["message"] = "NOBODY HEARS YOU"
        return
    if words != s["password"]:
        s["message"] = "CONTACT IGNORES YOU!"
        return
    if s["f"][6] == 1:
        s["message"] = "YOU MADE CONTACT - HE TAKES THE CASE!"
    s["f"][7] = 1


def examine():
    s["dt"] = 5
    print()
    print("WHAT DO YOU WANT TO EXAMINE")
    thing = ask_text()
    if thing == "CASE":
        s["message"] = "TOP SECRET!"
    elif thing == "KEY":
        s["message"] = f"A NUMBER - {s['nl']}"
    else:
        s["message"] = "NOTHING SPECIAL!"


def read_message():
    # Like the book, READ does not set the time it takes: the last one is used again
    if s["p"] != s["mp"] or s["f"][1] == 1:
        s["message"] = "NOTHING TO READ!"
        return
    s["message"] = f"A WORD - '{s['password']}'"
    s["f"][1] = 1


def open_locker():
    s["dt"] = 5
    if s["p"] != 16:
        s["message"] = "NOTHING TO OPEN"
        return
    if s["f"][5] == 0:
        s["message"] = "YOU HAVE NO KEY"
        return
    print()
    print("WHAT NUMBER LOCKER")
    number = ask_number()
    if s["nl"] != number:
        s["message"] = "THE KEY DOES NOT FIT"
        return
    s["message"] = "LOCKER IS OPEN - YOU HAVE THE CASE!"
    s["f"][6] = 1


def follow():
    s["dt"] = 5
    if s["ep"] != s["p"]:
        s["message"] = "FOLLOW WHO?"
        return
    np = fna(20)
    travel(np)
    s["p"] = np
    if fna(10) > 8:
        s["p"] = s["kp"]  # He leads you to the key
    if fna(10) > 7:
        s["message"] = "YOU LOST HIM AFTER A WHILE!"
        return
    s["ep"] = s["p"]
    s["message"] = "YOU KEPT HIM IN SIGHT"


def wait():
    print()
    print("HOW MANY MINUTES")
    s["dt"] = ask_whole_number()


def leave():
    print()
    print("WHERE DO YOU WANT TO MEET")
    s["meet_place"] = ask_text()
    print()
    print("WHAT TIME (HH.MM)")
    s["u"] = ask_number()
    if s["p"] == s["cp"] and s["t1"] < s["u"] and s["h"] < s["ch"]:
        s["f"][2] = 1
    s["dt"] = 5


def search():
    s["message"] = "NOTHING HERE"
    s["dt"] = 10
    if s["p"] == s["kp"]:
        s["message"] = "YOU FOUND A KEY"
        s["f"][5] = 1


def time_now():
    s["dt"] = 0
    s["message"] = f"TIME IS NOW {s['h']}.{s['m']}"


def help_me():
    s["dt"] = 5
    if s["u"] != 0:
        print()
        print("MEETING PLACE IS")
        print(f"{s['meet_place']} AT {basic(s['u'])}")
    last_flight()


def pardon():
    s["dt"] = 0
    s["message"] = "PARDON?"


def success():
    print()
    print("WELL DONE. YOUR MISSION WAS A SUCCESS!")
    time_left = (s["fh"] - s["h"]) * 60 - s["m"]
    rating = math.floor((20 / s["nm"] + time_left / 120) * 50)
    print()
    print("YOUR SPY RATING")
    print(f"IS {rating}")


ACTIONS = [None, move, say, examine, read_message, open_locker, follow,
           wait, leave, search, time_now, help_me, pardon]


def main():
    set_up()
    s.update(p=1, y=0, x=1, ep=10, u=0, nm=0, dt=0, t1=0.0, meet_place="", message="")
    f = s["f"]

    while True:
        clear_screen()
        print()
        print("RENDEZVOUS")
        print("==========")
        s["nm"] += 1
        print()
        print()
        print(s["message"])
        print()
        print()
        print(f"YOU ARE AT THE {PLACES[s['p']]}")

        if s["ep"] == s["p"]:
            print("ENEMY AGENT IS HERE")
            s["ne"] += 1
        if s["ep"] != s["p"]:
            s["ne"] = 0
        if s["p"] == s["mp"] and f[1] == 0:
            print("MESSAGE FOR YOU HERE")

        f[3] = 0
        s["t1"] = s["h"] + s["m"] / 100
        if f[4] == 1 and PLACES[s["p"]] == s["meet_place"] and s["u"] <= s["t1"] < s["u"] + 0.15:
            print("CONTACT IS HERE")
            f[3] = 1

        if s["p"] == 1 and s["h"] < s["fh"] and f[7] == 1:
            success()
            return

        print()
        print()
        print("WHAT NEXT")
        s["message"] = ""
        command = ask_text()

        v = 12
        for i in range(1, 12):
            if command == VERBS[i]:
                v = i

        if s["ne"] == 3 and fna(10) > 3 and v != 1:
            s["message"] = "ENEMY AGENT SEES YOU!"
            continue
        if s["ne"] == 4:
            print("YOU ARE CAPTURED!")
            return

        ACTIONS[v]()

        s["m"] += s["dt"]
        if s["m"] > 59:
            s["m"] -= 60
            s["h"] += 1
        if f[2] == 1 and s["h"] >= s["ch"]:
            f[4] = 1
        if s["h"] == s["fh"]:
            print("TOO LATE ")
            return
        if fna(10) > 9:
            s["ep"] = 10


main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class Rendezvous {
    static final Random RND = new Random();
    static final Scanner SCANNER = new Scanner(System.in);

    static final String[] PLACES = {
        "", "AIRPORT", "BUS STOP", "BRIDGE", "CANAL", "CHURCH",
        "PARK", "CAFE", "BANK", "CINEMA", "HOTEL",
        "CASINO", "TOWN SQUARE", "POST OFFICE", "POLICE STATION", "FAIRGROUND",
        "STATION", "TOWN HALL", "EMBASSY", "GARDENS", "CASTLE"
    };
    static final String[] VERBS = {
        "", "MOVE", "SAY", "EXAMINE", "READ", "OPEN", "FOLLOW", "WAIT", "LEAVE", "SEARCH", "TIME", "HELP"
    };
    static final String[] PASSWORDS = { "CUSTARD", "KIPPER", "KOALA", "CRUMPET", "CROSSWORD", "KANGAROO" };

    // The same variables as the BASIC program
    static int p, x, y, ep, ne, nm, h, m, dt, fh, ch, mp, kp, cp, nl;
    static double u, t1;
    static String meetPlace = "", message = "", password = "";
    static final int[] f = new int[8]; // F(1) to F(7): flags for the mission

    static int fna(int n) {
        return RND.nextInt(n) + 1;
    }

    public static void main(String[] args) {
        setUp();
        p = 1; y = 0; x = 1; ep = 10; // You start at the airport, the enemy at the hotel
        u = 0; nm = 0;

        while (true) {
            System.out.print("\u001b[2J\u001b[H"); // CLS
            System.out.println();
            System.out.println("RENDEZVOUS");
            System.out.println("==========");
            nm++;
            System.out.println();
            System.out.println();
            System.out.println(message);
            System.out.println();
            System.out.println();
            System.out.println("YOU ARE AT THE " + PLACES[p]);

            if (ep == p) { System.out.println("ENEMY AGENT IS HERE"); ne++; }
            if (ep != p) ne = 0;
            if (p == mp && f[1] == 0) System.out.println("MESSAGE FOR YOU HERE");

            f[3] = 0;
            t1 = h + m / 100.0;
            if (f[4] == 1 && PLACES[p].equals(meetPlace) && u <= t1 && u + 0.15 > t1) {
                System.out.println("CONTACT IS HERE");
                f[3] = 1;
            }

            if (p == 1 && h < fh && f[7] == 1) { success(); return; }

            System.out.println();
            System.out.println();
            System.out.println("WHAT NEXT");
            message = "";
            String command = askText();

            int v = 0;
            for (int i = 1; i <= 11; i++)
                if (command.equals(VERBS[i])) v = i;
            if (v == 0) v = 12;

            if (ne == 3 && fna(10) > 3 && v != 1) { message = "ENEMY AGENT SEES YOU!"; continue; }
            if (ne == 4) { System.out.println("YOU ARE CAPTURED!"); return; }

            switch (v) {
                case 1 -> move();
                case 2 -> say();
                case 3 -> examine();
                case 4 -> readMessage();
                case 5 -> openLocker();
                case 6 -> follow();
                case 7 -> waitMinutes();
                case 8 -> leave();
                case 9 -> search();
                case 10 -> time();
                case 11 -> help();
                default -> { dt = 0; message = "PARDON?"; }
            }

            m += dt;
            if (m > 59) { m -= 60; h++; }
            if (f[2] == 1 && h >= ch) f[4] = 1;
            if (h == fh) { System.out.println("TOO LATE "); return; }
            if (fna(10) > 9) ep = 10;
        }
    }

    static void move() {
        int np = 0;
        while (np == 0) {
            System.out.println();
            System.out.println("WHERE TO");
            String place = askText();
            for (int i = 1; i <= 20; i++)
                if (place.equals(PLACES[i])) np = i;
        }
        travel(np);
        p = np;
    }

    static void say() {
        dt = 5;
        System.out.println();
        System.out.println("SAY WHAT");
        String words = askText();
        if (ep == p) { message = "YOU ATTRACTED THE ENEMY AGENT!"; return; }
        if (f[3] == 0) { message = "NOBODY HEARS YOU"; return; }
        if (!words.equals(password)) { message = "CONTACT IGNORES YOU!"; return; }
        if (f[6] == 1) message = "YOU MADE CONTACT - HE TAKES THE CASE!";
        f[7] = 1;
    }

    static void examine() {
        dt = 5;
        System.out.println();
        System.out.println("WHAT DO YOU WANT TO EXAMINE");
        String thing = askText();
        if (thing.equals("CASE")) { message = "TOP SECRET!"; return; }
        if (thing.equals("KEY")) { message = "A NUMBER - " + nl; return; }
        message = "NOTHING SPECIAL!";
    }

    // Like the book, READ does not set the time it takes: the last one is used again
    static void readMessage() {
        if (p != mp || f[1] == 1) { message = "NOTHING TO READ!"; return; }
        message = "A WORD - '" + password + "'";
        f[1] = 1;
    }

    static void openLocker() {
        dt = 5;
        if (p != 16) { message = "NOTHING TO OPEN"; return; }
        if (f[5] == 0) { message = "YOU HAVE NO KEY"; return; }
        System.out.println();
        System.out.println("WHAT NUMBER LOCKER");
        double number = askNumber();
        if (nl != number) { message = "THE KEY DOES NOT FIT"; return; }
        message = "LOCKER IS OPEN - YOU HAVE THE CASE!";
        f[6] = 1;
    }

    static void follow() {
        dt = 5;
        if (ep != p) { message = "FOLLOW WHO?"; return; }
        int np = fna(20);
        travel(np);
        p = np;
        if (fna(10) > 8) p = kp; // He leads you to the key
        if (fna(10) > 7) { message = "YOU LOST HIM AFTER A WHILE!"; return; }
        ep = p;
        message = "YOU KEPT HIM IN SIGHT";
    }

    static void waitMinutes() {
        System.out.println();
        System.out.println("HOW MANY MINUTES");
        dt = askWholeNumber();
    }

    static void leave() {
        System.out.println();
        System.out.println("WHERE DO YOU WANT TO MEET");
        meetPlace = askText();
        System.out.println();
        System.out.println("WHAT TIME (HH.MM)");
        u = askNumber();
        if (p == cp && t1 < u && h < ch) f[2] = 1;
        dt = 5;
    }

    static void search() {
        message = "NOTHING HERE";
        dt = 10;
        if (p == kp) { message = "YOU FOUND A KEY"; f[5] = 1; }
    }

    static void time() {
        dt = 0;
        message = "TIME IS NOW " + h + "." + m;
    }

    static void help() {
        dt = 5;
        if (u != 0) {
            System.out.println();
            System.out.println("MEETING PLACE IS");
            System.out.println(meetPlace + " AT " + basic(u));
        }
        lastFlight();
    }

    static void success() {
        System.out.println();
        System.out.println("WELL DONE. YOUR MISSION WAS A SUCCESS!");
        int timeLeft = (fh - h) * 60 - m;
        int rating = (int) Math.floor((20.0 / nm + timeLeft / 120.0) * 50);
        System.out.println();
        System.out.println("YOUR SPY RATING");
        System.out.println("IS " + rating);
    }

    // Distance on the 5 x 4 map decides how many minutes a journey takes
    static void travel(int np) {
        int ny = (np - 1) / 5;
        int nx = np - 5 * ny;
        int dx = Math.abs(x - nx), dy = Math.abs(y - ny);
        x = nx; y = ny;
        double d = Math.sqrt(dx * dx + dy * dy);
        dt = (int) (5 * d);
    }

    static void setUp() {
        h = fna(2) + 8; m = 0;
        fh = fna(2) + 14;
        ch = fna(2) + h;
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println();
        ne = 0;
        mp = fna(18); kp = fna(18);
        ep = fna(18); cp = fna(18);
        password = PASSWORDS[fna(6) - 1];
        nl = fna(900) + 99;
        System.out.println("RENDEZVOUS");
        System.out.println("==========");
        System.out.println();
        System.out.println("COLLECT MESSAGE FROM");
        System.out.println("THE " + PLACES[mp]);
        System.out.println("CONTACT WILL COLLECT");
        System.out.println("FROM THE " + PLACES[cp]);
        System.out.println("AT " + ch + ".00");
        lastFlight();
    }

    static void lastFlight() {
        System.out.println("LAST FLIGHT LEAVES");
        System.out.println("AT " + fh + ".00");
        System.out.println();
        System.out.println("PRESS RETURN TO CONTINUE");
        askText();
    }

    // INPUT: when the input runs out, the game ends quietly
    static String askText() {
        System.out.print("? ");
        System.out.flush();
        if (!SCANNER.hasNextLine()) System.exit(0);
        return SCANNER.nextLine().trim().toUpperCase();
    }

    static double askNumber() {
        while (true) {
            String text = askText();
            try {
                double number = Double.parseDouble(text);
                if (Double.isFinite(number)) return number;
            } catch (NumberFormatException e) {
                // Not a number: ask again
            }
            System.out.println("? REDO FROM START");
        }
    }

    static int askWholeNumber() {
        while (true) {
            String text = askText();
            try {
                return Integer.parseInt(text);
            } catch (NumberFormatException e) {
                System.out.println("? REDO FROM START");
            }
        }
    }

    // Prints a number the way BASIC does: 12.3, not 12.30 or 12.0
    static String basic(double n) {
        return java.math.BigDecimal.valueOf(n).stripTrailingZeros().toPlainString();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same mission.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same mission: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        RendezvousGame game = new RendezvousGame(new ConsoleInput(), random);
        game.run();
    }
}
```

#### RendezvousGame.java

```java
import java.util.Random;

// The game loop: show where you are, take an order, let the clock run.
public class RendezvousGame {
    private final PlayerInput input;
    private final Random random;
    private final Clock clock;
    private final Mission mission;
    private final Spy spy = new Spy();
    private final EnemyAgent enemy = new EnemyAgent();
    private final Commands commands;
    private int turns;

    public RendezvousGame(PlayerInput input, Random random) {
        this.input = input;
        this.random = random;
        this.clock = new Clock(random.nextInt(2) + 1 + 8);
        this.mission = new Mission(random, clock.hour());
        this.commands = new Commands(mission, spy, enemy, clock, input, random);
    }

    public GameOutcome run() {
        if (!briefing()) return GameOutcome.NO_MORE_INPUT;

        while (true) {
            showScene();

            if (spy.place() == City.AIRPORT && clock.hour() < mission.lastFlightHour() && mission.contacted) {
                showRating();
                return GameOutcome.SUCCESS;
            }

            System.out.println();
            System.out.println();
            String order = input.askText("WHAT NEXT");
            if (order == null) return GameOutcome.NO_MORE_INPUT;
            commands.message = "";

            // Hang around the enemy for too long and things go wrong
            if (enemy.turnsWithYou() == 3 && random.nextInt(10) + 1 > 3 && !order.equals("MOVE")) {
                commands.message = "ENEMY AGENT SEES YOU!";
                continue;
            }
            if (enemy.turnsWithYou() == 4) {
                System.out.println("YOU ARE CAPTURED!");
                return GameOutcome.CAPTURED;
            }

            Integer minutes = commands.run(order);
            if (minutes == null) return GameOutcome.NO_MORE_INPUT;

            clock.advance(minutes);
            if (mission.noteLeft && clock.hour() >= mission.contactHour()) mission.contactWaiting = true;
            if (clock.hour() == mission.lastFlightHour()) {
                System.out.println("TOO LATE ");
                return GameOutcome.TOO_LATE;
            }
            if (random.nextInt(10) + 1 > 9) enemy.goBackToHotel();
        }
    }

    private boolean briefing() {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println();
        System.out.println("RENDEZVOUS");
        System.out.println("==========");
        System.out.println();
        System.out.println("COLLECT MESSAGE FROM");
        System.out.println("THE " + City.nameOf(mission.messagePlace()));
        System.out.println("CONTACT WILL COLLECT");
        System.out.println("FROM THE " + City.nameOf(mission.contactPlace()));
        System.out.println("AT " + mission.contactHour() + ".00");
        return commands.showLastFlight();
    }

    private void showScene() {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println("RENDEZVOUS");
        System.out.println("==========");
        turns++;
        System.out.println();
        System.out.println();
        System.out.println(commands.message);
        System.out.println();
        System.out.println();
        System.out.println("YOU ARE AT THE " + City.nameOf(spy.place()));

        if (enemy.watch(spy.place())) System.out.println("ENEMY AGENT IS HERE");
        if (spy.place() == mission.messagePlace() && !mission.messageRead) System.out.println("MESSAGE FOR YOU HERE");

        mission.contactHere = mission.contactWaiting
                && mission.isMeetingNow(City.nameOf(spy.place()), clock.reading());
        if (mission.contactHere) System.out.println("CONTACT IS HERE");
    }

    private void showRating() {
        System.out.println();
        System.out.println("WELL DONE. YOUR MISSION WAS A SUCCESS!");
        int minutesLeft = (mission.lastFlightHour() - clock.hour()) * 60 - clock.minute();
        int rating = (int) Math.floor((20.0 / turns + minutesLeft / 120.0) * 50);
        System.out.println();
        System.out.println("YOUR SPY RATING");
        System.out.println("IS " + rating);
    }
}
```

#### Commands.java

```java
import java.math.BigDecimal;
import java.util.Random;

// One method per word you can type. Each returns how many minutes it took,
// or null when there is no more input.
public class Commands {
    private final Mission mission;
    private final Spy spy;
    private final EnemyAgent enemy;
    private final Clock clock;
    private final PlayerInput input;
    private final Random random;
    private int lastMinutes;

    // What the next screen will show at the top
    public String message = "";

    public Commands(Mission mission, Spy spy, EnemyAgent enemy, Clock clock, PlayerInput input, Random random) {
        this.mission = mission;
        this.spy = spy;
        this.enemy = enemy;
        this.clock = clock;
        this.input = input;
        this.random = random;
    }

    public Integer run(String order) {
        Integer minutes = switch (order) {
            case "MOVE" -> move();
            case "SAY" -> say();
            case "EXAMINE" -> examine();
            case "READ" -> read(); // Like the book: READ takes as long as the last order did
            case "OPEN" -> open();
            case "FOLLOW" -> follow();
            case "WAIT" -> input.askWholeNumber("\nHOW MANY MINUTES");
            case "LEAVE" -> leave();
            case "SEARCH" -> search();
            case "TIME" -> time();
            case "HELP" -> help();
            default -> pardon();
        };
        if (minutes != null) lastMinutes = minutes;
        return minutes;
    }

    public boolean showLastFlight() {
        System.out.println("LAST FLIGHT LEAVES");
        System.out.println("AT " + mission.lastFlightHour() + ".00");
        System.out.println();
        return input.askText("PRESS RETURN TO CONTINUE") != null;
    }

    private Integer move() {
        int place = 0;
        while (place == 0) {
            String name = input.askText("\nWHERE TO");
            if (name == null) return null;
            place = City.find(name);
        }
        return spy.travelTo(place);
    }

    private Integer say() {
        String words = input.askText("\nSAY WHAT");
        if (words == null) return null;

        if (enemy.place() == spy.place()) message = "YOU ATTRACTED THE ENEMY AGENT!";
        else if (!mission.contactHere) message = "NOBODY HEARS YOU";
        else if (!words.equals(mission.password())) message = "CONTACT IGNORES YOU!";
        else {
            // The book's quirk: the right password is enough, case or no case
            if (mission.hasCase) message = "YOU MADE CONTACT - HE TAKES THE CASE!";
            mission.contacted = true;
        }
        return 5;
    }

    private Integer examine() {
        String thing = input.askText("\nWHAT DO YOU WANT TO EXAMINE");
        if (thing == null) return null;

        message = switch (thing) {
            case "CASE" -> "TOP SECRET!";
            case "KEY" -> "A NUMBER - " + mission.lockerNumber(); // Even if you don't have the key
            default -> "NOTHING SPECIAL!";
        };
        return 5;
    }

    private Integer read() {
        if (spy.place() != mission.messagePlace() || mission.messageRead) {
            message = "NOTHING TO READ!";
        } else {
            message = "A WORD - '" + mission.password() + "'";
            mission.messageRead = true;
        }
        return lastMinutes;
    }

    private Integer open() {
        if (spy.place() != City.STATION) { message = "NOTHING TO OPEN"; return 5; }
        if (!mission.hasKey) { message = "YOU HAVE NO KEY"; return 5; }

        Double number = input.askNumber("\nWHAT NUMBER LOCKER");
        if (number == null) return null;

        if (number != mission.lockerNumber()) {
            message = "THE KEY DOES NOT FIT";
        } else {
            message = "LOCKER IS OPEN - YOU HAVE THE CASE!";
            mission.hasCase = true;
        }
        return 5;
    }

    private Integer follow() {
        if (enemy.place() != spy.place()) { message = "FOLLOW WHO?"; return 5; }

        // The trip takes as long as the distance says, not five minutes
        int minutes = spy.travelTo(random.nextInt(20) + 1);
        if (random.nextInt(10) + 1 > 8) spy.setPlace(mission.keyPlace()); // He leads you to the key

        if (random.nextInt(10) + 1 > 7) {
            message = "YOU LOST HIM AFTER A WHILE!";
        } else {
            enemy.setPlace(spy.place());
            message = "YOU KEPT HIM IN SIGHT";
        }
        return minutes;
    }

    private Integer leave() {
        String place = input.askText("\nWHERE DO YOU WANT TO MEET");
        if (place == null) return null;
        Double time = input.askNumber("\nWHAT TIME (HH.MM)");
        if (time == null) return null;

        mission.meetPlace = place;
        mission.meetTime = time;
        // The note only counts if it is left at the right place, for a later time, before the contact comes
        if (spy.place() == mission.contactPlace() && clock.reading() < time && clock.hour() < mission.contactHour()) {
            mission.noteLeft = true;
        }
        return 5;
    }

    private Integer search() {
        message = "NOTHING HERE";
        if (spy.place() == mission.keyPlace()) {
            message = "YOU FOUND A KEY";
            mission.hasKey = true;
        }
        return 10;
    }

    private Integer time() {
        message = "TIME IS NOW " + clock;
        return 0;
    }

    private Integer help() {
        if (mission.meetTime != 0) {
            System.out.println();
            System.out.println("MEETING PLACE IS");
            System.out.println(mission.meetPlace + " AT "
                    + BigDecimal.valueOf(mission.meetTime).stripTrailingZeros().toPlainString());
        }
        return showLastFlight() ? 5 : null;
    }

    private Integer pardon() {
        message = "PARDON?";
        return 0;
    }
}
```

#### City.java

```java
import java.util.List;

// The town on the map: 20 places in a grid, five across and four down.
public final class City {
    public static final int AIRPORT = 1;
    public static final int HOTEL = 10;
    public static final int STATION = 16;

    private static final List<String> PLACES = List.of(
            "AIRPORT", "BUS STOP", "BRIDGE", "CANAL", "CHURCH",
            "PARK", "CAFE", "BANK", "CINEMA", "HOTEL",
            "CASINO", "TOWN SQUARE", "POST OFFICE", "POLICE STATION", "FAIRGROUND",
            "STATION", "TOWN HALL", "EMBASSY", "GARDENS", "CASTLE");

    private City() {
    }

    public static String nameOf(int place) {
        return PLACES.get(place - 1);
    }

    // Returns 0 if there is no such place
    public static int find(String name) {
        return PLACES.indexOf(name) + 1;
    }

    public static MapSpot spotOf(int place) {
        int row = (place - 1) / 5;
        return new MapSpot(place - 5 * row, row);
    }
}
```

#### MapSpot.java

```java
// A square on the map. Five minutes per square, as the crow flies.
public record MapSpot(int x, int y) {
    public int minutesTo(MapSpot other) {
        int dx = x - other.x, dy = y - other.y;
        return (int) (5 * Math.sqrt(dx * dx + dy * dy));
    }
}
```

#### Spy.java

```java
// You. place() is where the game says you are, spot is where you are on the map.
// They only differ when an enemy agent leads you to the key (a quirk from the book).
public class Spy {
    private int place = City.AIRPORT;
    private MapSpot spot = City.spotOf(City.AIRPORT);

    public int place() {
        return place;
    }

    public void setPlace(int place) {
        this.place = place;
    }

    // Returns how many minutes the journey took
    public int travelTo(int newPlace) {
        MapSpot target = City.spotOf(newPlace);
        int minutes = spot.minutesTo(target);
        spot = target;
        place = newPlace;
        return minutes;
    }
}
```

#### EnemyAgent.java

```java
// The enemy agent starts at the hotel, their HQ, and sometimes goes back there.
public class EnemyAgent {
    private int place = City.HOTEL;
    private int turnsWithYou;

    public int place() {
        return place;
    }

    public void setPlace(int place) {
        this.place = place;
    }

    // How many turns in a row you have been in the same place as the agent
    public int turnsWithYou() {
        return turnsWithYou;
    }

    // Returns true if the agent is where you are
    public boolean watch(int spyPlace) {
        turnsWithYou = place == spyPlace ? turnsWithYou + 1 : 0;
        return place == spyPlace;
    }

    public void goBackToHotel() {
        place = City.HOTEL;
    }
}
```

#### Clock.java

```java
// The time of day, in whole hours and minutes.
public class Clock {
    private int hour;
    private int minute;

    public Clock(int startHour) {
        this.hour = startHour;
    }

    public int hour() {
        return hour;
    }

    public int minute() {
        return minute;
    }

    // 10.25 means 25 past 10, the same way you type a meeting time
    public double reading() {
        return hour + minute / 100.0;
    }

    public void advance(int minutes) {
        // Like the book, this only wraps once: a long WAIT can give 10.95
        minute += minutes;
        if (minute > 59) {
            minute -= 60;
            hour++;
        }
    }

    // Like the book: 10.5 means 10.05
    @Override
    public String toString() {
        return hour + "." + minute;
    }
}
```

#### Mission.java

```java
import java.util.List;
import java.util.Random;

// The secrets of this mission, and how far you have come.
public class Mission {
    private static final List<String> PASSWORDS =
            List.of("CUSTARD", "KIPPER", "KOALA", "CRUMPET", "CROSSWORD", "KANGAROO");

    private final int lastFlightHour;
    private final int contactHour;
    private final int messagePlace;
    private final int keyPlace;
    private final int contactPlace;
    private final String password;
    private final int lockerNumber;

    public boolean messageRead;
    public boolean noteLeft;
    public boolean contactWaiting;
    public boolean contactHere;
    public boolean hasKey;
    public boolean hasCase;
    public boolean contacted;

    public String meetPlace = "";
    public double meetTime;

    public Mission(Random random, int startHour) {
        lastFlightHour = random.nextInt(2) + 1 + 14;
        contactHour = random.nextInt(2) + 1 + startHour;
        messagePlace = random.nextInt(18) + 1;
        keyPlace = random.nextInt(18) + 1;
        contactPlace = random.nextInt(18) + 1;
        password = PASSWORDS.get(random.nextInt(PASSWORDS.size()));
        lockerNumber = random.nextInt(900) + 1 + 99;
    }

    public int lastFlightHour() { return lastFlightHour; }
    public int contactHour() { return contactHour; }
    public int messagePlace() { return messagePlace; }
    public int keyPlace() { return keyPlace; }
    public int contactPlace() { return contactPlace; }
    public String password() { return password; }
    public int lockerNumber() { return lockerNumber; }

    // The contact waits a quarter of an hour (15 on the clock) from the meeting time
    public boolean isMeetingNow(String placeName, double time) {
        return placeName.equals(meetPlace) && meetTime <= time && meetTime + 0.15 > time;
    }
}
```

#### PlayerInput.java

```java
// The game only asks questions. Where the answers come from
// (keyboard, test, AI player) is somebody else's problem.
// Every method returns null when there is no more input.
public interface PlayerInput {
    String askText(String question);

    Double askNumber(String question);

    Integer askWholeNumber(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Locale;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public String askText(String question) {
        System.out.println(question);
        return readAnswer();
    }

    // Like BASIC: keep asking until the answer is a number
    @Override
    public Double askNumber(String question) {
        System.out.println(question);
        while (true) {
            String answer = readAnswer();
            if (answer == null) return null;
            try {
                double number = Double.parseDouble(answer);
                if (Double.isFinite(number)) return number;
            } catch (NumberFormatException e) {
                // fall through to the re-ask below
            }
            System.out.println("? REDO FROM START");
        }
    }

    @Override
    public Integer askWholeNumber(String question) {
        System.out.println(question);
        while (true) {
            String answer = readAnswer();
            if (answer == null) return null;
            try {
                return Integer.parseInt(answer);
            } catch (NumberFormatException e) {
                System.out.println("? REDO FROM START");
            }
        }
    }

    private String readAnswer() {
        System.out.print("? ");
        System.out.flush();
        if (!scanner.hasNextLine()) return null;
        return scanner.nextLine().trim().toUpperCase(Locale.ROOT);
    }
}
```

#### GameOutcome.java

```java
public enum GameOutcome {
    SUCCESS,
    TOO_LATE,
    CAPTURED,
    NO_MORE_INPUT,
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <algorithm>
#include <cctype>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <random>
#include <sstream>
#include <string>

using namespace std;

const string PLACES[] = {
    "", "AIRPORT", "BUS STOP", "BRIDGE", "CANAL", "CHURCH",
    "PARK", "CAFE", "BANK", "CINEMA", "HOTEL",
    "CASINO", "TOWN SQUARE", "POST OFFICE", "POLICE STATION", "FAIRGROUND",
    "STATION", "TOWN HALL", "EMBASSY", "GARDENS", "CASTLE"
};
const string VERBS[] = {
    "", "MOVE", "SAY", "EXAMINE", "READ", "OPEN", "FOLLOW", "WAIT", "LEAVE", "SEARCH", "TIME", "HELP"
};
const string PASSWORDS[] = { "CUSTARD", "KIPPER", "KOALA", "CRUMPET", "CROSSWORD", "KANGAROO" };

mt19937 rng(random_device{}());

// The same variables as the BASIC program
int p, x, y, ep, ne, nm, h, m, dt, fh, ch, mp, kp, cp, nl;
double u, t1;
string meetPlace, message, password;
int f[8]; // F(1) to F(7): flags for the mission

int fna(int n) {
    return uniform_int_distribution<int>(1, n)(rng);
}

// INPUT: when the input runs out, the game ends quietly
string askText() {
    cout << "? " << flush;
    string line;
    if (!getline(cin, line)) exit(0);
    size_t start = line.find_first_not_of(" \t\r");
    size_t end = line.find_last_not_of(" \t\r");
    line = (start == string::npos) ? "" : line.substr(start, end - start + 1);
    for (char& c : line) c = static_cast<char>(toupper(static_cast<unsigned char>(c)));
    return line;
}

double askNumber() {
    while (true) {
        string text = askText();
        istringstream in(text);
        double number;
        if (in >> number && in.eof() && isfinite(number)) return number;
        cout << "? REDO FROM START" << endl;
    }
}

int askWholeNumber() {
    while (true) {
        string text = askText();
        istringstream in(text);
        int number;
        if (in >> number && in.eof()) return number;
        cout << "? REDO FROM START" << endl;
    }
}

// Prints a number the way BASIC does: 12.3, not 12.30 or 12.0
string basic(double n) {
    ostringstream out;
    out.precision(10);
    out << n;
    return out.str();
}

void lastFlight() {
    cout << "LAST FLIGHT LEAVES" << endl;
    cout << "AT " << fh << ".00" << endl;
    cout << endl;
    cout << "PRESS RETURN TO CONTINUE" << endl;
    askText();
}

void setUp() {
    h = fna(2) + 8; m = 0;
    fh = fna(2) + 14;
    ch = fna(2) + h;
    cout << "\x1b[2J\x1b[H";
    cout << endl << endl;
    ne = 0;
    mp = fna(18); kp = fna(18);
    ep = fna(18); cp = fna(18);
    password = PASSWORDS[fna(6) - 1];
    nl = fna(900) + 99;
    cout << "RENDEZVOUS" << endl;
    cout << "==========" << endl;
    cout << endl;
    cout << "COLLECT MESSAGE FROM" << endl;
    cout << "THE " << PLACES[mp] << endl;
    cout << "CONTACT WILL COLLECT" << endl;
    cout << "FROM THE " << PLACES[cp] << endl;
    cout << "AT " << ch << ".00" << endl;
    lastFlight();
}

// Distance on the 5 x 4 map decides how many minutes a journey takes
void travel(int np) {
    int ny = (np - 1) / 5;
    int nx = np - 5 * ny;
    int dx = abs(x - nx), dy = abs(y - ny);
    x = nx; y = ny;
    double d = sqrt(dx * dx + dy * dy);
    dt = static_cast<int>(5 * d);
}

void move() {
    int np = 0;
    while (np == 0) {
        cout << endl << "WHERE TO" << endl;
        string place = askText();
        for (int i = 1; i <= 20; i++)
            if (place == PLACES[i]) np = i;
    }
    travel(np);
    p = np;
}

void say() {
    dt = 5;
    cout << endl << "SAY WHAT" << endl;
    string words = askText();
    if (ep == p) { message = "YOU ATTRACTED THE ENEMY AGENT!"; return; }
    if (f[3] == 0) { message = "NOBODY HEARS YOU"; return; }
    if (words != password) { message = "CONTACT IGNORES YOU!"; return; }
    if (f[6] == 1) message = "YOU MADE CONTACT - HE TAKES THE CASE!";
    f[7] = 1;
}

void examine() {
    dt = 5;
    cout << endl << "WHAT DO YOU WANT TO EXAMINE" << endl;
    string thing = askText();
    if (thing == "CASE") { message = "TOP SECRET!"; return; }
    if (thing == "KEY") { message = "A NUMBER - " + to_string(nl); return; }
    message = "NOTHING SPECIAL!";
}

// Like the book, READ does not set the time it takes: the last one is used again
void readMessage() {
    if (p != mp || f[1] == 1) { message = "NOTHING TO READ!"; return; }
    message = "A WORD - '" + password + "'";
    f[1] = 1;
}

void openLocker() {
    dt = 5;
    if (p != 16) { message = "NOTHING TO OPEN"; return; }
    if (f[5] == 0) { message = "YOU HAVE NO KEY"; return; }
    cout << endl << "WHAT NUMBER LOCKER" << endl;
    double number = askNumber();
    if (nl != number) { message = "THE KEY DOES NOT FIT"; return; }
    message = "LOCKER IS OPEN - YOU HAVE THE CASE!";
    f[6] = 1;
}

void follow() {
    dt = 5;
    if (ep != p) { message = "FOLLOW WHO?"; return; }
    int np = fna(20);
    travel(np);
    p = np;
    if (fna(10) > 8) p = kp; // He leads you to the key
    if (fna(10) > 7) { message = "YOU LOST HIM AFTER A WHILE!"; return; }
    ep = p;
    message = "YOU KEPT HIM IN SIGHT";
}

void waitMinutes() {
    cout << endl << "HOW MANY MINUTES" << endl;
    dt = askWholeNumber();
}

void leave() {
    cout << endl << "WHERE DO YOU WANT TO MEET" << endl;
    meetPlace = askText();
    cout << endl << "WHAT TIME (HH.MM)" << endl;
    u = askNumber();
    if (p == cp && t1 < u && h < ch) f[2] = 1;
    dt = 5;
}

void search() {
    message = "NOTHING HERE";
    dt = 10;
    if (p == kp) { message = "YOU FOUND A KEY"; f[5] = 1; }
}

void timeNow() {
    dt = 0;
    message = "TIME IS NOW " + to_string(h) + "." + to_string(m);
}

void help() {
    dt = 5;
    if (u != 0) {
        cout << endl << "MEETING PLACE IS" << endl;
        cout << meetPlace << " AT " << basic(u) << endl;
    }
    lastFlight();
}

void success() {
    cout << endl << "WELL DONE. YOUR MISSION WAS A SUCCESS!" << endl;
    int timeLeft = (fh - h) * 60 - m;
    int rating = static_cast<int>(floor((20.0 / nm + timeLeft / 120.0) * 50));
    cout << endl << "YOUR SPY RATING" << endl;
    cout << "IS " << rating << endl;
}

int main() {
    setUp();
    p = 1; y = 0; x = 1; ep = 10; // You start at the airport, the enemy at the hotel
    u = 0; nm = 0;

    while (true) {
        cout << "\x1b[2J\x1b[H"; // CLS
        cout << endl << "RENDEZVOUS" << endl << "==========" << endl;
        nm++;
        cout << endl << endl << message << endl << endl << endl;
        cout << "YOU ARE AT THE " << PLACES[p] << endl;

        if (ep == p) { cout << "ENEMY AGENT IS HERE" << endl; ne++; }
        if (ep != p) ne = 0;
        if (p == mp && f[1] == 0) cout << "MESSAGE FOR YOU HERE" << endl;

        f[3] = 0;
        t1 = h + m / 100.0;
        if (f[4] == 1 && PLACES[p] == meetPlace && u <= t1 && u + 0.15 > t1) {
            cout << "CONTACT IS HERE" << endl;
            f[3] = 1;
        }

        if (p == 1 && h < fh && f[7] == 1) { success(); return 0; }

        cout << endl << endl << "WHAT NEXT" << endl;
        message = "";
        string command = askText();

        int v = 0;
        for (int i = 1; i <= 11; i++)
            if (command == VERBS[i]) v = i;
        if (v == 0) v = 12;

        if (ne == 3 && fna(10) > 3 && v != 1) { message = "ENEMY AGENT SEES YOU!"; continue; }
        if (ne == 4) { cout << "YOU ARE CAPTURED!" << endl; return 0; }

        switch (v) {
            case 1: move(); break;
            case 2: say(); break;
            case 3: examine(); break;
            case 4: readMessage(); break;
            case 5: openLocker(); break;
            case 6: follow(); break;
            case 7: waitMinutes(); break;
            case 8: leave(); break;
            case 9: search(); break;
            case 10: timeNow(); break;
            case 11: help(); break;
            default: dt = 0; message = "PARDON?"; break;
        }

        m += dt;
        if (m > 59) { m -= 60; h++; }
        if (f[2] == 1 && h >= ch) f[4] = 1;
        if (h == fh) { cout << "TOO LATE " << endl; return 0; }
        if (fna(10) > 9) ep = 10;
    }
}
```

</details>

## Explanation

A full spy mission: find the key by tailing an enemy agent from his hideout at the Hotel, open the station locker to get the case, read the message that reveals the password, leave word for your contact telling him where and when to meet you, say the password when he's actually there, and make it back to the airport before the last flight, all while managing the clock and staying out of the enemy agent's way. Your final spy rating rewards doing it in fewer moves with more time to spare.

How the game works under the hood:

- **The map** is a grid, five places across and four down. A trip takes five minutes per square, measured in a straight line (`INT(5 * distance)`).
- **The clock** is kept as hours `H` and minutes `M`. The time you type for a meeting, `10.30`, is compared with the clock as `H + M / 100` in the book (the ZX-81 listing turns both into minutes), and the contact waits 15 minutes (`0.15`) after it.
- **The enemy agent** stays at the Hotel until you `FOLLOW` him, and goes back there now and then. Stay with him three turns and he may spot you, four and you are captured.
- **Every command** sets how many minutes it took. `READ` never sets it, so it takes as long as your last command did, just like in the book.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81, and it was run on the real ZX-81 ROM in the ZEsarUX emulator. The changes: one statement per line (no `:`); `DEF FNA` became `INT (RND*N)+1`; there is no `DATA`/`READ`, so the 20 place names are one string `R$` (14 characters each) that is sliced, and the verbs and passwords are `IF` lines; `ON V GOSUB` became `GOSUB 1000+V*200`; the meeting place is looked up once when you `LEAVE` it, and the times are compared as whole minutes so `10.3` is exactly 10:30; the ZX-81 has no `!` or `'`, so `!` became a full stop and the password in `READ` is shown in double quotes; `RAND 0` seeds the random numbers; and `HELP` clears the screen first so that the 22 rows never fill up.

Quirks kept from the book, on purpose:

- `SAY` with the right password lets you win even if you don't have the case.
- `EXAMINE KEY` gives you the locker number even if you haven't found the key.
- `TIME` prints minutes without padding, so 10:05 shows as `10.5`.
- A very long `WAIT` only wraps the minutes once, so the clock can show `10.95`.

Where the conversions differ from the 1980s listing, to behave nicely on a modern computer:

- `WAIT` takes whole minutes only.
- Typing anything but a number gives `? REDO FROM START`, as BASIC does, instead of crashing.
- Your answers are turned to upper case, so `move` works as well as `MOVE`.
- `PRESS RETURN TO CONTINUE` waits for Enter.
- When the input ends, the game quits quietly.

## Challenges

1. **New passwords and places**: Change the passwords or the map's place names, as the book itself suggests.
2. **More locations**: Extend the map with new places to visit.
3. **Multiple contacts**: Add a second contact who must also be found and briefed.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
