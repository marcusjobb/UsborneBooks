# Ghost Maze

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

It’s a **creepy maze** — a place of identical dark corridors that all look the same.
You can only see **straight ahead**, and the walls seem to shift when you turn.
Some say the maze is haunted, others say it’s alive…

You must find the **cross-shaped exit** to escape.
Your position is marked as **Y**, walls are **#**, and ghosts appear as **G**.
If you get too close to a ghost, it will teleport you somewhere random — disoriented and lost!

Move forward, turn left or right, and watch the corridors ahead.
Can you find the exit before the ghosts close in?

---

## Controls

- **X** → Move forward
- **M** → Turn right (through 90°)
- **N** → Turn left (through 90°)

Type the key and press Enter. Turning doesn't move you, it just shows you another view.
You see four squares ahead of you, and one square to each side of them.

---

## Pseudocode

```plaintext
SET maze E(1-70) from 7 rows of 10 squares (0 = wall, 1 = corridor, 9 = exit)
SET ghost square G to 12, ghost moves S to -1

PLACE YOU:
    PICK a random corridor square X between 10 and 59
    MOVE THE GHOST
    PICK a random direction D (1 = north, 2 = east, 3 = south, 4 = west)

LOOP:
    IF X is right next to the ghost (north, south, east or west) THEN
        PLACE YOU again (whisked away)
        CONTINUE LOOP
    ADD 1 to moves H
    IF H = 5 THEN MOVE THE GHOST

    DRAW the 4 rows ahead (right, ahead, left), farthest first, Y where you stand
    WAIT for a key
    IF key = M THEN turn right
    IF key = N THEN turn left
    IF key is not X THEN CONTINUE LOOP
    IF the square ahead is not a wall THEN step forward
    IF X is the exit THEN
        PRINT "YOU HAVE ESCAPED"
        PRINT "IN" S*5+H "MOVES"
        STOP
END LOOP

MOVE THE GHOST:
    SET the old ghost square back to corridor
    PICK a random corridor square G between 10 and 59, mark it as ghost
    SET H to 0, ADD 1 to S
```

