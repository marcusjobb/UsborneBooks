# Tower of Terror

**Book**: _[Weird Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q)_   
**Author**: [Usborne Publishing](https://usborne.com/row/books/computer-and-coding-books)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Your mouth is dry, your legs are shaking, and your heart is thumping—you’ve entered the **Tower of Terror**. Press `G` to move through the rooms. Each step reveals new horrors: skeletons, ghosts, and a headless axeman. With each shock, your pulse rate rockets. Will you continue (`G`) or retreat (`R`) to recover? Watch the clock—you only have until midnight to reach the top of the tower and claim the treasure. If your pulse climbs above 150, panic takes over and you’ll hurl yourself out of the window.

## Pseudocode

```plaintext
SET room = 0, pulse = 50, comment = "GOOD LUCK"
SET hour = 9, minute = random 10 to 19
LOOP
    SET floor = INT(room / 5), roomOnFloor = room - floor * 5 + 1
    PRINT comment, floor, roomOnFloor, time and pulse
    SET comment = ""
    IF room = 30 THEN
        PRINT "WELL DONE"
        STOP
    END IF
    SET trapDoorFloor = random 1 to 9
    SET nasty = none
    IF random > 0.6 THEN
        PICK nasty type 1 to 3 (skeleton, ghost, headless axeman)
        SET shock = random 0 to 4 + floor + type * 2
        PRINT "AHEAD YOU SEE A ..."
    END IF
    WAIT for G or R
    IF G THEN
        IF nasty THEN
            SET pulse = pulse + shock * 2
            SET comment = "AAAHHHH!"
        END IF
        SET pulse = pulse - 1
        SET room = room + 1
    ELSE
        SET room = room - 1
        SET pulse = pulse - 5
    END IF
    IF room = -1 THEN SET room = 0
    SET minute = minute + random 1 to 3
    IF minute > 59 THEN SET minute = minute - 60, hour = hour + 1
    IF hour = 12 THEN PRINT "IT'S MIDNIGHT!", STOP
    IF pulse > 150 THEN PRINT "YOU HAVE GONE MAD", STOP
    IF pulse < 40 THEN SET pulse = 40
    IF floor = trapDoorFloor AND random > 0.5 THEN
        SET comment = "YOU FELL THROUGH A TRAP DOOR!"
        SET room = room - 5
        SET pulse = pulse + 10
    END IF
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    A[Start: room 0, pulse 50, time 9.10-9.19 PM] --> B[Show floor, room, time and pulse]
    B --> C{Room 30?}
    C -->|Yes| D[WELL DONE - treasure found]
    C -->|No| E[Maybe a nasty appears, 4 chances in 10]
    E --> F{G or R?}
    F -->|G| G[Nasty ahead? Pulse jumps. Pulse -1, room +1]
    F -->|R| H[Room -1, pulse -5]
    G --> I[Never below the ground floor]
    H --> I
    I --> J[Time moves 1-3 minutes]
    J --> K{Midnight?}
    K -->|Yes| L[IT'S MIDNIGHT - TOO LATE]
    K -->|No| M{Pulse above 150?}
    M -->|Yes| N[Gone mad - leaps from window]
    M -->|No| O[Pulse at least 40]
    O --> P{Trap door?}
    P -->|Yes| Q[Fall 5 rooms, pulse +10]
    P -->|No| B
    Q --> B
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 RAND 0
20 LET R$="GOOD LUCK"
30 LET RM=0
40 LET H=9
50 LET M=INT (RND*10)+10
60 LET P=50
70 CLS
80 PRINT
90 PRINT
100 PRINT "TOWER OF TERROR"
110 PRINT "==============="
120 PRINT
130 PRINT R$
140 LET R$=""
150 LET FL=INT (RM/5)
160 LET R=RM-FL*5+1
170 PRINT
180 PRINT "YOU ARE ON"
190 IF FL=0 THEN PRINT "THE GROUND FLOOR"
200 IF FL=6 THEN PRINT "THE TOP FLOOR"
210 IF FL<>0 AND FL<>6 THEN PRINT "FLOOR ";FL
220 PRINT "IN ROOM ";R
230 PRINT
240 PRINT "THE TIME IS ";H;".";M;" PM"
250 PRINT
260 PRINT "YOUR PULSE RATE IS ";P
270 LET GF=0
280 IF RM=30 THEN GOTO 520
290 LET TR=INT (RND*9)+1
300 IF RND>.6 THEN GOSUB 700
310 PRINT
320 PRINT "RETREAT OR GO ON (R/G)"
330 LET I$=INKEY$
340 IF I$<>"G" AND I$<>"R" THEN GOTO 330
350 IF I$="G" THEN GOSUB 650
360 IF I$="R" THEN LET RM=RM-1
370 IF I$="R" THEN LET P=P-5
380 IF RM=-1 THEN LET RM=0
390 LET M=M+INT (RND*3)+1
400 IF M>59 THEN LET H=H+1
410 IF M>59 THEN LET M=M-60
420 IF H=12 THEN GOTO 540
430 IF P>150 THEN GOTO 600
440 IF P<40 THEN LET P=40
450 IF FL=TR AND RND>.5 THEN GOSUB 800
460 GOTO 70
520 PRINT "WELL DONE"
530 STOP
540 CLS
550 PRINT "ITS MIDNIGHT."
560 PRINT
570 PRINT "TOO LATE."
580 STOP
600 CLS
610 PRINT "YOU HAVE GONE MAD AND"
620 PRINT "LEAPT FROM A WINDOW."
630 STOP
650 IF GF=1 THEN LET P=P+S*2
660 IF GF=1 THEN LET R$="AAAHHHH."
670 LET P=P-1
680 LET RM=RM+1
690 RETURN
700 LET TY=INT (RND*3)+1
710 IF TY=1 THEN LET W$="SKELETON"
720 IF TY=2 THEN LET W$="GHOST"
730 IF TY=3 THEN LET W$="HEADLESS AXEMAN"
740 LET S=INT (RND*5)+FL+TY*2
750 PRINT
760 PRINT "AHEAD YOU SEE A ";W$
770 LET GF=1
780 RETURN
800 LET R$="YOU FELL THROUGH A TRAP DOOR."
810 LET RM=RM-5
820 LET P=P+10
830 RETURN
```

</details>

## Modern Implementations

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class TowerOfTerror
{
    static readonly string[] Nasties = { "SKELETON", "GHOST", "HEADLESS AXEMAN" }; // lines 480-500

    // INT in BASIC rounds down, also for negative numbers
    static int FloorDiv(int a, int b) => (int)Math.Floor((double)a / b);

    // Like the INKEY$ loop on lines 240-250: only G and R count.
    // Returns null when there is no more input.
    static char? ReadKey()
    {
        while (true)
        {
            Console.Write("> ");
            string? line = Console.ReadLine();
            if (line is null) return null;

            line = line.Trim().ToUpper();
            if (line.Length > 0 && (line[0] == 'G' || line[0] == 'R')) return line[0];
        }
    }

    static void Main()
    {
        Random random = new Random();

        int roomCounter = 0; // RM, the room you are in (0-30)
        int hour = 9;
        int minute = random.Next(10, 20);
        int pulse = 50;
        string comment = "GOOD LUCK";
        int shock = 0;

        while (true)
        {
            Console.Write("\u001b[2J\u001b[H");
            Console.WriteLine();
            Console.WriteLine();
            Console.WriteLine("TOWER OF TERROR");
            Console.WriteLine(new string('=', 15));
            Console.WriteLine();
            Console.WriteLine(comment);
            comment = "";
            int floor = FloorDiv(roomCounter, 5);
            int room = roomCounter - floor * 5 + 1;

            Console.WriteLine();
            Console.WriteLine("YOU ARE ON");
            if (floor == 0) Console.WriteLine("THE GROUND FLOOR");
            if (floor == 6) Console.WriteLine("THE TOP FLOOR");
            if (floor > 0 && floor < 6) Console.WriteLine($"FLOOR {floor}");
            Console.WriteLine($"IN ROOM {room}");
            Console.WriteLine();
            Console.WriteLine($"THE TIME IS {hour}.{minute} PM");
            Console.WriteLine();
            Console.WriteLine($"YOUR PULSE RATE IS {pulse}");

            bool shockFlag = false;
            if (roomCounter == 30)
            {
                Console.WriteLine("WELL DONE ");
                return;
            }

            int trapFloor = random.Next(1, 10);
            if (random.NextDouble() > 0.6) // a nasty is waiting ahead
            {
                int kind = random.Next(1, 4);
                shock = random.Next(5) + floor + kind * 2;
                Console.WriteLine();
                Console.WriteLine("AHEAD YOU SEE A " + Nasties[kind - 1]);
                shockFlag = true;
            }

            Console.WriteLine();
            Console.WriteLine("RETREAT OR GO ON (R/G)");
            char? key = ReadKey();
            if (key is null) return; // No more input: give up quietly

            if (key == 'G')
            {
                if (shockFlag)
                {
                    pulse += shock * 2;
                    comment = "AAAHHHH!";
                }
                pulse -= 1;
                roomCounter += 1;
            }
            if (key == 'R')
            {
                roomCounter -= 1;
                pulse -= 5;
            }
            if (roomCounter == -1) roomCounter = 0;

            minute += random.Next(1, 4);
            if (minute > 59)
            {
                minute -= 60;
                hour += 1;
            }

            if (hour == 12)
            {
                Console.WriteLine();
                Console.WriteLine("IT'S MIDNIGHT!");
                Console.WriteLine();
                Console.WriteLine("TOO LATE!");
                return;
            }
            if (pulse > 150)
            {
                Console.WriteLine("YOU HAVE GONE MAD AND");
                Console.WriteLine("LEAPT FROM A WINDOW!");
                return;
            }
            if (pulse < 40) pulse = 40;
            if (floor == trapFloor && random.NextDouble() > 0.5)
            {
                comment = "YOU FELL THROUGH A TRAP DOOR!";
                roomCounter -= 5;
                pulse += 10;
            }
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Explorer` owns the room and the pulse, the `Clock` counts the minutes to midnight, and a `Nasty` knows how big a shock it gives. `TowerGame` runs the loop, and the keyboard hides behind `IPlayerInput`. Sixty lines of BASIC became eight files, which is the price of code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 11` to replay a climb that reaches the treasure (answer `G` unless a nasty is ahead, then `R` until your pulse has calmed down).

#### Program.cs

```csharp
// Pick a seed to replay the same climb: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new TowerGame(new Explorer(), new Clock(random), new ConsoleInput(), random);
game.Run();
```

#### TowerGame.cs

```csharp
// The game loop: show the room, let the player go on or retreat, then let the
// clock and the pulse have their say.
public class TowerGame(Explorer explorer, Clock clock, IPlayerInput input, Random random)
{
    public void Run()
    {
        string comment = "GOOD LUCK";

        while (true)
        {
            int floor = explorer.Floor; // the trap door is decided by the floor you started on
            ShowRoom(comment, floor);
            comment = "";

            if (explorer.ReachedTreasure)
            {
                Console.WriteLine("WELL DONE ");
                return;
            }

            int trapDoorFloor = random.Next(1, 10);
            Nasty? nasty = null;
            if (random.NextDouble() > 0.6)
            {
                nasty = Nasty.Appear(floor, random);
                Console.WriteLine();
                Console.WriteLine("AHEAD YOU SEE A " + nasty.Name);
            }

            Console.WriteLine();
            Console.WriteLine("RETREAT OR GO ON (R/G)");
            Move? move = input.AskForMove();
            if (move is null) return; // No more input: give up quietly

            if (move == Move.Go)
            {
                if (nasty is not null) comment = "AAAHHHH!";
                explorer.Advance(nasty);
            }
            else
            {
                explorer.Retreat();
            }

            explorer.StayInsideTower();
            clock.Tick();

            if (GameIsOver()) return;

            explorer.CatchBreath();
            if (floor == trapDoorFloor && random.NextDouble() > 0.5)
            {
                comment = "YOU FELL THROUGH A TRAP DOOR!";
                explorer.FallThroughTrapDoor();
            }
        }
    }

    private void ShowRoom(string comment, int floor)
    {
        Console.Write("\u001b[2J\u001b[H");
        Console.WriteLine();
        Console.WriteLine();
        Console.WriteLine("TOWER OF TERROR");
        Console.WriteLine(new string('=', 15));
        Console.WriteLine();
        Console.WriteLine(comment);
        Console.WriteLine();
        Console.WriteLine("YOU ARE ON");
        if (floor == 0) Console.WriteLine("THE GROUND FLOOR");
        if (floor == 6) Console.WriteLine("THE TOP FLOOR");
        if (floor > 0 && floor < 6) Console.WriteLine($"FLOOR {floor}");
        Console.WriteLine($"IN ROOM {explorer.RoomOnFloor}");
        Console.WriteLine();
        Console.WriteLine($"THE TIME IS {clock}");
        Console.WriteLine();
        Console.WriteLine($"YOUR PULSE RATE IS {explorer.Pulse}");
    }

    private bool GameIsOver()
    {
        if (clock.IsMidnight)
        {
            Console.WriteLine();
            Console.WriteLine("IT'S MIDNIGHT!");
            Console.WriteLine();
            Console.WriteLine("TOO LATE!");
            return true;
        }

        if (explorer.HasGoneMad)
        {
            Console.WriteLine("YOU HAVE GONE MAD AND");
            Console.WriteLine("LEAPT FROM A WINDOW!");
            return true;
        }

        return false;
    }
}
```

#### Explorer.cs

```csharp
// You. Your pulse and the room you are in are all the tower cares about.
public class Explorer
{
    private const int TreasureRoom = 30; // six floors of five rooms
    private const int PanicPulse = 150;
    private const int RestingPulse = 40;

    public int RoomCounter { get; private set; } // 0 is the first room on the ground floor
    public int Pulse { get; private set; } = 50;

    // Rounds down, also for negative numbers, like INT in BASIC
    public int Floor => (int)Math.Floor(RoomCounter / 5.0);
    public int RoomOnFloor => RoomCounter - Floor * 5 + 1;

    public bool ReachedTreasure => RoomCounter == TreasureRoom;
    public bool HasGoneMad => Pulse > PanicPulse;

    public void Advance(Nasty? nasty)
    {
        if (nasty is not null) Pulse += nasty.Shock * 2;
        Pulse -= 1;
        RoomCounter += 1;
    }

    public void Retreat()
    {
        RoomCounter -= 1;
        Pulse -= 5;
    }

    public void StayInsideTower()
    {
        if (RoomCounter == -1) RoomCounter = 0;
    }

    public void CatchBreath()
    {
        if (Pulse < RestingPulse) Pulse = RestingPulse;
    }

    public void FallThroughTrapDoor()
    {
        RoomCounter -= 5;
        Pulse += 10;
    }
}
```

#### Clock.cs

```csharp
// You have until midnight. Every move takes one to three minutes.
public class Clock(Random random)
{
    public int Hour { get; private set; } = 9;
    public int Minute { get; private set; } = random.Next(10, 20);

    public bool IsMidnight => Hour == 12;

    public void Tick()
    {
        Minute += random.Next(1, 4);
        if (Minute > 59)
        {
            Minute -= 60;
            Hour += 1;
        }
    }

    // The book prints the minutes as they are, so 9:02 shows up as "9.2 PM"
    public override string ToString() => $"{Hour}.{Minute} PM";
}
```

#### Nasty.cs

```csharp
// Something horrible waiting in the next room.
public record Nasty(string Name, int Shock)
{
    private static readonly string[] Names = { "SKELETON", "GHOST", "HEADLESS AXEMAN" };

    // The higher up the tower, and the nastier the creature, the bigger the shock
    public static Nasty Appear(int floor, Random random)
    {
        int kind = random.Next(1, 4);
        return new Nasty(Names[kind - 1], random.Next(5) + floor + kind * 2);
    }
}
```

#### Move.cs

```csharp
public enum Move
{
    Go,
    Retreat,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "go on or retreat". Where the answer comes from
// (keyboard, test, a very nervous explorer) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    Move? AskForMove();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public Move? AskForMove()
    {
        while (true)
        {
            Console.Write("> ");
            string? answer = Console.ReadLine();

            if (answer is null)
                return null;

            answer = answer.Trim().ToUpper();

            if (answer.StartsWith('G')) return Move.Go;
            if (answer.StartsWith('R')) return Move.Retreat;
        }
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

NASTIES = ["SKELETON", "GHOST", "HEADLESS AXEMAN"]  # lines 480-500

def read_key():
    """Like the INKEY$ loop on lines 240-250: only G and R count.
    Returns None when there is no more input."""
    while True:
        try:
            line = input("> ")
        except EOFError:
            return None
        key = line.strip().upper()[:1]
        if key in ("G", "R"):
            return key

def clear_screen():
    print("\033[2J\033[H", end="")

room_counter = 0                             # RM, the room you are in (0-30)
hour = 9
minute = int(random.random() * 10) + 10
pulse = 50
comment = "GOOD LUCK"

while True:
    clear_screen()
    print()
    print()
    print("TOWER OF TERROR")
    print("=" * 15)
    print()
    print(comment)
    comment = ""
    floor = room_counter // 5                # INT rounds down, also for negative numbers
    room = room_counter - floor * 5 + 1

    print()
    print("YOU ARE ON")
    if floor == 0:
        print("THE GROUND FLOOR")
    if floor == 6:
        print("THE TOP FLOOR")
    if 0 < floor < 6:
        print(f"FLOOR {floor}")
    print(f"IN ROOM {room}")
    print()
    print(f"THE TIME IS {hour}.{minute} PM")
    print()
    print(f"YOUR PULSE RATE IS {pulse}")

    shock_flag = False
    if room_counter == 30:
        print("WELL DONE ")
        break

    trap_floor = int(random.random() * 9 + 1)
    if random.random() > 0.6:                # a nasty is waiting ahead
        kind = int(random.random() * 3 + 1)
        shock = int(random.random() * 5) + floor + kind * 2
        print()
        print("AHEAD YOU SEE A " + NASTIES[kind - 1])
        shock_flag = True

    print()
    print("RETREAT OR GO ON (R/G)")
    key = read_key()
    if key is None:
        break
    if key == "G":
        if shock_flag:
            pulse += shock * 2
            comment = "AAAHHHH!"
        pulse -= 1
        room_counter += 1
    if key == "R":
        room_counter -= 1
        pulse -= 5
    if room_counter == -1:
        room_counter = 0

    minute += int(random.random() * 3 + 1)
    if minute > 59:
        minute -= 60
        hour += 1

    if hour == 12:
        print()
        print("IT'S MIDNIGHT!")
        print()
        print("TOO LATE!")
        break
    if pulse > 150:
        print("YOU HAVE GONE MAD AND")
        print("LEAPT FROM A WINDOW!")
        break
    if pulse < 40:
        pulse = 40
    if floor == trap_floor and random.random() > 0.5:
        comment = "YOU FELL THROUGH A TRAP DOOR!"
        room_counter -= 5
        pulse += 10
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class TowerOfTerror {
    static final String[] NASTIES = {"SKELETON", "GHOST", "HEADLESS AXEMAN"}; // lines 480-500

    // Like the INKEY$ loop on lines 240-250: only G and R count.
    // Returns 0 when there is no more input.
    static char readKey(Scanner scanner) {
        while (true) {
            System.out.print("> ");
            if (!scanner.hasNextLine()) return 0;

            String line = scanner.nextLine().trim().toUpperCase();
            if (!line.isEmpty() && (line.charAt(0) == 'G' || line.charAt(0) == 'R')) return line.charAt(0);
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        int roomCounter = 0; // RM, the room you are in (0-30)
        int hour = 9;
        int minute = random.nextInt(10, 20);
        int pulse = 50;
        String comment = "GOOD LUCK";
        int shock = 0;

        while (true) {
            System.out.print("\u001b[2J\u001b[H");
            System.out.println();
            System.out.println();
            System.out.println("TOWER OF TERROR");
            System.out.println("=".repeat(15));
            System.out.println();
            System.out.println(comment);
            comment = "";
            int floor = Math.floorDiv(roomCounter, 5); // INT rounds down, also for negative numbers
            int room = roomCounter - floor * 5 + 1;

            System.out.println();
            System.out.println("YOU ARE ON");
            if (floor == 0) System.out.println("THE GROUND FLOOR");
            if (floor == 6) System.out.println("THE TOP FLOOR");
            if (floor > 0 && floor < 6) System.out.println("FLOOR " + floor);
            System.out.println("IN ROOM " + room);
            System.out.println();
            System.out.println("THE TIME IS " + hour + "." + minute + " PM");
            System.out.println();
            System.out.println("YOUR PULSE RATE IS " + pulse);

            boolean shockFlag = false;
            if (roomCounter == 30) {
                System.out.println("WELL DONE ");
                return;
            }

            int trapFloor = random.nextInt(1, 10);
            if (random.nextDouble() > 0.6) { // a nasty is waiting ahead
                int kind = random.nextInt(1, 4);
                shock = random.nextInt(5) + floor + kind * 2;
                System.out.println();
                System.out.println("AHEAD YOU SEE A " + NASTIES[kind - 1]);
                shockFlag = true;
            }

            System.out.println();
            System.out.println("RETREAT OR GO ON (R/G)");
            char key = readKey(scanner);
            if (key == 0) return; // No more input: give up quietly

            if (key == 'G') {
                if (shockFlag) {
                    pulse += shock * 2;
                    comment = "AAAHHHH!";
                }
                pulse -= 1;
                roomCounter += 1;
            }
            if (key == 'R') {
                roomCounter -= 1;
                pulse -= 5;
            }
            if (roomCounter == -1) roomCounter = 0;

            minute += random.nextInt(1, 4);
            if (minute > 59) {
                minute -= 60;
                hour += 1;
            }

            if (hour == 12) {
                System.out.println();
                System.out.println("IT'S MIDNIGHT!");
                System.out.println();
                System.out.println("TOO LATE!");
                return;
            }
            if (pulse > 150) {
                System.out.println("YOU HAVE GONE MAD AND");
                System.out.println("LEAPT FROM A WINDOW!");
                return;
            }
            if (pulse < 40) pulse = 40;
            if (floor == trapFloor && random.nextDouble() > 0.5) {
                comment = "YOU FELL THROUGH A TRAP DOOR!";
                roomCounter -= 5;
                pulse += 10;
            }
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 1` to replay a climb that reaches the treasure.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same climb: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        TowerGame game = new TowerGame(new Explorer(), new Clock(random), new ConsoleInput(), random);
        game.run();
    }
}
```

#### TowerGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: show the room, let the player go on or retreat, then let the
// clock and the pulse have their say.
public class TowerGame {
    private final Explorer explorer;
    private final Clock clock;
    private final PlayerInput input;
    private final Random random;

    public TowerGame(Explorer explorer, Clock clock, PlayerInput input, Random random) {
        this.explorer = explorer;
        this.clock = clock;
        this.input = input;
        this.random = random;
    }

    public void run() {
        String comment = "GOOD LUCK";

        while (true) {
            int floor = explorer.floor(); // the trap door is decided by the floor you started on
            showRoom(comment, floor);
            comment = "";

            if (explorer.reachedTreasure()) {
                System.out.println("WELL DONE ");
                return;
            }

            int trapDoorFloor = random.nextInt(1, 10);
            Nasty nasty = null;
            if (random.nextDouble() > 0.6) {
                nasty = Nasty.appear(floor, random);
                System.out.println();
                System.out.println("AHEAD YOU SEE A " + nasty.name());
            }

            System.out.println();
            System.out.println("RETREAT OR GO ON (R/G)");
            Optional<Move> move = input.askForMove();
            if (move.isEmpty()) return; // No more input: give up quietly

            if (move.get() == Move.GO) {
                if (nasty != null) comment = "AAAHHHH!";
                explorer.advance(nasty);
            } else {
                explorer.retreat();
            }

            explorer.stayInsideTower();
            clock.tick();

            if (gameIsOver()) return;

            explorer.catchBreath();
            if (floor == trapDoorFloor && random.nextDouble() > 0.5) {
                comment = "YOU FELL THROUGH A TRAP DOOR!";
                explorer.fallThroughTrapDoor();
            }
        }
    }

    private void showRoom(String comment, int floor) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println();
        System.out.println("TOWER OF TERROR");
        System.out.println("=".repeat(15));
        System.out.println();
        System.out.println(comment);
        System.out.println();
        System.out.println("YOU ARE ON");
        if (floor == 0) System.out.println("THE GROUND FLOOR");
        if (floor == 6) System.out.println("THE TOP FLOOR");
        if (floor > 0 && floor < 6) System.out.println("FLOOR " + floor);
        System.out.println("IN ROOM " + explorer.roomOnFloor());
        System.out.println();
        System.out.println("THE TIME IS " + clock);
        System.out.println();
        System.out.println("YOUR PULSE RATE IS " + explorer.pulse());
    }

    private boolean gameIsOver() {
        if (clock.isMidnight()) {
            System.out.println();
            System.out.println("IT'S MIDNIGHT!");
            System.out.println();
            System.out.println("TOO LATE!");
            return true;
        }

        if (explorer.hasGoneMad()) {
            System.out.println("YOU HAVE GONE MAD AND");
            System.out.println("LEAPT FROM A WINDOW!");
            return true;
        }

        return false;
    }
}
```

#### Explorer.java

```java
// You. Your pulse and the room you are in are all the tower cares about.
public class Explorer {
    private static final int TREASURE_ROOM = 30; // six floors of five rooms
    private static final int PANIC_PULSE = 150;
    private static final int RESTING_PULSE = 40;

    private int roomCounter = 0; // 0 is the first room on the ground floor
    private int pulse = 50;

    public int pulse() { return pulse; }

    // Rounds down, also for negative numbers, like INT in BASIC
    public int floor() { return Math.floorDiv(roomCounter, 5); }
    public int roomOnFloor() { return roomCounter - floor() * 5 + 1; }

    public boolean reachedTreasure() { return roomCounter == TREASURE_ROOM; }
    public boolean hasGoneMad() { return pulse > PANIC_PULSE; }

    public void advance(Nasty nasty) {
        if (nasty != null) pulse += nasty.shock() * 2;
        pulse -= 1;
        roomCounter += 1;
    }

    public void retreat() {
        roomCounter -= 1;
        pulse -= 5;
    }

    public void stayInsideTower() {
        if (roomCounter == -1) roomCounter = 0;
    }

    public void catchBreath() {
        if (pulse < RESTING_PULSE) pulse = RESTING_PULSE;
    }

    public void fallThroughTrapDoor() {
        roomCounter -= 5;
        pulse += 10;
    }
}
```

#### Clock.java

```java
import java.util.Random;

// You have until midnight. Every move takes one to three minutes.
public class Clock {
    private final Random random;
    private int hour = 9;
    private int minute;

    public Clock(Random random) {
        this.random = random;
        this.minute = random.nextInt(10, 20);
    }

    public boolean isMidnight() { return hour == 12; }

    public void tick() {
        minute += random.nextInt(1, 4);
        if (minute > 59) {
            minute -= 60;
            hour += 1;
        }
    }

    // The book prints the minutes as they are, so 9:02 shows up as "9.2 PM"
    @Override
    public String toString() { return hour + "." + minute + " PM"; }
}
```

#### Nasty.java

```java
import java.util.Random;

// Something horrible waiting in the next room.
public record Nasty(String name, int shock) {
    private static final String[] NAMES = {"SKELETON", "GHOST", "HEADLESS AXEMAN"};

    // The higher up the tower, and the nastier the creature, the bigger the shock
    public static Nasty appear(int floor, Random random) {
        int kind = random.nextInt(1, 4);
        return new Nasty(NAMES[kind - 1], random.nextInt(5) + floor + kind * 2);
    }
}
```

#### Move.java

```java
public enum Move {
    GO,
    RETREAT
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "go on or retreat". Where the answer comes from
// (keyboard, test, a very nervous explorer) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Move> askForMove();
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<Move> askForMove() {
        while (true) {
            System.out.print("> ");

            if (!scanner.hasNextLine())
                return Optional.empty();

            String answer = scanner.nextLine().trim().toUpperCase();

            if (answer.startsWith("G")) return Optional.of(Move.GO);
            if (answer.startsWith("R")) return Optional.of(Move.RETREAT);
        }
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <cctype>
#include <cmath>
#include <cstdlib>
#include <ctime>
#include <iostream>
#include <random>
#include <string>

using namespace std;

const string NASTIES[] = {"SKELETON", "GHOST", "HEADLESS AXEMAN"}; // lines 480-500

// Like the INKEY$ loop on lines 240-250: only G and R count.
// Returns 0 when there is no more input.
char readKey() {
    while (true) {
        cout << "> " << flush;
        string line;
        if (!getline(cin, line)) return 0;

        size_t start = line.find_first_not_of(" \t\r");
        if (start == string::npos) continue;

        char key = toupper(static_cast<unsigned char>(line[start]));
        if (key == 'G' || key == 'R') return key;
    }
}

int main() {
    mt19937 random(random_device{}());
    auto between = [&](int low, int high) { return uniform_int_distribution<int>(low, high)(random); };
    auto chance = [&]() { return uniform_real_distribution<double>(0.0, 1.0)(random); };

    int roomCounter = 0; // RM, the room you are in (0-30)
    int hour = 9;
    int minute = between(10, 19);
    int pulse = 50;
    string comment = "GOOD LUCK";
    int shock = 0;

    while (true) {
        cout << "\033[2J\033[H";
        cout << "\n\n";
        cout << "TOWER OF TERROR\n";
        cout << string(15, '=') << "\n\n";
        cout << comment << "\n";
        comment = "";
        int floorNo = static_cast<int>(floor(roomCounter / 5.0)); // INT rounds down, also for negative numbers
        int room = roomCounter - floorNo * 5 + 1;

        cout << "\nYOU ARE ON\n";
        if (floorNo == 0) cout << "THE GROUND FLOOR\n";
        if (floorNo == 6) cout << "THE TOP FLOOR\n";
        if (floorNo > 0 && floorNo < 6) cout << "FLOOR " << floorNo << "\n";
        cout << "IN ROOM " << room << "\n";
        cout << "\nTHE TIME IS " << hour << "." << minute << " PM\n";
        cout << "\nYOUR PULSE RATE IS " << pulse << "\n";

        bool shockFlag = false;
        if (roomCounter == 30) {
            cout << "WELL DONE \n";
            return 0;
        }

        int trapFloor = between(1, 9);
        if (chance() > 0.6) { // a nasty is waiting ahead
            int kind = between(1, 3);
            shock = between(0, 4) + floorNo + kind * 2;
            cout << "\nAHEAD YOU SEE A " << NASTIES[kind - 1] << "\n";
            shockFlag = true;
        }

        cout << "\nRETREAT OR GO ON (R/G)\n";
        char key = readKey();
        if (key == 0) return 0; // No more input: give up quietly

        if (key == 'G') {
            if (shockFlag) {
                pulse += shock * 2;
                comment = "AAAHHHH!";
            }
            pulse -= 1;
            roomCounter += 1;
        }
        if (key == 'R') {
            roomCounter -= 1;
            pulse -= 5;
        }
        if (roomCounter == -1) roomCounter = 0;

        minute += between(1, 3);
        if (minute > 59) {
            minute -= 60;
            hour += 1;
        }

        if (hour == 12) {
            cout << "\nIT'S MIDNIGHT!\n\nTOO LATE!\n";
            return 0;
        }
        if (pulse > 150) {
            cout << "YOU HAVE GONE MAD AND\nLEAPT FROM A WINDOW!\n";
            return 0;
        }
        if (pulse < 40) pulse = 40;
        if (floorNo == trapFloor && chance() > 0.5) {
            comment = "YOU FELL THROUGH A TRAP DOOR!";
            roomCounter -= 5;
            pulse += 10;
        }
    }
}
```

</details>

## Explanation

The book's listing keeps the whole tower in one number, `RM`. Five rooms make a floor, so `INT(RM/5)` gives the floor and `RM-FL*5+1` the room on it. Room 30 is the first room on the top floor (floor 6) and the only way to win. Every move costs one to three minutes, and you start between 9.10 and 9.19 PM, so you have roughly 80 moves until midnight.

The pulse is what keeps you honest. Going on costs 1 point, retreating calms you by 5, and a nasty you walk past adds *twice its shock*. The shock grows with the floor and with how nasty the creature is (`INT(RND(1)*5)+FL+TY*2`). Above 150 you go mad. The pulse never falls below 40. A trap door only exists on the floor the dice picked (`TR`), and even there it opens only half the time. It drops you five rooms and adds 10 to the pulse.

A few details come straight from the book and are kept on purpose:

- The minutes are printed as they are, so 9:02 shows as `9.2 PM`.
- If you retreat from the first room, `RM` becomes -1 and is put back to 0 before the next lap.
- Retreat from the first room of floor 1 and fall through a trap door, and `RM` is -1 for one lap. The screen then says `FLOOR -1`, `IN ROOM 5`. `INT` rounds down, so the ports use floor division, not truncation.
- `INKEY$` reads one key without Enter. The ports ask for a line instead and look at its first letter, `G` or `R` in any case. Anything else asks again.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81, and it was run on the real ZX-81 ROM in the ZEsarUX emulator. The changes: one statement per line (no `:`); `RND(1)` became `RND` (`INT (RND*N)+1`); the `G$(3)` array and its `DIM` are gone, the three nasties are set with `IF` lines; the ZX-81 has no `!` or `'`, so `AAAHHHH!` and `TRAP DOOR!` end in a full stop and `IT'S` is `ITS`; the floor line is written `FL<>0 AND FL<>6` (same result); `RAND 0` seeds the random numbers; and the ending screens clear the screen first so the 22 rows never fill up.

The C# and Java OOP versions split the same rules into `Explorer` (room and pulse), `Clock` (time), `Nasty` (the shock) and `TowerGame` (the loop). Pass a seed to replay a climb: `11` in C# and `1` in Java reach the treasure (checked with a test player that answers `G` or `R` depending on pulse and nasties).

## Challenges

1. **Expanded Tower** – Add more floors and vary the nasties so different floors have different pulse penalties.
2. **Timed Decision** – Introduce a countdown so hesitating raises the pulse automatically.
3. **Item System** – Allow the player to find potions that reset the pulse or shortcuts between floors.

## Copyright

These programs are adaptations of the original _Usborne Computer Guides_ published in the 1980s. The books are free to download for personal or educational use from [Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Weird Computer Games](./).
