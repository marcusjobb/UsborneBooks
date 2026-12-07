# Jaws

**Book**: _[Weird Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q)_   
**Author**: [Usborne Publishing](https://usborne.com/row/books/computer-and-coding-books)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Mmmmmm... people do taste yummy! But, with **The Hunter** forever on your tail, it's difficult to get close enough to catch them.

You are **J (for Jaws)** and you can move around by pressing the keys **A**, **Z**, **N** and **M**. See how many **P**s (people) you can eat before **H** catches you.

There's a snag (of course): each time you succeed in catching and devouring a delicious human being, you get so excited you can't remember which key does what. The keys are shuffled every time you eat!

## Pseudocode

```plaintext
SET people eaten T = 0, laps G = 0 and the hunter's patience U = 1
SET the keys: A = up, M = right, Z = down, N = left
LOAD the grid (O is a wall) and put Jaws on (2,2)
PLACE a person P and a hunter H on random open squares
REPEAT
    READ a key, if one was pressed
    CALCULATE where that key would take Jaws
    IF that square is not a wall THEN
        MOVE Jaws there
        IF Jaws is on the person THEN
            ADD 1 to T and SUBTRACT 0.03 from U
            SWAP two random keys
            PLACE a new person on a random open square
        END IF
    END IF
    IF Jaws is on the hunter THEN EXIT the loop
    IF RANDOM > U THEN TELEPORT the hunter to a new random open square
    PRINT T on the bottom row and ADD 1 to G
END REPEAT
SET score = INT(10000 * T / G)
PRINT "YOU HAVE BEEN CAUGHT!" and the score
ASK "ANOTHER GO? (Y/N)" and start over on Y
```

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B["T = 0, G = 0, U = 1<br/>Keys: A M Z N = up right down left"]
    B --> C["Draw the grid<br/>Jaws on 2,2"]
    C --> D["Place person P and hunter H<br/>on random open squares"]
    D --> E["Read a key, if any"]
    E --> F{"New square<br/>a wall?"}
    F -->|Yes| J
    F -->|No| G["Move Jaws"]
    G --> H{"Jaws on<br/>the person?"}
    H -->|Yes| I["T + 1, U - 0.03<br/>Swap two keys<br/>New person"]
    H -->|No| J
    I --> J{"Jaws on<br/>the hunter?"}
    J -->|Yes| N["Pause, then print<br/>YOU HAVE BEEN CAUGHT!<br/>and the score"]
    J -->|No| K{"RND > U?"}
    K -->|Yes| L["Teleport the hunter<br/>to a new square"]
    K -->|No| M
    L --> M["Print T, G + 1"]
    M --> E
    N --> O{"Another go?"}
    O -->|Yes| B
    O -->|No| P([End])
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 RAND 0
20 DIM M$(12,16)
30 DIM K$(4)
40 GOSUB 1000
50 LET T=0
60 LET G=0
70 LET U=1
80 LET K$(1)="A"
90 LET K$(2)="M"
100 LET K$(3)="Z"
110 LET K$(4)="N"
120 LET PX=2
130 LET PY=2
140 GOSUB 900
150 GOSUB 600
160 GOSUB 700
200 LET NX=PX
210 LET NY=PY
220 LET I$=INKEY$
230 IF I$=K$(1) THEN LET NY=NY-1
240 IF I$=K$(2) THEN LET NX=NX+1
250 IF I$=K$(3) THEN LET NY=NY+1
260 IF I$=K$(4) THEN LET NX=NX-1
265 IF NX=PX AND NY=PY THEN GOTO 400
270 LET X=NX
280 LET Y=NY
290 GOSUB 800
300 IF F=1 THEN GOTO 400
310 LET X=PX
320 LET Y=PY
330 LET A$=" "
340 GOSUB 950
350 LET X=NX
360 LET Y=NY
370 LET A$="J"
380 GOSUB 950
385 LET PX=NX
390 LET PY=NY
392 IF PX=TX AND PY=TY THEN GOSUB 500
400 IF PX=GX AND PY=GY THEN GOTO 1100
410 IF RND>U THEN GOSUB 550
420 LET X=14
430 LET Y=12
440 LET A$=STR$ T
450 GOSUB 950
460 LET G=G+1
470 GOTO 200
500 LET T=T+1
510 LET U=U-0.03
520 GOSUB 650
530 GOSUB 600
540 RETURN
550 LET X=GX
560 LET Y=GY
570 LET A$=" "
580 GOSUB 950
585 GOSUB 700
590 RETURN
600 GOSUB 850
610 LET TX=X
620 LET TY=Y
630 LET A$="P"
640 GOSUB 950
645 RETURN
650 LET K1=INT (RND*4)+1
660 LET K2=INT (RND*4)+1
670 LET Q$=K$(K1)
680 LET K$(K1)=K$(K2)
690 LET K$(K2)=Q$
695 RETURN
700 GOSUB 850
710 IF X=TX AND Y=TY THEN GOTO 700
720 LET GX=X
730 LET GY=Y
740 LET A$="H"
750 GOSUB 950
760 RETURN
800 LET F=0
810 IF M$(Y,X)<>" " THEN LET F=1
820 RETURN
850 LET X=INT (RND*14)+2
860 LET Y=INT (RND*9)+2
870 GOSUB 800
880 IF F=1 THEN GOTO 850
890 RETURN
900 CLS
910 FOR Y=1 TO 12
920 PRINT AT Y-1,0;M$(Y)
930 NEXT Y
940 RETURN
950 PRINT AT Y-1,X-1;A$
960 RETURN
1000 LET M$(1)="OOOOOOOOOOOOOOOO"
1010 LET M$(2)="O              O"
1020 LET M$(3)="O O OOO OO OOO O"
1030 LET M$(4)="O O O          O"
1040 LET M$(5)="O   O OOOO O O O"
1050 LET M$(6)="OOO O O    O O O"
1060 LET M$(7)="O       OO     O"
1070 LET M$(8)="O O OO O   O O O"
1080 LET M$(9)="O O OO O OOO O O"
1090 LET M$(10)="O              O"
1095 LET M$(11)="OOOOOOOOOOOOOOOO"
1096 LET M$(12)="PEOPLE EATEN:   "
1097 RETURN
1100 PAUSE 100
1110 CLS
1120 PRINT "YOU HAVE BEEN CAUGHT."
1130 LET S=INT (10000*(T/G))
1140 PRINT "YOU SCORED ";S
1150 PRINT
1160 PRINT "ANOTHER GO? (Y/N)"
1170 INPUT A$
1180 IF A$="Y" THEN GOTO 50
1190 STOP
```

</details>

## Modern Implementations

The modern ports keep the book's structure: the same 16 by 12 grid, the same loop, the same teleporting hunter and the same shuffling keys. Like the book they run in real time, one lap per tick (150 ms, or give the number of milliseconds as the last argument). Type a letter and press Enter to push the key. Every letter you type is one key press, so `mmm` then Enter is three steps right, one per lap. The screen is redrawn with ANSI codes in a terminal that understands them.

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Globalization;
using System.Threading;

class Jaws
{
    // The grid from the DATA lines 680-790 (O is a wall, the last row is text)
    static readonly string[] M =
    {
        "OOOOOOOOOOOOOOOO",
        "O              O",
        "O O OOO OO OOO O",
        "O O O          O",
        "O   O OOOO O O O",
        "OOO O O    O O O",
        "O       OO     O",
        "O O OO O   O O O",
        "O O OO O OOO O O",
        "O              O",
        "OOOOOOOOOOOOOOOO",
        "PEOPLE EATEN:   ",
    };
    const int Width = 16;

    static readonly Random rnd = new Random();
    static readonly char[][] screen = new char[12][];
    static readonly string[] K = { "A", "M", "Z", "N" }; // K$ in the book: up, right, down, left
    static int px, py;   // Jaws
    static int tx, ty;   // the person (P)
    static int gx, gy;   // the hunter (H)
    static int t, g;     // people eaten, laps of the main loop
    static double u;     // the hunter's patience, drops 0.03 per meal

    static readonly ConcurrentQueue<string?> lines = new ConcurrentQueue<string?>();
    static readonly Queue<char> pending = new Queue<char>();
    static bool eof;
    static int tick = 150;

    static void Main(string[] args)
    {
        // Try: dotnet run -- 50   (milliseconds per lap, lower is faster)
        if (args.Length > 0 && int.TryParse(args[0], NumberStyles.Integer, CultureInfo.InvariantCulture, out int given) && given > 0)
            tick = given;

        new Thread(ReadKeyboard) { IsBackground = true }.Start();
        Console.Write("\x1b[2J");

        while (true)
        {
            int? score = Play();
            if (score is null) return;

            Console.Write("\x1b[2J\x1b[H");
            Console.WriteLine("YOU HAVE BEEN CAUGHT!");
            Console.WriteLine("YOU SCORED " + score);
            Console.WriteLine();
            Console.WriteLine("ANOTHER GO? (Y/N)");
            if (InputLine() != "Y") return;
            Console.Write("\x1b[2J");
        }
    }

    static void ReadKeyboard()
    {
        string? line;
        while ((line = Console.ReadLine()) is not null) lines.Enqueue(line);
        lines.Enqueue(null);
    }

    // Like INKEY$: one character per lap, or '\0'
    static char InKey()
    {
        while (pending.Count == 0 && !eof && lines.TryDequeue(out string? line))
        {
            if (line is null) eof = true;
            else foreach (char c in line.Trim().ToUpperInvariant()) pending.Enqueue(c);
        }
        return pending.Count > 0 ? pending.Dequeue() : '\0';
    }

    // Like INPUT: waits for a whole line, null when the input has ended
    static string? InputLine()
    {
        Thread.Sleep(300); // a mashed key must not answer the question
        pending.Clear();
        while (lines.TryDequeue(out string? stale)) // whatever was typed while we were busy is dropped
            if (stale is null) eof = true;
        if (eof) return null;
        string? line;
        while (!lines.TryDequeue(out line)) Thread.Sleep(10);
        if (line is null) { eof = true; return null; }
        return line.Trim().ToUpperInvariant();
    }

    static void PrintAt(int x, int y, string text)
    {
        for (int i = 0; i < text.Length; i++)
            if (x - 1 + i < Width) screen[y - 1][x - 1 + i] = text[i];
    }

    static void Show()
    {
        var sb = new System.Text.StringBuilder("\x1b[H");
        foreach (char[] row in screen) sb.Append(row).Append('\n');
        sb.Append("Type letters, press Enter\n");
        Console.Write(sb.ToString());
    }

    static bool IsWall(int x, int y) => M[y - 1][x - 1] != ' '; // line 530

    static (int, int) RandomCell() // line 550
    {
        while (true)
        {
            int x = (int)(rnd.NextDouble() * 14) + 2;
            int y = (int)(rnd.NextDouble() * 9) + 2;
            if (!IsWall(x, y)) return (x, y);
        }
    }

    static void PlacePerson() // line 490
    {
        (tx, ty) = RandomCell();
        PrintAt(tx, ty, "P");
    }

    static void PlaceHunter() // line 440
    {
        (int x, int y) cell;
        do cell = RandomCell(); while (cell == (tx, ty));
        (gx, gy) = cell;
        PrintAt(gx, gy, "H");
    }

    static void ShuffleKeys() // line 390
    {
        int k1 = (int)(rnd.NextDouble() * 4);
        int k2 = (int)(rnd.NextDouble() * 4);
        (K[k1], K[k2]) = (K[k2], K[k1]);
    }

    static void EatPerson() // line 340
    {
        t++;
        u -= 0.03;
        ShuffleKeys();
        PlacePerson();
    }

    // One game. Returns the score, or null if the input has ended.
    static int? Play()
    {
        t = 0; g = 0; u = 1.0;
        K[0] = "A"; K[1] = "M"; K[2] = "Z"; K[3] = "N";
        px = 2; py = 2;
        for (int y = 0; y < 12; y++) screen[y] = M[y].ToCharArray(); // line 600
        PlacePerson();
        PlaceHunter();

        while (true)
        {
            int nx = px, ny = py;
            char c = InKey();
            if (c == '\0' && eof) return null;
            string key = c.ToString();
            if (key == K[0]) ny--;
            if (key == K[1]) nx++;
            if (key == K[2]) ny++;
            if (key == K[3]) nx--;
            if (!IsWall(nx, ny))
            {
                PrintAt(px, py, " ");
                PrintAt(nx, ny, "J");
                px = nx; py = ny;
                if (px == tx && py == ty) EatPerson();
            }
            if (px == gx && py == gy) break;
            if (rnd.NextDouble() > u) // the hunter teleports
            {
                PrintAt(gx, gy, " ");
                PlaceHunter();
            }
            PrintAt(14, 12, t.ToString(CultureInfo.InvariantCulture));
            Show();
            g++;
            Thread.Sleep(tick);
        }
        Show();
        Thread.Sleep(1000);
        return g > 0 ? (int)(10000.0 * t / g) : 0;
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Maze` owns the grid, `Screen` is the page the game draws on, `Controls` knows which key does what, and `Shark`, `Person` and `Hunter` are the three things that move around. `Patience` is the book's `U`, `Pace` is the tick, and `JawsGame` runs the rounds. The keyboard hides behind `IKeyboard`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42 50` to replay game 42 with a tick of 50 ms.

#### Program.cs

```csharp
using System.Globalization;

// Pick a seed to replay the same game, and a tick in milliseconds (lower is faster):
//   dotnet run -- 42 50
var random = args.Length > 0 && int.TryParse(args[0], out int seed) ? new Random(seed) : new Random();

int tick = 150;
if (args.Length > 1 &&
    int.TryParse(args[1], NumberStyles.Integer, CultureInfo.InvariantCulture, out int given) &&
    given > 0)
    tick = given;

var game = new JawsGame(random, new ConsoleKeyboard(), new Pace(tick));
game.Run();
```

#### JawsGame.cs

```csharp
// The game loop: swim, eat, shuffle the keys, and hope the hunter lands somewhere else.
public class JawsGame(Random random, IKeyboard keyboard, Pace pace)
{
    private readonly Maze maze = new();
    private readonly Screen screen = new();
    private readonly Controls controls = new(random);
    private readonly Patience patience = new();
    private readonly Shark shark = new();
    private readonly Person person = new();
    private readonly Hunter hunter = new();

    private int eaten;
    private int laps;

    public void Run()
    {
        screen.ClearTerminal();
        while (true)
        {
            int? score = PlayRound();
            if (score is null) return; // no more input: leave quietly

            screen.ShowGameOver(score.Value);
            if (keyboard.Ask() != "Y") return;
            screen.ClearTerminal();
        }
    }

    // One game. Returns the score, or null if the input has ended.
    private int? PlayRound()
    {
        eaten = 0;
        laps = 0;
        patience.Reset();
        controls.Reset();
        shark.Reset();
        screen.Reset(maze);
        person.Appear(maze, screen, random);
        hunter.Appear(maze, screen, random, person.Position);

        while (true)
        {
            char? key = keyboard.PressedKey();
            if (key is null && keyboard.Closed) return null;

            Position target = shark.Position;
            if (key is char c && controls.DirectionFor(c) is Direction direction)
                target = target.Step(direction);

            if (!maze.IsWall(target)) // a wall just means "stay where you are"
            {
                shark.MoveTo(target, screen);
                if (shark.Position == person.Position) Eat();
            }

            if (shark.Position == hunter.Position) break;

            if (patience.RunsOut(random))
                hunter.Teleport(maze, screen, random, person.Position);

            screen.PrintAt(14, 12, eaten.ToString());
            screen.Show();
            laps++;
            pace.Lap();
        }

        screen.Show();
        pace.Gloat();
        return laps > 0 ? 10000 * eaten / laps : 0;
    }

    // Lines 340-360
    private void Eat()
    {
        eaten++;
        patience.Drop();
        controls.Shuffle();
        person.Appear(maze, screen, random);
    }
}
```

#### Position.cs

```csharp
public readonly record struct Position(int X, int Y)
{
    public Position Step(Direction direction) => direction switch
    {
        Direction.Up => this with { Y = Y - 1 },
        Direction.Right => this with { X = X + 1 },
        Direction.Down => this with { Y = Y + 1 },
        _ => this with { X = X - 1 },
    };
}
```

#### Direction.cs

```csharp
// The order matters: Controls uses it to match the book's keys A, M, Z, N
public enum Direction
{
    Up,
    Right,
    Down,
    Left,
}
```

#### Controls.cs

```csharp
// Which key does what. The book keeps this in K$: A up, M right, Z down, N left.
public class Controls(Random random)
{
    private readonly char[] keys = ['A', 'M', 'Z', 'N'];

    public void Reset() => (keys[0], keys[1], keys[2], keys[3]) = ('A', 'M', 'Z', 'N');

    public Direction? DirectionFor(char key)
    {
        int index = Array.IndexOf(keys, key);
        return index < 0 ? null : (Direction)index;
    }

    // Lines 390-430: two random keys swap places (sometimes the same one, so nothing happens)
    public void Shuffle()
    {
        int first = random.Next(4);
        int second = random.Next(4);
        (keys[first], keys[second]) = (keys[second], keys[first]);
    }
}
```

#### Maze.cs

```csharp
// The grid from the DATA lines 680-790. O is a wall, the last row is text.
public class Maze
{
    public const int Width = 16;
    public const int Rows = 12;

    private static readonly string[] rows =
    [
        "OOOOOOOOOOOOOOOO",
        "O              O",
        "O O OOO OO OOO O",
        "O O O          O",
        "O   O OOOO O O O",
        "OOO O O    O O O",
        "O       OO     O",
        "O O OO O   O O O",
        "O O OO O OOO O O",
        "O              O",
        "OOOOOOOOOOOOOOOO",
        "PEOPLE EATEN:   ",
    ];

    public string Row(int y) => rows[y - 1];

    public bool IsWall(Position p) => rows[p.Y - 1][p.X - 1] != ' ';

    // Lines 550-590: pick cells inside the walls until one is open
    public Position RandomOpenCell(Random random)
    {
        while (true)
        {
            var cell = new Position(random.Next(14) + 2, random.Next(9) + 2);
            if (!IsWall(cell)) return cell;
        }
    }
}
```

#### Screen.cs

```csharp
using System.Text;

// The screen is a copy of the maze. PrintAt draws on it, like TAB in BASIC.
public class Screen
{
    private readonly char[][] cells = new char[Maze.Rows][];

    public void Reset(Maze maze)
    {
        for (int y = 1; y <= Maze.Rows; y++) cells[y - 1] = maze.Row(y).ToCharArray();
    }

    public void PrintAt(Position p, string text) => PrintAt(p.X, p.Y, text);

    public void PrintAt(int x, int y, string text)
    {
        for (int i = 0; i < text.Length; i++)
            if (x - 1 + i < Maze.Width) cells[y - 1][x - 1 + i] = text[i];
    }

    public void ClearTerminal() => Console.Write("\x1b[2J");

    public void Show()
    {
        var frame = new StringBuilder("\x1b[H");
        foreach (char[] row in cells) frame.Append(row).Append('\n');
        frame.Append("Type letters, press Enter\n");
        Console.Write(frame.ToString());
    }

    public void ShowGameOver(int score)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine("YOU HAVE BEEN CAUGHT!");
        Console.WriteLine("YOU SCORED " + score);
        Console.WriteLine();
        Console.WriteLine("ANOTHER GO? (Y/N)");
    }
}
```

#### Shark.cs

```csharp
// J, the player. Starts at (2,2) like line 60.
public class Shark
{
    public Position Position { get; private set; } = new(2, 2);

    public void Reset() => Position = new Position(2, 2);

    public void MoveTo(Position target, Screen screen)
    {
        screen.PrintAt(Position, " ");
        screen.PrintAt(target, "J");
        Position = target;
    }
}
```

#### Person.cs

```csharp
// P, lunch. Nobody checks whether it lands on Jaws or the hunter, just like the book.
public class Person
{
    public Position Position { get; private set; }

    public void Appear(Maze maze, Screen screen, Random random)
    {
        Position = maze.RandomOpenCell(random);
        screen.PrintAt(Position, "P");
    }
}
```

#### Hunter.cs

```csharp
// H. He doesn't chase, he teleports, and only avoids landing on the person.
public class Hunter
{
    public Position Position { get; private set; }

    public void Appear(Maze maze, Screen screen, Random random, Position avoid)
    {
        Position cell;
        do cell = maze.RandomOpenCell(random); while (cell == avoid);
        Position = cell;
        screen.PrintAt(Position, "H");
    }

    public void Teleport(Maze maze, Screen screen, Random random, Position avoid)
    {
        screen.PrintAt(Position, " ");
        Appear(maze, screen, random, avoid);
    }
}
```

#### Patience.cs

```csharp
// The book calls this U. It starts at 1 and every meal takes 0.03 off,
// so each lap the hunter's chance to teleport grows by three percentage points per meal.
public class Patience
{
    private double value = 1.0;

    public void Reset() => value = 1.0;

    public void Drop() => value -= 0.03;

    public bool RunsOut(Random random) => random.NextDouble() > value;
}
```

#### Pace.cs

```csharp
// How long things take. One lap of the main loop is one tick.
public class Pace(int tickMilliseconds)
{
    public void Lap() => Thread.Sleep(tickMilliseconds);

    // The pause after you are caught (line 280)
    public void Gloat() => Thread.Sleep(1000);
}
```

#### IKeyboard.cs

```csharp
// What the game needs from the player. Where it comes from
// (keyboard, test, a very hungry shark) is somebody else's problem.
public interface IKeyboard
{
    // One key per call, like INKEY$. Null if nothing was pressed.
    char? PressedKey();

    // True once there will be no more input.
    bool Closed { get; }

    // Waits for the answer to a question. Null when there is no more input.
    string? Ask();
}
```

#### ConsoleKeyboard.cs

```csharp
using System.Collections.Concurrent;

public class ConsoleKeyboard : IKeyboard
{
    private readonly ConcurrentQueue<string?> lines = new(); // null marks the end of the input
    private readonly Queue<char> pending = new();
    private bool closed;

    public ConsoleKeyboard()
    {
        new Thread(ReadLines) { IsBackground = true }.Start();
    }

    public bool Closed => closed && pending.Count == 0;

    public char? PressedKey()
    {
        while (pending.Count == 0 && !closed && lines.TryDequeue(out string? line))
        {
            if (line is null) closed = true;
            else foreach (char c in line.Trim().ToUpperInvariant()) pending.Enqueue(c);
        }
        return pending.Count > 0 ? pending.Dequeue() : null;
    }

    public string? Ask()
    {
        Thread.Sleep(300); // a mashed key must not answer the question
        pending.Clear();
        while (lines.TryDequeue(out string? stale)) // whatever was typed meanwhile is dropped
            if (stale is null) closed = true;
        if (closed) return null;

        string? line;
        while (!lines.TryDequeue(out line)) Thread.Sleep(10);
        if (line is null) { closed = true; return null; }
        return line.Trim().ToUpperInvariant();
    }

    // The keyboard is read on its own thread, so the game never has to wait for it
    private void ReadLines()
    {
        string? line;
        while ((line = Console.ReadLine()) is not null) lines.Enqueue(line);
        lines.Enqueue(null);
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import queue
import random
import sys
import threading
import time

# The grid from the DATA lines 680-790 (O is a wall, the last row is text)
M = [
    "OOOOOOOOOOOOOOOO",
    "O              O",
    "O O OOO OO OOO O",
    "O O O          O",
    "O   O OOOO O O O",
    "OOO O O    O O O",
    "O       OO     O",
    "O O OO O   O O O",
    "O O OO O OOO O O",
    "O              O",
    "OOOOOOOOOOOOOOOO",
    "PEOPLE EATEN:   ",
]
WIDTH = 16

# The screen starts as a copy of the grid; print_at draws on it (like TAB in BASIC)
screen = [list(row) for row in M]

K = ["A", "M", "Z", "N"]          # K$ in the book: up, right, down, left
px, py = 2, 2                     # Jaws
tx, ty = 0, 0                     # the person (P)
gx, gy = 0, 0                     # the hunter (H)
t = 0                             # people eaten
g = 0                             # laps of the main loop
u = 1.0                           # the hunter's patience, drops 0.03 per meal

lines = queue.Queue()             # lines from the keyboard, None = end of input
pending = []                      # characters waiting to become a key press
eof = False
tick = 0.15


def read_keyboard():
    for line in sys.stdin:
        lines.put(line)
    lines.put(None)


def inkey():
    """Like INKEY$: one character per lap, or an empty string."""
    global eof
    while not pending and not eof:
        try:
            line = lines.get_nowait()
        except queue.Empty:
            break
        if line is None:
            eof = True
        else:
            pending.extend(line.strip().upper())
    return pending.pop(0) if pending else ""


def input_line():
    """Like INPUT: waits for a whole line, None when the input has ended."""
    global eof
    time.sleep(0.3)                   # a mashed key must not answer the question
    pending.clear()
    while not lines.empty():          # whatever was typed while we were busy is dropped
        if lines.get() is None:
            eof = True
    if eof:
        return None
    line = lines.get()
    if line is None:
        eof = True
        return None
    return line.strip().upper()


def print_at(x, y, text):
    for i, ch in enumerate(text):
        if x - 1 + i < WIDTH:
            screen[y - 1][x - 1 + i] = ch


def show():
    sys.stdout.write("\x1b[H" + "\n".join("".join(r) for r in screen))
    sys.stdout.write("\nType letters, press Enter\n")
    sys.stdout.flush()


def is_wall(x, y):                # rad 530
    return M[y - 1][x - 1] != " "


def random_cell():                # rad 550
    while True:
        x = int(random.random() * 14) + 2
        y = int(random.random() * 9) + 2
        if not is_wall(x, y):
            return x, y


def place_person():               # rad 490
    global tx, ty
    tx, ty = random_cell()
    print_at(tx, ty, "P")


def place_hunter():               # rad 440
    global gx, gy
    while True:
        x, y = random_cell()
        if (x, y) != (tx, ty):
            break
    gx, gy = x, y
    print_at(gx, gy, "H")


def shuffle_keys():               # rad 390
    k1 = int(random.random() * 4)
    k2 = int(random.random() * 4)
    K[k1], K[k2] = K[k2], K[k1]


def eat_person():                 # rad 340
    global t, u
    t += 1
    u -= 0.03
    shuffle_keys()
    place_person()


def draw_maze():                  # rad 600
    for y in range(12):
        screen[y] = list(M[y])


def play():
    """One game. Returns the score, or None if the input has ended."""
    global px, py, t, g, u, K, gx, gy
    t = 0
    g = 0
    u = 1.0
    K = ["A", "M", "Z", "N"]
    px, py = 2, 2
    draw_maze()
    place_person()
    place_hunter()
    while True:
        nx, ny = px, py
        key = inkey()
        if key == "" and eof:
            return None
        if key == K[0]:
            ny -= 1
        if key == K[1]:
            nx += 1
        if key == K[2]:
            ny += 1
        if key == K[3]:
            nx -= 1
        if not is_wall(nx, ny):
            print_at(px, py, " ")
            print_at(nx, ny, "J")
            px, py = nx, ny
            if (px, py) == (tx, ty):
                eat_person()
        if (px, py) == (gx, gy):
            break
        if random.random() > u:   # the hunter teleports
            print_at(gx, gy, " ")
            place_hunter()
        print_at(14, 12, str(t))
        show()
        g += 1
        time.sleep(tick)
    show()
    time.sleep(1)
    return int(10000 * (t / g)) if g > 0 else 0


def main():
    global tick
    if len(sys.argv) > 1 and sys.argv[1].isdigit() and int(sys.argv[1]) > 0:
        tick = int(sys.argv[1]) / 1000
    threading.Thread(target=read_keyboard, daemon=True).start()
    sys.stdout.write("\x1b[2J")
    while True:
        score = play()
        if score is None:
            return
        sys.stdout.write("\x1b[2J\x1b[H")
        print("YOU HAVE BEEN CAUGHT!")
        print(f"YOU SCORED {score}")
        print()
        print("ANOTHER GO? (Y/N)")
        sys.stdout.flush()
        answer = input_line()
        if answer != "Y":
            return
        sys.stdout.write("\x1b[2J")


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Locale;
import java.util.Random;
import java.util.concurrent.LinkedBlockingQueue;

public class Jaws {
    // The grid from the DATA lines 680-790 (O is a wall, the last row is text)
    static final String[] M = {
        "OOOOOOOOOOOOOOOO",
        "O              O",
        "O O OOO OO OOO O",
        "O O O          O",
        "O   O OOOO O O O",
        "OOO O O    O O O",
        "O       OO     O",
        "O O OO O   O O O",
        "O O OO O OOO O O",
        "O              O",
        "OOOOOOOOOOOOOOOO",
        "PEOPLE EATEN:   ",
    };
    static final int WIDTH = 16;
    static final String END = new String("end of input"); // marks the end of the keyboard

    static final Random rnd = new Random();
    static final char[][] screen = new char[12][];
    static final String[] K = {"A", "M", "Z", "N"}; // K$ in the book: up, right, down, left
    static int px, py;   // Jaws
    static int tx, ty;   // the person (P)
    static int gx, gy;   // the hunter (H)
    static int t, g;     // people eaten, laps of the main loop
    static double u;     // the hunter's patience, drops 0.03 per meal

    static final LinkedBlockingQueue<String> lines = new LinkedBlockingQueue<>();
    static final Deque<Character> pending = new ArrayDeque<>();
    static boolean eof;
    static int tick = 150;

    public static void main(String[] args) throws InterruptedException {
        // Try: java Jaws 50   (milliseconds per lap, lower is faster)
        if (args.length > 0) {
            try {
                int given = Integer.parseInt(args[0]);
                if (given > 0) tick = given;
            } catch (NumberFormatException ignored) {
                // Keep the default speed
            }
        }

        Thread reader = new Thread(Jaws::readKeyboard);
        reader.setDaemon(true);
        reader.start();
        System.out.print("\u001b[2J");

        while (true) {
            int score = play();
            if (score < 0) return;

            System.out.print("\u001b[2J\u001b[H");
            System.out.println("YOU HAVE BEEN CAUGHT!");
            System.out.println("YOU SCORED " + score);
            System.out.println();
            System.out.println("ANOTHER GO? (Y/N)");
            System.out.flush();
            if (!"Y".equals(inputLine())) return;
            System.out.print("\u001b[2J");
        }
    }

    static void readKeyboard() {
        try (BufferedReader in = new BufferedReader(new InputStreamReader(System.in))) {
            String line;
            while ((line = in.readLine()) != null) lines.add(line);
        } catch (IOException ignored) {
            // Treat a broken keyboard like the end of the input
        }
        lines.add(END);
    }

    // Like INKEY$: one character per lap, or 0
    static char inKey() {
        while (pending.isEmpty() && !eof) {
            String line = lines.poll();
            if (line == null) break;
            if (line == END) eof = true;
            else for (char c : line.trim().toUpperCase(Locale.ROOT).toCharArray()) pending.add(c);
        }
        return pending.isEmpty() ? 0 : pending.poll();
    }

    // Like INPUT: waits for a whole line, null when the input has ended
    static String inputLine() throws InterruptedException {
        Thread.sleep(300); // a mashed key must not answer the question
        pending.clear();
        String stale;
        while ((stale = lines.poll()) != null) // whatever was typed while we were busy is dropped
            if (stale == END) eof = true;
        if (eof) return null;
        String line = lines.take();
        if (line == END) { eof = true; return null; }
        return line.trim().toUpperCase(Locale.ROOT);
    }

    static void printAt(int x, int y, String text) {
        for (int i = 0; i < text.length(); i++)
            if (x - 1 + i < WIDTH) screen[y - 1][x - 1 + i] = text.charAt(i);
    }

    static void show() {
        StringBuilder sb = new StringBuilder("\u001b[H");
        for (char[] row : screen) sb.append(row).append('\n');
        sb.append("Type letters, press Enter\n");
        System.out.print(sb);
        System.out.flush();
    }

    static boolean isWall(int x, int y) { // line 530
        return M[y - 1].charAt(x - 1) != ' ';
    }

    static int[] randomCell() { // line 550
        while (true) {
            int x = (int) (rnd.nextDouble() * 14) + 2;
            int y = (int) (rnd.nextDouble() * 9) + 2;
            if (!isWall(x, y)) return new int[] {x, y};
        }
    }

    static void placePerson() { // line 490
        int[] cell = randomCell();
        tx = cell[0]; ty = cell[1];
        printAt(tx, ty, "P");
    }

    static void placeHunter() { // line 440
        int[] cell;
        do cell = randomCell(); while (cell[0] == tx && cell[1] == ty);
        gx = cell[0]; gy = cell[1];
        printAt(gx, gy, "H");
    }

    static void shuffleKeys() { // line 390
        int k1 = (int) (rnd.nextDouble() * 4);
        int k2 = (int) (rnd.nextDouble() * 4);
        String swap = K[k1]; K[k1] = K[k2]; K[k2] = swap;
    }

    static void eatPerson() { // line 340
        t++;
        u -= 0.03;
        shuffleKeys();
        placePerson();
    }

    // One game. Returns the score, or -1 if the input has ended.
    static int play() throws InterruptedException {
        t = 0; g = 0; u = 1.0;
        K[0] = "A"; K[1] = "M"; K[2] = "Z"; K[3] = "N";
        px = 2; py = 2;
        for (int y = 0; y < 12; y++) screen[y] = M[y].toCharArray(); // line 600
        placePerson();
        placeHunter();

        while (true) {
            int nx = px, ny = py;
            char c = inKey();
            if (c == 0 && eof) return -1;
            String key = String.valueOf(c);
            if (key.equals(K[0])) ny--;
            if (key.equals(K[1])) nx++;
            if (key.equals(K[2])) ny++;
            if (key.equals(K[3])) nx--;
            if (!isWall(nx, ny)) {
                printAt(px, py, " ");
                printAt(nx, ny, "J");
                px = nx; py = ny;
                if (px == tx && py == ty) eatPerson();
            }
            if (px == gx && py == gy) break;
            if (rnd.nextDouble() > u) { // the hunter teleports
                printAt(gx, gy, " ");
                placeHunter();
            }
            printAt(14, 12, String.valueOf(t));
            show();
            g++;
            Thread.sleep(tick);
        }
        show();
        Thread.sleep(1000);
        return g > 0 ? (int) (10000.0 * t / g) : 0;
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Maze` owns the grid, `Screen` is the page the game draws on, `Controls` knows which key does what, and `Shark`, `Person` and `Hunter` are the three things that move around. `Patience` is the book's `U`, `Pace` is the tick, and `JawsGame` runs the rounds. The keyboard hides behind `Keyboard`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `java Main`, or `java Main 42 50` to replay game 42 with a tick of 50 ms.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same game, and a tick in milliseconds (lower is faster):
    //   java Main 42 50
    public static void main(String[] args) {
        Random random = new Random();
        if (args.length > 0) {
            try {
                random = new Random(Long.parseLong(args[0]));
            } catch (NumberFormatException ignored) {
                // Not a seed, so keep a random game
            }
        }

        int tick = 150;
        if (args.length > 1) {
            try {
                int given = Integer.parseInt(args[1]);
                if (given > 0) tick = given;
            } catch (NumberFormatException ignored) {
                // Keep the default speed
            }
        }

        new JawsGame(random, new ConsoleKeyboard(), new Pace(tick)).run();
    }
}
```

#### JawsGame.java

```java
import java.util.Random;