---

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Read maze into E]
    B --> C[Pick random corridor square for you]
    C --> D[Move the ghost: H = 0, S = S + 1]
    D --> E[Pick random direction]
    E --> F{Next to the ghost?}
    F -->|Yes| C
    F -->|No| G[H = H + 1]
    G --> H{H = 5?}
    H -->|Yes| I[Move the ghost]
    H -->|No| J[Draw the view ahead]
    I --> J
    J --> K[Wait for key]
    K --> L{Key}
    L -->|M or N| M[Turn right or left]
    M --> F
    L -->|Other| F
    L -->|X| N[Step forward if no wall]
    N --> O{On the exit?}
    O -->|No| F
    O -->|Yes| P["Print: YOU HAVE ESCAPED IN S*5+H MOVES"]
    P --> Q[End]
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 DIM E(70)
20 DIM V$(4,3)
30 DIM F(3)
40 LET W$=""
50 LET W$=W$+"0000000000"
60 LET W$=W$+"0111100110"
70 LET W$=W$+"0010011100"
80 LET W$=W$+"0011010110"
90 LET W$=W$+"0110100100"
100 LET W$=W$+"0011111100"
110 LET W$=W$+"0000009000"
120 FOR I=1 TO 70
130 LET E(I)=VAL(W$(I TO I))
140 NEXT I
150 LET S=-1
160 LET G=12
170 LET X=INT(RND*50)+10
180 IF E(X)<>1 THEN GOTO 170
190 GOSUB 860
200 LET D=INT(RND*4)+1
210 IF X=G+10 OR X=G-10 THEN GOTO 170
220 IF X=G+1 OR X=G-1 THEN GOTO 170
230 LET H=H+1
240 IF H=5 THEN GOSUB 860
250 GOSUB 390
260 LET A$=INKEY$
270 IF A$="" THEN GOTO 260
280 IF A$="M" THEN LET D=D+1
290 IF A$="N" THEN LET D=D-1
300 IF D=5 THEN LET D=1
310 IF D=0 THEN LET D=4
320 IF A$<>"X" THEN GOTO 210
330 IF D=1 AND E(X-10)<>0 THEN LET X=X-10
340 IF D=3 AND E(X+10)<>0 THEN LET X=X+10
350 IF D=2 AND E(X+1)<>0 THEN LET X=X+1
360 IF D=4 AND E(X-1)<>0 THEN LET X=X-1
370 IF E(X)=9 THEN GOTO 930
380 GOTO 210
390 FOR I=1 TO 4
400 LET T=I-1
410 GOTO 380+40*D
420 LET F(1)=X-10*T+1
430 LET F(2)=X-10*T
440 LET F(3)=X-10*T-1
450 GOTO 570
460 LET F(1)=X+10+T
470 LET F(2)=X+T
480 LET F(3)=X-10+T
490 GOTO 570
500 LET F(1)=X+10*T-1
510 LET F(2)=X+10*T
520 LET F(3)=X+10*T+1
530 GOTO 570
540 LET F(1)=X-T-10
550 LET F(2)=X-T
560 LET F(3)=X-T+10
570 FOR J=1 TO 3
580 IF F(J)<1 OR F(J)>69 THEN GOTO 840
590 IF E(F(J))=0 THEN LET V$(I,J)="#"
600 IF E(F(J))=1 THEN LET V$(I,J)=" "
610 IF E(F(J))=9 THEN LET V$(I,J)="+"
620 IF E(F(J))=2 THEN LET V$(I,J)="G"
630 NEXT J
640 NEXT I
650 LET V$(1,2)= Y
660 CLS
670 PRINT
680 PRINT"**** GHOST MAZE ****"
690 PRINT
700 PRINT "FORWARD      X"
710 PRINT "TURN RIGHT   M"
720 PRINT "TURN LEFT    N"
730 FOR I=1 TO 5
740 PRINT
750 NEXT I
760 FOR I=4 TO 1 STEP-1
770 LET P$=""
780 FOR J=3 TO 1 STEP -1
790 LET P$=P$+V$(I,J)
800 NEXT J
810 PRINT TAB(7);P$
820 NEXT I
830 RETURN
840 LET V$(I,J)="#"
850 GOTO 630
860 LET E(G)=1
870 LET G=INT(RND*50)+10
880 IF E(G)<>1 THEN GOTO 870
890 LET E(G)=2
900 LET H=0
910 LET S=S+1
920 RETURN
930 PRINT "YOU HAVE ESCAPED"
940 PRINT "IN ";S*5+H;" MOVES"
950 STOP
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class GhostMaze
{
    // 1 = corridor, 0 = wall, 9 = exit (2 = ghost, set while playing)
    static readonly string[] Rows =
    {
        "0000000000",
        "0111100110",
        "0010011100",
        "0011010110",
        "0110100100",
        "0011111100",
        "0000009000",
    };

    static readonly int[] maze = new int[71];          // 1-based like the BASIC array E(70)
    static readonly char[,] view = new char[5, 4];     // view[distance 1-4, column 1-3]
    static readonly Random random = new Random();

    static int score = -1;  // S: how many times the ghost has moved
    static int moves = 0;   // H: moves since the ghost last moved
    static int ghost = 12;  // G
    static int x;           // your square
    static int facing = 1;  // D: 1 = north, 2 = east, 3 = south, 4 = west

    static void Main()
    {
        string all = string.Concat(Rows);
        for (int i = 1; i <= 70; i++) maze[i] = all[i - 1] - '0';

        PlacePlayer();
        while (true)
        {
            if (x == ghost + 10 || x == ghost - 10 || x == ghost + 1 || x == ghost - 1)
            {
                PlacePlayer(); // Too close to the ghost: whisked away
                continue;
            }

            moves++;
            if (moves == 5) MoveGhost();

            Draw();
            char? key = ReadKey();
            if (key is null) return; // No more input: give up quietly

            if (key == 'M') facing++;
            if (key == 'N') facing--;
            if (facing == 5) facing = 1;
            if (facing == 0) facing = 4;
            if (key != 'X') continue;

            if (facing == 1 && maze[x - 10] != 0) x -= 10;
            if (facing == 3 && maze[x + 10] != 0) x += 10;
            if (facing == 2 && maze[x + 1] != 0) x += 1;
            if (facing == 4 && maze[x - 1] != 0) x -= 1;

            if (maze[x] == 9)
            {
                Console.WriteLine("YOU HAVE ESCAPED");
                Console.WriteLine($"IN {score * 5 + moves} MOVES");
                return;
            }
        }
    }

    static void MoveGhost()
    {
        maze[ghost] = 1;
        do ghost = random.Next(10, 60); while (maze[ghost] != 1);
        maze[ghost] = 2;
        moves = 0;
        score++;
    }

    static void PlacePlayer()
    {
        do x = random.Next(10, 60); while (maze[x] != 1);
        MoveGhost();
        facing = random.Next(1, 5);
    }

    // Right, straight ahead and left, t squares in front of you
    static int[] SquaresAhead(int t) => facing switch
    {
        1 => new[] { x - 10 * t + 1, x - 10 * t, x - 10 * t - 1 },
        2 => new[] { x + 10 + t, x + t, x - 10 + t },
        3 => new[] { x + 10 * t - 1, x + 10 * t, x + 10 * t + 1 },
        _ => new[] { x - t - 10, x - t, x - t + 10 },
    };

    static void Draw()
    {
        for (int i = 1; i <= 4; i++)
        {
            int[] squares = SquaresAhead(i - 1);
            for (int j = 1; j <= 3; j++)
            {
                int square = squares[j - 1];
                view[i, j] = square < 1 || square > 69 ? '#' : maze[square] switch
                {
                    0 => '#',
                    1 => ' ',
                    9 => '+',
                    _ => 'G',
                };
            }
        }
        view[1, 2] = 'Y';

        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine("**** GHOST MAZE ****");
        Console.WriteLine();
        Console.WriteLine("FORWARD      X");
        Console.WriteLine("TURN RIGHT   M");
        Console.WriteLine("TURN LEFT    N");
        for (int i = 0; i < 5; i++) Console.WriteLine();
        for (int i = 4; i >= 1; i--)
            Console.WriteLine(new string(' ', 7) + view[i, 3] + view[i, 2] + view[i, 1]);
        Console.WriteLine();
        Console.WriteLine("TYPE X, M OR N AND PRESS ENTER");
    }

    // Like INKEY$: wait until a key comes. Null when the input has ended.
    static char? ReadKey()
    {
        while (true)
        {
            string? line = Console.ReadLine();
            if (line is null) return null;
            line = line.Trim().ToUpperInvariant();
            if (line.Length > 0) return line[0];
        }
    }
}
```

</details>

---

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Maze` knows the squares, `Explorer` knows where you stand and which way you face, and `Ghost` haunts a new square every five moves. `MazeView` draws the view ahead, and the keyboard hides behind `IPlayerInput`. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same haunting.

#### Program.cs

```csharp
// Pick a seed to replay the same haunting: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new GhostMazeGame(new Maze(), random, new ConsoleInput(), new MazeView());
game.Run();
```

#### GhostMazeGame.cs

```csharp
// The game loop: look, press a key, and hope the ghost stays away.
public class GhostMazeGame(Maze maze, Random random, IPlayerInput input, MazeView view)
{
    private const int MovesBetweenHauntings = 5;

    private readonly Ghost ghost = new(maze, random);
    private readonly Explorer explorer = new(maze);
    private int movesSinceHaunting;

    public void Run()
    {
        PlaceExplorer();

        while (true)
        {
            if (ghost.IsNextTo(explorer.Square))
            {
                PlaceExplorer(); // Too close to the ghost: whisked away
                continue;
            }

            movesSinceHaunting++;
            if (movesSinceHaunting == MovesBetweenHauntings) Haunt();

            view.Show(maze, explorer);
            char? key = input.AskForKey();
            if (key is null) return; // No more input: give up quietly

            if (key == 'M') explorer.TurnRight();
            if (key == 'N') explorer.TurnLeft();
            if (key != 'X') continue;

            explorer.StepForward();
            if (explorer.HasEscaped)
            {
                int totalMoves = ghost.TimesMoved * MovesBetweenHauntings + movesSinceHaunting;
                Console.WriteLine("YOU HAVE ESCAPED");
                Console.WriteLine($"IN {totalMoves} MOVES");
                return;
            }
        }
    }

    private void PlaceExplorer()
    {
        int square = maze.RandomCorridor(random);
        Haunt();
        explorer.WhiskAway(square, (Heading)random.Next(1, 5));
    }

    private void Haunt()
    {
        ghost.Haunt();
        movesSinceHaunting = 0;
    }
}
```

#### Maze.cs

```csharp
// The maze, ten squares wide, numbered 1-70 like the BASIC array E(70).
public class Maze
{
    public const int Wall = 0, Corridor = 1, Ghost = 2, Exit = 9;

    private static readonly string[] Rows =
    {
        "0000000000",
        "0111100110",
        "0010011100",
        "0011010110",
        "0110100100",
        "0011111100",
        "0000009000",
    };

    private readonly int[] squares = new int[71];

    public Maze()
    {
        string all = string.Concat(Rows);
        for (int i = 1; i <= 70; i++) squares[i] = all[i - 1] - '0';
    }

    public int this[int square]
    {
        get => squares[square];
        set => squares[square] = value;
    }

    // The game only ever puts things on squares 10-59
    public int RandomCorridor(Random random)
    {
        int square;
        do square = random.Next(10, 60); while (squares[square] != Corridor);
        return square;
    }

    // What you see on a square: off the map counts as wall
    public char SymbolAt(int square)
    {
        if (square < 1 || square > 69) return '#';
        return squares[square] switch
        {
            Wall => '#',
            Corridor => ' ',
            Exit => '+',
            _ => 'G',
        };
    }
}
```

#### Explorer.cs