// The game loop: swim, eat, shuffle the keys, and hope the hunter lands somewhere else.
public class JawsGame {
    private final Random random;
    private final Keyboard keyboard;
    private final Pace pace;

    private final Maze maze = new Maze();
    private final Screen screen = new Screen();
    private final Controls controls;
    private final Patience patience = new Patience();
    private final Shark shark = new Shark();
    private final Person person = new Person();
    private final Hunter hunter = new Hunter();

    private int eaten;
    private int laps;

    public JawsGame(Random random, Keyboard keyboard, Pace pace) {
        this.random = random;
        this.keyboard = keyboard;
        this.pace = pace;
        this.controls = new Controls(random);
    }

    public void run() {
        screen.clearTerminal();
        while (true) {
            int score = playRound();
            if (score < 0) return; // no more input: leave quietly

            screen.showGameOver(score);
            if (!"Y".equals(keyboard.ask())) return;
            screen.clearTerminal();
        }
    }

    // One game. Returns the score, or -1 if the input has ended.
    private int playRound() {
        eaten = 0;
        laps = 0;
        patience.reset();
        controls.reset();
        shark.reset();
        screen.reset(maze);
        person.appear(maze, screen, random);
        hunter.appear(maze, screen, random, person.position());

        while (true) {
            Character key = keyboard.pressedKey();
            if (key == null && keyboard.isClosed()) return -1;

            Position target = shark.position();
            if (key != null) {
                Direction direction = controls.directionFor(key);
                if (direction != null) target = target.step(direction);
            }

            if (!maze.isWall(target)) { // a wall just means "stay where you are"
                shark.moveTo(target, screen);
                if (shark.position().equals(person.position())) eat();
            }

            if (shark.position().equals(hunter.position())) break;

            if (patience.runsOut(random)) {
                hunter.teleport(maze, screen, random, person.position());
            }

            screen.printAt(14, 12, String.valueOf(eaten));
            screen.show();
            laps++;
            pace.lap();
        }

        screen.show();
        pace.gloat();
        return laps > 0 ? 10000 * eaten / laps : 0;
    }