```csharp
// You: a square, a direction, and nothing else to go on.
public class Explorer(Maze maze)
{
    public int Square { get; private set; }
    public Heading Facing { get; private set; } = Heading.North;

    public void WhiskAway(int square, Heading facing)
    {
        Square = square;
        Facing = facing;
    }

    public void TurnRight() => Facing = Facing == Heading.West ? Heading.North : Facing + 1;
    public void TurnLeft() => Facing = Facing == Heading.North ? Heading.West : Facing - 1;

    public void StepForward()
    {
        int next = Square + Facing switch
        {
            Heading.North => -10,
            Heading.East => 1,
            Heading.South => 10,
            _ => -1,
        };
        if (maze[next] != Maze.Wall) Square = next;
    }

    public bool HasEscaped => maze[Square] == Maze.Exit;

    // Right, straight ahead and left, distance squares in front of you
    public int[] SquaresAhead(int distance)
    {
        int x = Square, t = distance;
        return Facing switch
        {
            Heading.North => new[] { x - 10 * t + 1, x - 10 * t, x - 10 * t - 1 },
            Heading.East => new[] { x + 10 + t, x + t, x - 10 + t },
            Heading.South => new[] { x + 10 * t - 1, x + 10 * t, x + 10 * t + 1 },
            _ => new[] { x - t - 10, x - t, x - t + 10 },
        };
    }
}
```

#### Ghost.cs

```csharp
// The ghost haunts one square at a time and jumps somewhere new now and then.
public class Ghost(Maze maze, Random random)
{
    public int Square { get; private set; } = 12;
    public int TimesMoved { get; private set; } = -1;

    public void Haunt()
    {
        maze[Square] = Maze.Corridor;
        Square = maze.RandomCorridor(random);
        maze[Square] = Maze.Ghost;
        TimesMoved++;
    }

    public bool IsNextTo(int square) =>
        square == Square + 10 || square == Square - 10 || square == Square + 1 || square == Square - 1;
}
```

#### Heading.cs

```csharp
public enum Heading
{
    North = 1,
    East = 2,
    South = 3,
    West = 4,
}
```

#### MazeView.cs

```csharp
// Draws the screen: the keys, then four rows of what lies ahead, farthest first.
public class MazeView
{
    public void Show(Maze maze, Explorer explorer)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine("**** GHOST MAZE ****");
        Console.WriteLine();
        Console.WriteLine("FORWARD      X");
        Console.WriteLine("TURN RIGHT   M");
        Console.WriteLine("TURN LEFT    N");
        for (int i = 0; i < 5; i++) Console.WriteLine();

        for (int distance = 3; distance >= 0; distance--)
        {
            int[] squares = explorer.SquaresAhead(distance);
            char right = maze.SymbolAt(squares[0]);
            char ahead = distance == 0 ? 'Y' : maze.SymbolAt(squares[1]);
            char left = maze.SymbolAt(squares[2]);
            Console.WriteLine($"       {left}{ahead}{right}");
        }

        Console.WriteLine();
        Console.WriteLine("TYPE X, M OR N AND PRESS ENTER");
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a key". Where it comes from
// (keyboard, test, a lost explorer) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    char? AskForKey();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    // Like INKEY$: wait until a key comes
    public char? AskForKey()
    {
        while (true)
        {
            string? line = Console.ReadLine();
            if (line is null) return null;

            line = line.Trim().ToUpperInvariant();
            if (line.Length > 0) return line[0];
        }
    }
}
```

</details>

---

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

# 1 = corridor, 0 = wall, 9 = exit (2 = ghost, set while playing)
ROWS = [
    "0000000000",
    "0111100110",
    "0010011100",
    "0011010110",
    "0110100100",
    "0011111100",
    "0000009000",
]
maze = [0] + [int(c) for c in "".join(ROWS)]  # 1-based like the BASIC array E(70)
view = [[" "] * 4 for _ in range(5)]          # view[distance 1-4][column 1-3]

score = -1   # S: how many times the ghost has moved
moves = 0    # H: moves since the ghost last moved
ghost = 12   # G
x = 0        # your square
facing = 1   # D: 1 = north, 2 = east, 3 = south, 4 = west


def move_ghost():
    global ghost, moves, score
    maze[ghost] = 1
    ghost = random.randint(10, 59)
    while maze[ghost] != 1:
        ghost = random.randint(10, 59)
    maze[ghost] = 2
    moves = 0
    score += 1


def place_player():
    global x, facing
    x = random.randint(10, 59)
    while maze[x] != 1:
        x = random.randint(10, 59)
    move_ghost()
    facing = random.randint(1, 4)


def squares_ahead(t):
    # Right, straight ahead and left, t squares in front of you
    if facing == 1:
        return [x - 10 * t + 1, x - 10 * t, x - 10 * t - 1]
    if facing == 2:
        return [x + 10 + t, x + t, x - 10 + t]
    if facing == 3:
        return [x + 10 * t - 1, x + 10 * t, x + 10 * t + 1]
    return [x - t - 10, x - t, x - t + 10]