    // Lines 340-360
    private void eat() {
        eaten++;
        patience.drop();
        controls.shuffle();
        person.appear(maze, screen, random);
    }
}
```

#### Position.java

```java
public record Position(int x, int y) {
    public Position step(Direction direction) {
        return switch (direction) {
            case UP -> new Position(x, y - 1);
            case RIGHT -> new Position(x + 1, y);
            case DOWN -> new Position(x, y + 1);
            case LEFT -> new Position(x - 1, y);
        };
    }
}
```

#### Direction.java

```java
// The order matters: Controls uses it to match the book's keys A, M, Z, N
public enum Direction {
    UP, RIGHT, DOWN, LEFT
}
```

#### Controls.java

```java
import java.util.Random;

// Which key does what. The book keeps this in K$: A up, M right, Z down, N left.
public class Controls {
    private final Random random;
    private final char[] keys = {'A', 'M', 'Z', 'N'};

    public Controls(Random random) {
        this.random = random;
    }

    public void reset() {
        keys[0] = 'A';
        keys[1] = 'M';
        keys[2] = 'Z';
        keys[3] = 'N';
    }

    public Direction directionFor(char key) {
        for (int i = 0; i < keys.length; i++) {
            if (keys[i] == key) return Direction.values()[i];
        }
        return null;
    }

    // Lines 390-430: two random keys swap places (sometimes the same one, so nothing happens)
    public void shuffle() {
        int first = random.nextInt(4);
        int second = random.nextInt(4);
        char swap = keys[first];
        keys[first] = keys[second];
        keys[second] = swap;
    }
}
```

#### Maze.java

```java
import java.util.Random;

// The grid from the DATA lines 680-790. O is a wall, the last row is text.
public class Maze {
    public static final int WIDTH = 16;
    public static final int ROWS = 12;

    private static final String[] GRID = {
        "OOOOOOOOOOOOOOOO",
        "O              O",
        "O O OOO OO OOO O",
        "O O O          O",
        "O   O OOOO O O O",
        "OOO O O    O O O",
        "O       OO     O",
        "O O OO O   O O O",
        "O O OO O OOO O O",
        "O              O",
        "OOOOOOOOOOOOOOOO",
        "PEOPLE EATEN:   ",
    };

    public String row(int y) {
        return GRID[y - 1];
    }

    public boolean isWall(Position p) {
        return GRID[p.y() - 1].charAt(p.x() - 1) != ' ';
    }

    // Lines 550-590: pick cells inside the walls until one is open
    public Position randomOpenCell(Random random) {
        while (true) {
            Position cell = new Position(random.nextInt(14) + 2, random.nextInt(9) + 2);
            if (!isWall(cell)) return cell;
        }
    }
}
```

#### Screen.java

```java
// The screen is a copy of the maze. printAt draws on it, like TAB in BASIC.
public class Screen {
    private final char[][] cells = new char[Maze.ROWS][];