def draw():
    symbols = {0: "#", 1: " ", 9: "+", 2: "G"}
    for i in range(1, 5):
        for j, square in enumerate(squares_ahead(i - 1), start=1):
            if square < 1 or square > 69:
                view[i][j] = "#"
            else:
                view[i][j] = symbols[maze[square]]
    view[1][2] = "Y"

    print("\x1b[2J\x1b[H", end="")
    print()
    print("**** GHOST MAZE ****")
    print()
    print("FORWARD      X")
    print("TURN RIGHT   M")
    print("TURN LEFT    N")
    for _ in range(5):
        print()
    for i in range(4, 0, -1):
        print(" " * 7 + view[i][3] + view[i][2] + view[i][1])
    print()
    print("TYPE X, M OR N AND PRESS ENTER")


def read_key():
    # Like INKEY$: wait until a key comes. None when the input has ended.
    while True:
        try:
            line = input().strip().upper()
        except EOFError:
            return None
        if line:
            return line[0]


place_player()
while True:
    if x in (ghost + 10, ghost - 10, ghost + 1, ghost - 1):
        place_player()  # Too close to the ghost: whisked away
        continue

    moves += 1
    if moves == 5:
        move_ghost()

    draw()
    key = read_key()
    if key is None:
        break  # No more input: give up quietly

    if key == "M":
        facing += 1
    if key == "N":
        facing -= 1
    if facing == 5:
        facing = 1
    if facing == 0:
        facing = 4
    if key != "X":
        continue

    if facing == 1 and maze[x - 10] != 0:
        x -= 10
    if facing == 3 and maze[x + 10] != 0:
        x += 10
    if facing == 2 and maze[x + 1] != 0:
        x += 1
    if facing == 4 and maze[x - 1] != 0:
        x -= 1

    if maze[x] == 9:
        print("YOU HAVE ESCAPED")
        print(f"IN {score * 5 + moves} MOVES")
        break
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class GhostMaze {
    // 1 = corridor, 0 = wall, 9 = exit (2 = ghost, set while playing)
    static final String[] ROWS = {
        "0000000000",
        "0111100110",
        "0010011100",
        "0011010110",
        "0110100100",
        "0011111100",
        "0000009000",
    };

    static final int[] maze = new int[71];          // 1-based like the BASIC array E(70)
    static final char[][] view = new char[5][4];    // view[distance 1-4][column 1-3]
    static final Random random = new Random();
    static final Scanner scanner = new Scanner(System.in);

    static int score = -1;  // S: how many times the ghost has moved
    static int moves = 0;   // H: moves since the ghost last moved
    static int ghost = 12;  // G
    static int x;           // your square
    static int facing = 1;  // D: 1 = north, 2 = east, 3 = south, 4 = west

    public static void main(String[] args) {
        String all = String.join("", ROWS);
        for (int i = 1; i <= 70; i++) maze[i] = all.charAt(i - 1) - '0';

        placePlayer();
        while (true) {
            if (x == ghost + 10 || x == ghost - 10 || x == ghost + 1 || x == ghost - 1) {
                placePlayer(); // Too close to the ghost: whisked away
                continue;
            }

            moves++;
            if (moves == 5) moveGhost();

            draw();
            int key = readKey();
            if (key < 0) return; // No more input: give up quietly

            if (key == 'M') facing++;
            if (key == 'N') facing--;
            if (facing == 5) facing = 1;
            if (facing == 0) facing = 4;
            if (key != 'X') continue;

            if (facing == 1 && maze[x - 10] != 0) x -= 10;
            if (facing == 3 && maze[x + 10] != 0) x += 10;
            if (facing == 2 && maze[x + 1] != 0) x += 1;
            if (facing == 4 && maze[x - 1] != 0) x -= 1;

            if (maze[x] == 9) {
                System.out.println("YOU HAVE ESCAPED");
                System.out.println("IN " + (score * 5 + moves) + " MOVES");
                return;
            }
        }
    }

    static void moveGhost() {
        maze[ghost] = 1;
        do ghost = random.nextInt(10, 60); while (maze[ghost] != 1);
        maze[ghost] = 2;
        moves = 0;
        score++;
    }

    static void placePlayer() {
        do x = random.nextInt(10, 60); while (maze[x] != 1);
        moveGhost();
        facing = random.nextInt(1, 5);
    }

    // Right, straight ahead and left, t squares in front of you
    static int[] squaresAhead(int t) {
        return switch (facing) {
            case 1 -> new int[] { x - 10 * t + 1, x - 10 * t, x - 10 * t - 1 };
            case 2 -> new int[] { x + 10 + t, x + t, x - 10 + t };
            case 3 -> new int[] { x + 10 * t - 1, x + 10 * t, x + 10 * t + 1 };
            default -> new int[] { x - t - 10, x - t, x - t + 10 };
        };
    }

    static void draw() {
        for (int i = 1; i <= 4; i++) {
            int[] squares = squaresAhead(i - 1);
            for (int j = 1; j <= 3; j++) {
                int square = squares[j - 1];
                if (square < 1 || square > 69) {
                    view[i][j] = '#';
                } else {
                    view[i][j] = switch (maze[square]) {
                        case 0 -> '#';
                        case 1 -> ' ';
                        case 9 -> '+';
                        default -> 'G';
                    };
                }
            }
        }
        view[1][2] = 'Y';

        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println("**** GHOST MAZE ****");
        System.out.println();
        System.out.println("FORWARD      X");
        System.out.println("TURN RIGHT   M");
        System.out.println("TURN LEFT    N");
        for (int i = 0; i < 5; i++) System.out.println();
        for (int i = 4; i >= 1; i--)
            System.out.println("       " + view[i][3] + view[i][2] + view[i][1]);
        System.out.println();
        System.out.println("TYPE X, M OR N AND PRESS ENTER");
    }

    // Like INKEY$: wait until a key comes. -1 when the input has ended.
    static int readKey() {
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine().trim().toUpperCase();
            if (!line.isEmpty()) return line.charAt(0);
        }
        return -1;
    }
}
```

</details>

---

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same haunting.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same haunting: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        GhostMazeGame game = new GhostMazeGame(new Maze(), random, new ConsoleInput(), new MazeView());
        game.run();
    }
}
```

#### GhostMazeGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: look, press a key, and hope the ghost stays away.
public class GhostMazeGame {
    private static final int MOVES_BETWEEN_HAUNTINGS = 5;

    private final Maze maze;
    private final Random random;
    private final PlayerInput input;
    private final MazeView view;
    private final Ghost ghost;
    private final Explorer explorer;
    private int movesSinceHaunting;

    public GhostMazeGame(Maze maze, Random random, PlayerInput input, MazeView view) {
        this.maze = maze;
        this.random = random;
        this.input = input;
        this.view = view;
        this.ghost = new Ghost(maze, random);
        this.explorer = new Explorer(maze);
    }

    public void run() {
        placeExplorer();

        while (true) {
            if (ghost.isNextTo(explorer.square())) {
                placeExplorer(); // Too close to the ghost: whisked away
                continue;
            }

            movesSinceHaunting++;
            if (movesSinceHaunting == MOVES_BETWEEN_HAUNTINGS) haunt();

            view.show(maze, explorer);
            Optional<Character> answer = input.askForKey();
            if (answer.isEmpty()) return; // No more input: give up quietly

            char key = answer.get();
            if (key == 'M') explorer.turnRight();
            if (key == 'N') explorer.turnLeft();
            if (key != 'X') continue;

            explorer.stepForward();
            if (explorer.hasEscaped()) {
                int totalMoves = ghost.timesMoved() * MOVES_BETWEEN_HAUNTINGS + movesSinceHaunting;
                System.out.println("YOU HAVE ESCAPED");
                System.out.println("IN " + totalMoves + " MOVES");
                return;
            }
        }
    }

    private void placeExplorer() {
        int square = maze.randomCorridor(random);
        haunt();
        explorer.whiskAway(square, Heading.values()[random.nextInt(4)]);
    }

    private void haunt() {
        ghost.haunt();
        movesSinceHaunting = 0;
    }
}
```

#### Maze.java

```java
import java.util.Random;

// The maze, ten squares wide, numbered 1-70 like the BASIC array E(70).
public class Maze {
    public static final int WALL = 0, CORRIDOR = 1, GHOST = 2, EXIT = 9;

    private static final String[] ROWS = {
        "0000000000",
        "0111100110",
        "0010011100",
        "0011010110",
        "0110100100",
        "0011111100",
        "0000009000",
    };

    private final int[] squares = new int[71];

    public Maze() {
        String all = String.join("", ROWS);
        for (int i = 1; i <= 70; i++) squares[i] = all.charAt(i - 1) - '0';
    }

    public int get(int square) {
        return squares[square];
    }

    public void set(int square, int value) {
        squares[square] = value;
    }

    // The game only ever puts things on squares 10-59
    public int randomCorridor(Random random) {
        int square;
        do square = random.nextInt(10, 60); while (squares[square] != CORRIDOR);
        return square;
    }

    // What you see on a square: off the map counts as wall
    public char symbolAt(int square) {
        if (square < 1 || square > 69) return '#';
        return switch (squares[square]) {
            case WALL -> '#';
            case CORRIDOR -> ' ';
            case EXIT -> '+';
            default -> 'G';
        };
    }
}
```

#### Explorer.java

```java
// You: a square, a direction, and nothing else to go on.
public class Explorer {
    private final Maze maze;
    private int square;
    private Heading facing = Heading.NORTH;