    public void reset(Maze maze) {
        for (int y = 1; y <= Maze.ROWS; y++) cells[y - 1] = maze.row(y).toCharArray();
    }

    public void printAt(Position p, String text) {
        printAt(p.x(), p.y(), text);
    }

    public void printAt(int x, int y, String text) {
        for (int i = 0; i < text.length(); i++) {
            if (x - 1 + i < Maze.WIDTH) cells[y - 1][x - 1 + i] = text.charAt(i);
        }
    }

    public void clearTerminal() {
        System.out.print("\u001b[2J");
    }

    public void show() {
        StringBuilder frame = new StringBuilder("\u001b[H");
        for (char[] row : cells) frame.append(row).append('\n');
        frame.append("Type letters, press Enter\n");
        System.out.print(frame);
        System.out.flush();
    }

    public void showGameOver(int score) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println("YOU HAVE BEEN CAUGHT!");
        System.out.println("YOU SCORED " + score);
        System.out.println();
        System.out.println("ANOTHER GO? (Y/N)");
        System.out.flush();
    }
}
```

#### Shark.java

```java
// J, the player. Starts at (2,2) like line 60.
public class Shark {
    private Position position = new Position(2, 2);

    public Position position() {
        return position;
    }

    public void reset() {
        position = new Position(2, 2);
    }