    public Explorer(Maze maze) {
        this.maze = maze;
    }

    public int square() {
        return square;
    }

    public void whiskAway(int newSquare, Heading newFacing) {
        square = newSquare;
        facing = newFacing;
    }

    public void turnRight() {
        facing = facing.right();
    }

    public void turnLeft() {
        facing = facing.left();
    }

    public void stepForward() {
        int next = square + switch (facing) {
            case NORTH -> -10;
            case EAST -> 1;
            case SOUTH -> 10;
            case WEST -> -1;
        };
        if (maze.get(next) != Maze.WALL) square = next;
    }

    public boolean hasEscaped() {
        return maze.get(square) == Maze.EXIT;
    }

    // Right, straight ahead and left, distance squares in front of you
    public int[] squaresAhead(int t) {
        int x = square;
        return switch (facing) {
            case NORTH -> new int[] { x - 10 * t + 1, x - 10 * t, x - 10 * t - 1 };
            case EAST -> new int[] { x + 10 + t, x + t, x - 10 + t };
            case SOUTH -> new int[] { x + 10 * t - 1, x + 10 * t, x + 10 * t + 1 };
            case WEST -> new int[] { x - t - 10, x - t, x - t + 10 };
        };
    }
}
```

#### Ghost.java

```java
import java.util.Random;

// The ghost haunts one square at a time and jumps somewhere new now and then.
public class Ghost {
    private final Maze maze;
    private final Random random;
    private int square = 12;
    private int timesMoved = -1;

    public Ghost(Maze maze, Random random) {
        this.maze = maze;
        this.random = random;
    }

    public void haunt() {
        maze.set(square, Maze.CORRIDOR);
        square = maze.randomCorridor(random);
        maze.set(square, Maze.GHOST);
        timesMoved++;
    }

    public int timesMoved() {
        return timesMoved;
    }

    public boolean isNextTo(int other) {
        return other == square + 10 || other == square - 10 || other == square + 1 || other == square - 1;
    }
}
```

#### Heading.java

```java
public enum Heading {
    NORTH, EAST, SOUTH, WEST;

    public Heading right() {
        return values()[(ordinal() + 1) % 4];
    }

    public Heading left() {
        return values()[(ordinal() + 3) % 4];
    }
}
```

#### MazeView.java

```java
// Draws the screen: the keys, then four rows of what lies ahead, farthest first.
public class MazeView {
    public void show(Maze maze, Explorer explorer) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println("**** GHOST MAZE ****");
        System.out.println();
        System.out.println("FORWARD      X");
        System.out.println("TURN RIGHT   M");
        System.out.println("TURN LEFT    N");
        for (int i = 0; i < 5; i++) System.out.println();

        for (int distance = 3; distance >= 0; distance--) {
            int[] squares = explorer.squaresAhead(distance);
            char right = maze.symbolAt(squares[0]);
            char ahead = distance == 0 ? 'Y' : maze.symbolAt(squares[1]);
            char left = maze.symbolAt(squares[2]);
            System.out.println("       " + left + ahead + right);
        }

        System.out.println();
        System.out.println("TYPE X, M OR N AND PRESS ENTER");
    }
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "give me a key". Where it comes from
// (keyboard, test, a lost explorer) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Character> askForKey();
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    // Like INKEY$: wait until a key comes
    @Override
    public Optional<Character> askForKey() {
        while (scanner.hasNextLine()) {
            String line = scanner.nextLine().trim().toUpperCase();
            if (!line.isEmpty()) return Optional.of(line.charAt(0));
        }
        return Optional.empty();
    }
}
```

</details>

---

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <string>
#include <cctype>
#include <random>

using namespace std;

// 1 = corridor, 0 = wall, 9 = exit (2 = ghost, set while playing)
const string ROWS[] = {
    "0000000000",
    "0111100110",
    "0010011100",
    "0011010110",
    "0110100100",
    "0011111100",
    "0000009000",
};

int maze[71];        // 1-based like the BASIC array E(70)
char view[5][4];     // view[distance 1-4][column 1-3]
mt19937 rng(random_device{}());

int score = -1;  // S: how many times the ghost has moved
int moves = 0;   // H: moves since the ghost last moved
int ghost = 12;  // G
int x = 0;       // your square
int facing = 1;  // D: 1 = north, 2 = east, 3 = south, 4 = west

int randomBetween(int low, int high) {
    return uniform_int_distribution<int>(low, high)(rng);
}

void moveGhost() {
    maze[ghost] = 1;
    do ghost = randomBetween(10, 59); while (maze[ghost] != 1);
    maze[ghost] = 2;
    moves = 0;
    score++;
}

void placePlayer() {
    do x = randomBetween(10, 59); while (maze[x] != 1);
    moveGhost();
    facing = randomBetween(1, 4);
}

// Right, straight ahead and left, t squares in front of you
void squaresAhead(int t, int squares[3]) {
    switch (facing) {
        case 1: squares[0] = x - 10 * t + 1; squares[1] = x - 10 * t; squares[2] = x - 10 * t - 1; break;
        case 2: squares[0] = x + 10 + t;     squares[1] = x + t;      squares[2] = x - 10 + t;     break;
        case 3: squares[0] = x + 10 * t - 1; squares[1] = x + 10 * t; squares[2] = x + 10 * t + 1; break;
        default: squares[0] = x - t - 10;    squares[1] = x - t;      squares[2] = x - t + 10;     break;
    }
}

void draw() {
    for (int i = 1; i <= 4; i++) {
        int squares[3];
        squaresAhead(i - 1, squares);
        for (int j = 1; j <= 3; j++) {
            int square = squares[j - 1];
            if (square < 1 || square > 69) view[i][j] = '#';
            else if (maze[square] == 0) view[i][j] = '#';
            else if (maze[square] == 1) view[i][j] = ' ';
            else if (maze[square] == 9) view[i][j] = '+';
            else view[i][j] = 'G';
        }
    }
    view[1][2] = 'Y';

    cout << "\x1b[2J\x1b[H";
    cout << "\n**** GHOST MAZE ****\n\n";
    cout << "FORWARD      X\n";
    cout << "TURN RIGHT   M\n";
    cout << "TURN LEFT    N\n";
    for (int i = 0; i < 5; i++) cout << "\n";
    for (int i = 4; i >= 1; i--)
        cout << "       " << view[i][3] << view[i][2] << view[i][1] << "\n";
    cout << "\nTYPE X, M OR N AND PRESS ENTER" << endl;
}

// Like INKEY$: wait until a key comes. 0 when the input has ended.
char readKey() {
    string line;
    while (getline(cin, line)) {
        for (char c : line) {
            if (!isspace(static_cast<unsigned char>(c)))
                return static_cast<char>(toupper(static_cast<unsigned char>(c)));
        }
    }
    return 0;
}

int main() {
    string all;
    for (const string& row : ROWS) all += row;
    for (int i = 1; i <= 70; i++) maze[i] = all[i - 1] - '0';

    placePlayer();
    while (true) {
        if (x == ghost + 10 || x == ghost - 10 || x == ghost + 1 || x == ghost - 1) {
            placePlayer(); // Too close to the ghost: whisked away
            continue;
        }

        moves++;
        if (moves == 5) moveGhost();

        draw();
        char key = readKey();
        if (key == 0) return 0; // No more input: give up quietly

        if (key == 'M') facing++;
        if (key == 'N') facing--;
        if (facing == 5) facing = 1;
        if (facing == 0) facing = 4;
        if (key != 'X') continue;

        if (facing == 1 && maze[x - 10] != 0) x -= 10;
        if (facing == 3 && maze[x + 10] != 0) x += 10;
        if (facing == 2 && maze[x + 1] != 0) x += 1;
        if (facing == 4 && maze[x - 1] != 0) x -= 1;

        if (maze[x] == 9) {
            cout << "YOU HAVE ESCAPED\n";
            cout << "IN " << score * 5 + moves << " MOVES" << endl;
            return 0;
        }
    }
}
```

</details>

---

## Explanation

You wander through a haunted maze, seeing only the corridors ahead of you. The maze is stored as one long row of 70 squares, ten to a row, so moving north or south means adding or subtracting 10.

- **The view**: the program works out the three squares (right, ahead, left) at each of four distances in front of you, and prints them farthest first. Walls and anything off the map show as **#**, the exit as **+**, a ghost as **G** and you as **Y**.
- **The ghost**: every five moves the ghost jumps to a new random corridor square. If you end up right next to it, you are whisked to a random square, facing a random direction, and the ghost jumps too.
- **Moves**: every key you press counts as a move, turns included. The score is `S*5+H`, the ghost's jumps times five plus the moves since its last jump.
- **There is no way to lose.** The only way out is the exit, so it is a test of how few moves you need.

Notes on the conversions:
- Line 650 in the book is `LET V$(1,2)= Y`, without quotes. That is a misprint for `"Y"`, kept in the listing as printed. The conversions use `"Y"`.
- The ZX81 reads keys with `INKEY$`. The conversions read a line instead, so you type the key and press Enter. Only the first character counts, and upper or lower case both work.

---

## Challenges

1. **Add Sound** – Play a sound whenever a ghost appears.
2. **Better Graphics** – Replace symbols with colored characters or emoji.
3. **Bigger Maze** – Expand the grid for longer exploration.
4. **Haunting Fog** – Randomly hide parts of the maze for added fear.
5. **Multiple Ghosts** – Spawn more enemies that move independently.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