    public void moveTo(Position target, Screen screen) {
        screen.printAt(position, " ");
        screen.printAt(target, "J");
        position = target;
    }
}
```

#### Person.java

```java
import java.util.Random;

// P, lunch. Nobody checks whether it lands on Jaws or the hunter, just like the book.
public class Person {
    private Position position;

    public Position position() {
        return position;
    }

    public void appear(Maze maze, Screen screen, Random random) {
        position = maze.randomOpenCell(random);
        screen.printAt(position, "P");
    }
}
```

#### Hunter.java

```java
import java.util.Random;

// H. He doesn't chase, he teleports, and only avoids landing on the person.
public class Hunter {
    private Position position;

    public Position position() {
        return position;
    }

    public void appear(Maze maze, Screen screen, Random random, Position avoid) {
        Position cell;
        do {
            cell = maze.randomOpenCell(random);
        } while (cell.equals(avoid));
        position = cell;
        screen.printAt(position, "H");
    }

    public void teleport(Maze maze, Screen screen, Random random, Position avoid) {
        screen.printAt(position, " ");
        appear(maze, screen, random, avoid);
    }
}
```

#### Patience.java

```java
import java.util.Random;

// The book calls this U. It starts at 1 and every meal takes 0.03 off,
// so each lap the hunter's chance to teleport grows by three percentage points per meal.
public class Patience {
    private double value = 1.0;

    public void reset() {
        value = 1.0;
    }

    public void drop() {
        value -= 0.03;
    }

    public boolean runsOut(Random random) {
        return random.nextDouble() > value;
    }
}
```

#### Pace.java

```java
// How long things take. One lap of the main loop is one tick.
public class Pace {
    private final int tickMilliseconds;

    public Pace(int tickMilliseconds) {
        this.tickMilliseconds = tickMilliseconds;
    }

    public void lap() {
        sleep(tickMilliseconds);
    }

    // The pause after you are caught (line 280)
    public void gloat() {
        sleep(1000);
    }

    private static void sleep(long milliseconds) {
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

#### Keyboard.java

```java
// What the game needs from the player. Where it comes from
// (keyboard, test, a very hungry shark) is somebody else's problem.
public interface Keyboard {
    // One key per call, like INKEY$. Null if nothing was pressed.
    Character pressedKey();

    // True once there will be no more input.
    boolean isClosed();

    // Waits for the answer to a question. Null when there is no more input.
    String ask();
}
```

#### ConsoleKeyboard.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayDeque;
import java.util.Locale;
import java.util.Queue;
import java.util.concurrent.LinkedBlockingQueue;

public class ConsoleKeyboard implements Keyboard {
    private static final String END = new String("end of input"); // marks the end of the keyboard

    private final LinkedBlockingQueue<String> lines = new LinkedBlockingQueue<>();
    private final Queue<Character> pending = new ArrayDeque<>();
    private boolean closed;

    public ConsoleKeyboard() {
        Thread reader = new Thread(this::readLines);
        reader.setDaemon(true);
        reader.start();
    }

    @Override
    public boolean isClosed() {
        return closed && pending.isEmpty();
    }

    @Override
    public Character pressedKey() {
        while (pending.isEmpty() && !closed) {
            String line = lines.poll();
            if (line == null) break;
            if (line == END) closed = true;
            else for (char c : line.trim().toUpperCase(Locale.ROOT).toCharArray()) pending.add(c);
        }
        return pending.poll();
    }

    @Override
    public String ask() {
        pause(300); // a mashed key must not answer the question
        pending.clear();
        String stale;
        while ((stale = lines.poll()) != null) { // whatever was typed meanwhile is dropped
            if (stale == END) closed = true;
        }
        if (closed) return null;

        String line = take();
        if (line == END) {
            closed = true;
            return null;
        }
        return line.trim().toUpperCase(Locale.ROOT);
    }

    // The keyboard is read on its own thread, so the game never has to wait for it
    private void readLines() {
        try (BufferedReader in = new BufferedReader(new InputStreamReader(System.in))) {
            String line;
            while ((line = in.readLine()) != null) lines.add(line);
        } catch (IOException ignored) {
            // Treat a broken keyboard like the end of the input
        }
        lines.add(END);
    }

    private String take() {
        try {
            return lines.take();
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return END;
        }
    }

    private static void pause(long milliseconds) {
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <cstdlib>
#include <chrono>
#include <cctype>
#include <deque>
#include <iostream>
#include <mutex>
#include <optional>
#include <random>
#include <string>
#include <thread>
#include <tuple>
#include <utility>

// The grid from the DATA lines 680-790 (O is a wall, the last row is text)
const std::string M[12] = {
    "OOOOOOOOOOOOOOOO",
    "O              O",
    "O O OOO OO OOO O",
    "O O O          O",
    "O   O OOOO O O O",
    "OOO O O    O O O",
    "O       OO     O",
    "O O OO O   O O O",
    "O O OO O OOO O O",
    "O              O",
    "OOOOOOOOOOOOOOOO",
    "PEOPLE EATEN:   ",
};
const int WIDTH = 16;

std::mt19937 rng{std::random_device{}()};
std::string screen_[12];
char K[4] = {'A', 'M', 'Z', 'N'}; // K$ in the book: up, right, down, left
int px, py;  // Jaws
int tx, ty;  // the person (P)
int gx, gy;  // the hunter (H)
int t, g;    // people eaten, laps of the main loop
double u;    // the hunter's patience, drops 0.03 per meal
int tick = 150;

// The keyboard is read on its own thread: nullopt marks the end of the input
std::mutex lock_;
std::deque<std::optional<std::string>> lines;
std::deque<char> pending;
bool eof = false;

// The keyboard thread may still be waiting inside getline, and a normal exit
// would wait for it. So we flush and leave without the usual clean-up.
[[noreturn]] void quit() {
    std::cout << std::flush;
    std::_Exit(0);
}

double rnd01() { return std::uniform_real_distribution<double>(0.0, 1.0)(rng); }

void readKeyboard() {
    std::string line;
    while (std::getline(std::cin, line)) {
        std::lock_guard<std::mutex> guard(lock_);
        lines.push_back(line);
    }
    std::lock_guard<std::mutex> guard(lock_);
    lines.push_back(std::nullopt);
}

std::string clean(const std::string& line) {
    std::string out;
    for (char c : line)
        if (!std::isspace(static_cast<unsigned char>(c)))
            out += static_cast<char>(std::toupper(static_cast<unsigned char>(c)));
    return out;
}

// Like INKEY$: one character per lap, or 0
char inKey() {
    std::lock_guard<std::mutex> guard(lock_);
    while (pending.empty() && !eof && !lines.empty()) {
        auto line = lines.front();
        lines.pop_front();
        if (!line) eof = true;
        else for (char c : clean(*line)) pending.push_back(c);
    }
    if (pending.empty()) return 0;
    char c = pending.front();
    pending.pop_front();
    return c;
}

// Like INPUT: waits for a whole line, "" when the input has ended
std::string inputLine() {
    std::this_thread::sleep_for(std::chrono::milliseconds(300)); // a mashed key must not answer the question
    {
        std::lock_guard<std::mutex> guard(lock_);
        pending.clear();
        while (!lines.empty()) { // whatever was typed while we were busy is dropped
            if (!lines.front()) eof = true;
            lines.pop_front();
        }
        if (eof) return "";
    }
    while (true) {
        {
            std::lock_guard<std::mutex> guard(lock_);
            if (!lines.empty()) {
                auto line = lines.front();
                lines.pop_front();
                if (!line) { eof = true; return ""; }
                std::string answer = clean(*line);
                return answer.empty() ? "?" : answer;
            }
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
}

void printAt(int x, int y, const std::string& text) {
    for (size_t i = 0; i < text.size(); ++i)
        if (x - 1 + static_cast<int>(i) < WIDTH) screen_[y - 1][x - 1 + i] = text[i];
}

void show() {
    std::string out = "\x1b[H";
    for (const auto& row : screen_) out += row + "\n";
    out += "Type letters, press Enter\n";
    std::cout << out << std::flush;
}

bool isWall(int x, int y) { return M[y - 1][x - 1] != ' '; } // line 530

std::pair<int, int> randomCell() { // line 550
    while (true) {
        int x = static_cast<int>(rnd01() * 14) + 2;
        int y = static_cast<int>(rnd01() * 9) + 2;
        if (!isWall(x, y)) return {x, y};
    }
}

void placePerson() { // line 490
    std::tie(tx, ty) = randomCell();
    printAt(tx, ty, "P");
}

void placeHunter() { // line 440
    std::pair<int, int> cell;
    do cell = randomCell(); while (cell.first == tx && cell.second == ty);
    gx = cell.first;
    gy = cell.second;
    printAt(gx, gy, "H");
}

void shuffleKeys() { // line 390
    int k1 = static_cast<int>(rnd01() * 4);
    int k2 = static_cast<int>(rnd01() * 4);
    std::swap(K[k1], K[k2]);
}

void eatPerson() { // line 340
    ++t;
    u -= 0.03;
    shuffleKeys();
    placePerson();
}

// One game. Returns the score, or -1 if the input has ended.
int play() {
    t = 0; g = 0; u = 1.0;
    K[0] = 'A'; K[1] = 'M'; K[2] = 'Z'; K[3] = 'N';
    px = 2; py = 2;
    for (int y = 0; y < 12; ++y) screen_[y] = M[y]; // line 600
    placePerson();
    placeHunter();

    while (true) {
        int nx = px, ny = py;
        char key = inKey();
        if (key == 0 && eof) return -1;
        if (key == K[0]) --ny;
        if (key == K[1]) ++nx;
        if (key == K[2]) ++ny;
        if (key == K[3]) --nx;
        if (!isWall(nx, ny)) {
            printAt(px, py, " ");
            printAt(nx, ny, "J");
            px = nx; py = ny;
            if (px == tx && py == ty) eatPerson();
        }
        if (px == gx && py == gy) break;
        if (rnd01() > u) { // the hunter teleports
            printAt(gx, gy, " ");
            placeHunter();
        }
        printAt(14, 12, std::to_string(t));
        show();
        ++g;
        std::this_thread::sleep_for(std::chrono::milliseconds(tick));
    }
    show();
    std::this_thread::sleep_for(std::chrono::seconds(1));
    return g > 0 ? static_cast<int>(10000.0 * t / g) : 0;
}

int main(int argc, char* argv[]) {
    // Try: ./jaws 50   (milliseconds per lap, lower is faster)
    if (argc > 1) {
        try {
            int given = std::stoi(argv[1]);
            if (given > 0) tick = given;
        } catch (const std::exception&) {
            // Keep the default speed
        }
    }

    std::thread(readKeyboard).detach();
    std::cout << "\x1b[2J";

    while (true) {
        int score = play();
        if (score < 0) quit();

        std::cout << "\x1b[2J\x1b[H"
                  << "YOU HAVE BEEN CAUGHT!\n"
                  << "YOU SCORED " << score << "\n\n"
                  << "ANOTHER GO? (Y/N)" << std::endl;
        if (inputLine() != "Y") quit();
        std::cout << "\x1b[2J";
    }
}
```

</details>

## Explanation

The grid is 16 squares wide and 12 rows high. The first 11 rows are the sea and the last row is the text `PEOPLE EATEN:`, with the number printed at column 14. Walls are the letter `O`, and the `DATA` lines are the only place you need to change if you want another grid.

Every lap of the main loop (lines 90 to 270) does the same things in the same order. Lines 100 to 140 turn the key into a new position, line 150 checks it against the walls, and lines 170 to 210 move Jaws. Line 220 checks for lunch and line 230 for the hunter. Line 240 is the interesting one: the hunter does not chase Jaws, **he teleports**. Each lap he jumps to a random open square if `RND(1)` is bigger than `U`. `U` starts at 1, so he stays put until you have eaten your first person. Every meal takes 0.03 off `U`, which means three more percentage points of teleport chance per lap for each person you eat. That is how the game gets harder, and why the hunter lands on Jaws more often the better you are doing.

`G` counts laps, not steps, because a lap is a lap even when you press nothing. The score on line 300 is `INT(10000*(T/G))`: many people in few laps gives a high score. If the hunter happens to teleport onto Jaws in the very first lap then `G` is still 0 and the BASIC listing divides by zero. The ports guard against that and give the score 0.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC for a real ZX-81, and was run on the real ZX-81 ROM in the ZEsarUX emulator. The line numbers in this text refer to the book's listing, not to the ZX-81 one. The real changes: one statement per line (no `:`); `DATA`/`READ` became twelve `LET M$(n)=...` lines into the string array `M$`, and `MID$(M$(Y),X,1)` became `M$(Y,X)`; `TAB(X,Y)` became `PRINT AT Y-1,X-1;`; `RND(1)` became `RND`; the `FOR ... NEXT` delay became `PAUSE 100`; the ZX-81 has no `!`, so "CAUGHT!" ends with a full stop; and `RAND 0` seeds the random numbers. One small addition: a lap in which no move happens skips the redraw (line 265), because on a ZX-81 the erase-and-redraw of Jaws on every lap makes him flicker visibly.

Some quirks of the original are kept on purpose: a new person can appear right on top of Jaws (you eat it next lap), the hunter can land on a person and hide it, and if you walk into a wall nothing is redrawn that lap. Lines 390 to 430 pick two random keys and swap them, and sometimes it is the same key twice, so nothing changes.

In the ports, `ConsoleKeyboard` (or the same idea in the straight versions) reads the keyboard on its own thread, so the game keeps its rhythm even if you sit still. A short pause before "ANOTHER GO?" throws away whatever you typed while the hunter was celebrating, so that a mashed key can't answer for you.

## Challenges

1. **A busier hunter**: The book dares you to make the hunter move more often. Change the `0.03` on line 340, or start with a `U` below 1 on line 30.
2. **A new sea**: Draw a new grid on squared paper and copy it into the `DATA` lines, using `O` for walls and spaces for passages. Remember that lines 550 and 560 pick random squares in columns 2 to 15 and rows 2 to 10, so keep the sea inside those.
3. **A hunter who really hunts**: Replace the teleport with one step towards Jaws each lap, and see how much `U` has to matter then.

## Copyright

These programs are adaptations of the original _Usborne Computer Guides_ published in the 1980s. The books are free to download for personal or educational use from [Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Weird Computer Games](./).
