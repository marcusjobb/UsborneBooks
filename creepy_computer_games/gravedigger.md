# Gravedigger

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

It’s dark, cold, and windy — not the kind of night to get lost in a graveyard.
But that’s exactly where you are. Skeletons roam the shadows, rattling their bones and waiting to scare you to death.

You must dig holes to **trap the skeletons** before they reach you.
But be careful — **digging is exhausting**, and you can only dig **five holes** per game.
If you dig too many or fall into your own traps, you’ll never make it to dawn.

Gravestones (marked **+**) and graveyard walls (**:**) block your path.
Your holes are marked **0**, you are **\***, and the skeletons are **X**.
Find your way out before midnight — or join them forever…

---

## Pseudocode

```plaintext
START
CREATE a graveyard of 10 rows by 20 columns, all empty
BUILD walls (:) around it, with one gap on row 9 (the way out)
PLACE 20 gravestones (+) at random
PLACE you (*) at row 2, column 2
PLACE three skeletons (X) in column 19
SET moves = 0 and holes = 5

LOOP:
    CLEAR screen
    INCREASE moves by 1
    IF moves is more than 60 THEN
        PRINT "THE CLOCK'S STRUCK MIDNIGHT"
        END GAME
    DRAW the graveyard

    REPEAT
        ASK for a move (N, S, E or W)
        IF you step east through the gap THEN
            PRINT "YOU'RE FREE" and the performance rating
            END GAME
        IF the square is a hole THEN
            PRINT "YOU'VE FALLEN INTO ONE OF YOUR OWN HOLES"
            END GAME
        IF the square is a skeleton THEN
            PRINT "YOU'VE BEEN SCARED TO DEATH"
            END GAME
        IF the square is a wall or a gravestone THEN
            PRINT "THAT WAY'S BLOCKED"
    UNTIL the square is empty

    MOVE you to the new square
    IF holes is more than 0 THEN
        ASK "WOULD YOU LIKE TO DIG A HOLE (Y OR N)"
        IF answer is Y THEN
            DECREASE holes by 1
            DIG a hole where you stood before your move

    FOR EACH skeleton:
        IF you are next to it THEN
            PRINT "YOU'VE BEEN SCARED TO DEATH"
            END GAME
        MOVE it one step after you (only when you went N, S or E)
END LOOP
```

---

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Build the graveyard: walls, 20 gravestones, you and 3 skeletons]
    B --> C[Clear the screen and add 1 to moves]
    C --> D{More than 60 moves?}
    D -->|Yes| E["Print THE CLOCK'S STRUCK MIDNIGHT"]
    D -->|No| F[Draw the graveyard and ask for N, S, E or W]
    F --> G{What is in the way?}
    G -->|The gap in the wall| H["Print YOU'RE FREE and the rating"]
    G -->|A hole| I["Print YOU'VE FALLEN INTO ONE OF YOUR OWN HOLES"]
    G -->|A skeleton| J["Print YOU'VE BEEN SCARED TO DEATH"]
    G -->|A wall or a gravestone| K["Print THAT WAY'S BLOCKED"]
    K --> F
    G -->|Empty| L[Move you]
    L --> M{Any holes left?}
    M -->|Yes| N["Ask WOULD YOU LIKE TO DIG A HOLE"]
    M -->|No| P
    N --> O{Answer Y?}
    O -->|Yes| O2[Dig a hole where you stood]
    O -->|No| P
    O2 --> P{Is a skeleton next to you?}
    P -->|Yes| J
    P -->|No| Q[Move the skeletons one step after you]
    Q --> C
    E --> Z([End])
    H --> Z
    I --> Z
    J --> Z
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "GRAVE DIGGER"
30 DIM A(10,20)
40 DIM B(6)
50 FOR I=1 TO 10
60 FOR J=1 TO 20
70 LET A(I,J)=CODE(" ")
80 NEXT J
90 NEXT I
100 LET W=0
110 LET X=5
120 LET Y=CODE("*")
130 LET B=CODE("+")
140 LET C=CODE("O")
150 LET D=CODE(":")
160 LET E=CODE("X")
170 LET Z=CODE(" ")
180 FOR J=1 TO 10
190 LET A(J,1)=D
200 LET A(J,20)=D
210 NEXT J
220 FOR J=1 TO 20
230 LET A(1,J)=D
240 LET A(10,J)=D
250 NEXT J
260 LET A(9,20)=Z
270 FOR J=1 TO 20
280 LET F=INT(RND*7+2)
290 LET G=INT(RND*15+3)
300 LET A(F,G)=B
310 NEXT J
320 LET M=2
330 LET N=2
340 LET B(2)=19
350 LET B(4)=19
360 LET B(6)=19
370 LET B(1)=4
380 LET B(3)=3
390 LET B(5)=2
400 FOR J=1 TO 5 STEP 2
410 LET A(B(J),B(J+1))=E
420 NEXT J
430 GOSUB 860
440 PRINT
450 PRINT "ENTER MOVE ";W
460 PRINT "(YOU CAN GO N,S,E OR W)"
470 INPUT A$
480 IF A$="N" THEN GOTO 530
490 IF A$="E" THEN GOTO 560
500 IF A$="S" THEN GOTO 600
510 IF A$="W" THEN GOTO 630
520 GOTO 470
530 LET T=N-1
540 LET U=M
550 GOTO 650
560 LET T=N
570 LET U=M+1
580 IF A(T,U)=Z AND M=19 THEN GOTO 770
590 GOTO 650
600 LET T=N+1
610 LET U=M
620 GOTO 650
630 LET T=N
640 LET U=M-1
650 IF A(T,U)=Z THEN GOTO 710
660 IF A(T,U)=D OR A(T,U)=B THEN GOTO 690
670 IF A(T,U)=C THEN GOTO 800
680 IF A(T,U)=E THEN GOTO 830
690 PRINT "THAT WAY'S BLOCKED"
700 GOTO 440
710 LET A(N,M)=Z
720 LET N=T
730 LET M=U
740 LET A(N,M)=Y
750 GOSUB 1030
760 GOTO 400
770 PRINT "YOU'RE FREE**"
780 PRINT "YOUR PERFORMANCE RATING IS ";INT((60-W)/60*(96+X));"%"
790 STOP
800 PRINT "YOU'VE FALLEN INTO"
810 PRINT "ONE OF YOUR OWN HOLES"
820 STOP
830 PRINT "URK! YOU'VE BEEN SCARED"
840 PRINT "TO DEATH BY A SKELETON"
850 STOP
860 LET A(N,M)=Y
870 CLS
880 LET R=N
890 LET S=M
900 LET W=W+1
910 IF W>60 THEN GOTO 990
920 FOR I=1 TO 10
930 FOR J=1 TO 20
940 PRINT CHR$(A(I,J));
950 NEXT J
960 PRINT
970 NEXT I
980 RETURN
990 PRINT "THE CLOCK'S STRUCK"
1000 PRINT "MIDNIGHT"
1010 PRINT "AGHHHHH!!!!"
1020 STOP
1030 IF X=0 THEN GOTO 1110
1040 PRINT
1050 PRINT "WOULD YOU LIKE TO DIG"
1060 PRINT "A HOLE (Y OR N)"
1070 INPUT B$
1080 IF B$<>"Y" THEN GOTO 1110
1090 LET X=X-1
1100 LET A(R,S)=C
1110 FOR J=1 TO 5 STEP 2
1120 LET T=B(J)
1130 LET U=B(J+1)
1140 IF A(T,U+1)=Y THEN GOTO 830
1150 IF A(T,U-1)=Y THEN GOTO 830
1160 IF A(T-1,U)=Y THEN GOTO 830
1170 IF A(T+1,U)=Y THEN GOTO 830
1180 IF A$="W" THEN GOTO 1300
1190 IF A$="S" AND A(T+1,U)=Z THEN GOTO 1270
1200 IF A$="N" AND A(T-1,U)=Z THEN GOTO 1280
1210 IF A$="E" AND A(T,U+1)=Z AND M>U THEN GOTO 1240
1220 IF A$="E" AND A(T,U-1)=Z THEN GOTO 1250
1230 GOTO 1300
1240 LET B(J+1)=B(J+1)+2
1250 LET B(J+1)=B(J+1)-1
1260 GOTO 1290
1270 LET B(J)=B(J)+2
1280 LET B(J)=B(J)-1
1290 LET A(T,U)=Z
1300 NEXT J
1310 RETURN
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class Gravedigger
{
    const char Space = ' ', Player = '*', Stone = '+', Hole = 'O', Wall = ':', Skeleton = 'X';
    const int TimeLimit = 60;

    // The graveyard is 10 rows by 20 columns. Row and column 0 are never
    // used, so the numbers match the BASIC arrays.
    static char[,] board = new char[12, 22];

    static void Main()
    {
        Random random = new Random();

        for (int r = 0; r < 12; r++)
            for (int c = 0; c < 22; c++)
                board[r, c] = Space;
        for (int r = 1; r <= 10; r++)
            board[r, 1] = board[r, 20] = Wall;
        for (int c = 1; c <= 20; c++)
            board[1, c] = board[10, c] = Wall;
        board[9, 20] = Space; // The gap in the wall: the way out

        for (int i = 0; i < 20; i++)
            board[random.Next(2, 9), random.Next(3, 18)] = Stone;

        int row = 2, col = 2;                         // You
        int[,] skeletons = { { 4, 19 }, { 3, 19 }, { 2, 19 } }; // Row and column of each skeleton
        int moves = 0;
        int holesLeft = 5;

        while (true)
        {
            for (int i = 0; i < 3; i++)
                board[skeletons[i, 0], skeletons[i, 1]] = Skeleton;
            board[row, col] = Player;

            Console.Write("\x1b[2J\x1b[H"); // Clear the screen, like CLS
            int lastRow = row, lastCol = col; // Where you stood when the screen was drawn
            moves++;
            if (moves > TimeLimit)
            {
                Console.WriteLine("THE CLOCK'S STRUCK");
                Console.WriteLine("MIDNIGHT");
                Console.WriteLine("AGHHHHH!!!!");
                return;
            }
            for (int r = 1; r <= 10; r++)
            {
                for (int c = 1; c <= 20; c++)
                    Console.Write(board[r, c]);
                Console.WriteLine();
            }

            ShowPrompt(moves);
            string move;
            int newRow, newCol;
            while (true)
            {
                string? line = Ask();
                if (line is null) return; // No more input: give up quietly
                if (line != "N" && line != "E" && line != "S" && line != "W")
                    continue;
                move = line;

                newRow = row + (move == "S" ? 1 : 0) - (move == "N" ? 1 : 0);
                newCol = col + (move == "E" ? 1 : 0) - (move == "W" ? 1 : 0);

                if (move == "E" && board[newRow, newCol] == Space && col == 19)
                {
                    Console.WriteLine("YOU'RE FREE**");
                    int rating = (TimeLimit - moves) * (96 + holesLeft) / TimeLimit;
                    Console.WriteLine($"YOUR PERFORMANCE RATING IS {rating}%");
                    return;
                }

                char target = board[newRow, newCol];
                if (target == Space)
                    break;
                if (target == Hole)
                {
                    Console.WriteLine("YOU'VE FALLEN INTO");
                    Console.WriteLine("ONE OF YOUR OWN HOLES");
                    return;
                }
                if (target == Skeleton)
                {
                    Scared();
                    return;
                }
                Console.WriteLine("THAT WAY'S BLOCKED");
                ShowPrompt(moves);
            }

            board[row, col] = Space;
            row = newRow;
            col = newCol;
            board[row, col] = Player;

            if (holesLeft > 0)
            {
                Console.WriteLine();
                Console.WriteLine("WOULD YOU LIKE TO DIG");
                Console.WriteLine("A HOLE (Y OR N)");
                string? answer = Ask();
                if (answer is null) return;
                if (answer == "Y")
                {
                    holesLeft--;
                    board[lastRow, lastCol] = Hole; // The hole is where you just were
                }
            }

            for (int i = 0; i < 3; i++)
            {
                int r = skeletons[i, 0], c = skeletons[i, 1];
                if (board[r, c + 1] == Player || board[r, c - 1] == Player ||
                    board[r - 1, c] == Player || board[r + 1, c] == Player)
                {
                    Scared();
                    return;
                }
                if (move == "S" && board[r + 1, c] == Space) skeletons[i, 0]++;
                else if (move == "N" && board[r - 1, c] == Space) skeletons[i, 0]--;
                else if (move == "E" && board[r, c + 1] == Space && col > c) skeletons[i, 1]++;
                else if (move == "E" && board[r, c - 1] == Space) skeletons[i, 1]--;
                else continue; // This skeleton stays where it is
                board[r, c] = Space;
            }
        }
    }

    static string? Ask()
    {
        Console.Write("? ");
        return Console.ReadLine()?.Trim().ToUpperInvariant();
    }

    static void ShowPrompt(int moves)
    {
        Console.WriteLine();
        Console.WriteLine($"ENTER MOVE {moves}");
        Console.WriteLine("(YOU CAN GO N,S,E OR W)");
    }

    static void Scared()
    {
        Console.WriteLine("URK! YOU'VE BEEN SCARED");
        Console.WriteLine("TO DEATH BY A SKELETON");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Graveyard` owns the grid and the rules for a step, `Skeleton` knows how to follow you, and `GravediggerGame` runs the moves. The keyboard and the screen hide behind `IPlayerInput` and `IScreen`, so the game never needs to know about them. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same graveyard.

#### Program.cs

```csharp
// Pick a seed to replay the same graveyard: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new GravediggerGame(new Graveyard(random), new ConsoleInput(), new ConsoleScreen());
game.Run();
```

#### GravediggerGame.cs

```csharp
// The game loop: one move, maybe a hole, then the skeletons take their turn.
public class GravediggerGame(Graveyard graveyard, IPlayerInput input, IScreen screen)
{
    private const int TimeLimit = 60;

    public Ending Run()
    {
        Console.WriteLine("GRAVE DIGGER");

        for (int moves = 1; ; moves++)
        {
            screen.Clear();
            if (moves > TimeLimit)
            {
                Console.WriteLine("THE CLOCK'S STRUCK");
                Console.WriteLine("MIDNIGHT");
                Console.WriteLine("AGHHHHH!!!!");
                return Ending.Midnight;
            }
            Console.WriteLine(graveyard.Draw());

            Direction direction;
            while (true)
            {
                ShowPrompt(moves);
                Direction? asked = AskForDirection();
                if (asked is null) return Ending.GaveUp;
                direction = asked.Value;

                switch (graveyard.TryMove(direction))
                {
                    case MoveResult.Free:
                        Console.WriteLine("YOU'RE FREE**");
                        Console.WriteLine($"YOUR PERFORMANCE RATING IS {Rating(moves)}%");
                        return Ending.Free;
                    case MoveResult.FellIntoHole:
                        Console.WriteLine("YOU'VE FALLEN INTO");
                        Console.WriteLine("ONE OF YOUR OWN HOLES");
                        return Ending.FellIntoHole;
                    case MoveResult.Scared:
                        TellAboutSkeleton();
                        return Ending.Scared;
                    case MoveResult.Blocked:
                        Console.WriteLine("THAT WAY'S BLOCKED");
                        continue;
                }
                break; // Moved
            }

            if (graveyard.HolesLeft > 0)
            {
                Console.WriteLine();
                Console.WriteLine("WOULD YOU LIKE TO DIG");
                Console.WriteLine("A HOLE (Y OR N)");

                string? answer = input.AskForLine();
                if (answer is null) return Ending.GaveUp;
                if (answer == "Y") graveyard.DigHole();
            }

            if (graveyard.SkeletonsCatchYou(direction))
            {
                TellAboutSkeleton();
                return Ending.Scared;
            }
        }
    }

    private int Rating(int moves) => (TimeLimit - moves) * (96 + graveyard.HolesLeft) / TimeLimit;

    private static void ShowPrompt(int moves)
    {
        Console.WriteLine();
        Console.WriteLine($"ENTER MOVE {moves}");
        Console.WriteLine("(YOU CAN GO N,S,E OR W)");
    }

    // Keeps asking until it gets N, E, S or W. Returns null when the input ends.
    private Direction? AskForDirection()
    {
        while (true)
        {
            string? line = input.AskForLine();
            if (line is null) return null;

            switch (line)
            {
                case "N": return Direction.North;
                case "E": return Direction.East;
                case "S": return Direction.South;
                case "W": return Direction.West;
            }
        }
    }

    private static void TellAboutSkeleton()
    {
        Console.WriteLine("URK! YOU'VE BEEN SCARED");
        Console.WriteLine("TO DEATH BY A SKELETON");
    }
}
```

#### Graveyard.cs

```csharp
// The graveyard: 10 rows by 20 columns. Row and column 0 are never used, so
// the numbers match the BASIC arrays.
public class Graveyard
{
    public const char Space = ' ', Player = '*', Stone = '+', Hole = 'O', Wall = ':', SkeletonMark = 'X';

    private readonly char[,] cells = new char[12, 22];
    private readonly List<Skeleton> skeletons = [new(4, 19), new(3, 19), new(2, 19)];
    private int row = 2, col = 2;
    private int drawnRow = 2, drawnCol = 2; // Where you stood when the screen was drawn

    public int HolesLeft { get; private set; } = 5;

    public Graveyard(Random random)
    {
        for (int r = 0; r < 12; r++)
            for (int c = 0; c < 22; c++)
                cells[r, c] = Space;
        for (int r = 1; r <= 10; r++)
            cells[r, 1] = cells[r, 20] = Wall;
        for (int c = 1; c <= 20; c++)
            cells[1, c] = cells[10, c] = Wall;
        cells[9, 20] = Space; // The gap in the wall: the way out

        for (int i = 0; i < 20; i++)
            cells[random.Next(2, 9), random.Next(3, 18)] = Stone;
    }

    public char At(int r, int c) => cells[r, c];

    public string Draw()
    {
        foreach (var skeleton in skeletons)
            cells[skeleton.Row, skeleton.Col] = SkeletonMark;
        cells[row, col] = Player;
        drawnRow = row;
        drawnCol = col;

        var lines = new List<string>();
        for (int r = 1; r <= 10; r++)
        {
            var line = new char[20];
            for (int c = 1; c <= 20; c++)
                line[c - 1] = cells[r, c];
            lines.Add(new string(line));
        }
        return string.Join(Environment.NewLine, lines);
    }

    public MoveResult TryMove(Direction direction)
    {
        int newRow = row + (direction == Direction.South ? 1 : 0) - (direction == Direction.North ? 1 : 0);
        int newCol = col + (direction == Direction.East ? 1 : 0) - (direction == Direction.West ? 1 : 0);

        char target = cells[newRow, newCol];
        if (direction == Direction.East && target == Space && col == 19)
            return MoveResult.Free;
        if (target == Hole)
            return MoveResult.FellIntoHole;
        if (target == SkeletonMark)
            return MoveResult.Scared;
        if (target != Space)
            return MoveResult.Blocked;

        cells[row, col] = Space;
        row = newRow;
        col = newCol;
        cells[row, col] = Player;
        return MoveResult.Moved;
    }

    // The hole goes where you stood before your last step
    public void DigHole()
    {
        HolesLeft--;
        cells[drawnRow, drawnCol] = Hole;
    }

    // Moves the skeletons and returns true if one of them has reached you
    public bool SkeletonsCatchYou(Direction youWent)
    {
        foreach (var skeleton in skeletons)
        {
            if (skeleton.IsNextToYou(this))
                return true;

            int oldRow = skeleton.Row, oldCol = skeleton.Col;
            if (skeleton.Follow(this, youWent, col))
                cells[oldRow, oldCol] = Space;
        }
        return false;
    }
}
```

#### Skeleton.cs

```csharp
// A skeleton knows where it is and how it follows you. It never moves on its
// own: it only moves when you step east, north or south.
public class Skeleton(int row, int col)
{
    public int Row { get; private set; } = row;
    public int Col { get; private set; } = col;

    public bool IsNextToYou(Graveyard graveyard) =>
        graveyard.At(Row, Col + 1) == Graveyard.Player ||
        graveyard.At(Row, Col - 1) == Graveyard.Player ||
        graveyard.At(Row - 1, Col) == Graveyard.Player ||
        graveyard.At(Row + 1, Col) == Graveyard.Player;

    // Takes one step if it can, and returns true if it did
    public bool Follow(Graveyard graveyard, Direction youWent, int yourCol)
    {
        if (youWent == Direction.South && graveyard.At(Row + 1, Col) == Graveyard.Space) Row++;
        else if (youWent == Direction.North && graveyard.At(Row - 1, Col) == Graveyard.Space) Row--;
        else if (youWent == Direction.East && graveyard.At(Row, Col + 1) == Graveyard.Space && yourCol > Col) Col++;
        else if (youWent == Direction.East && graveyard.At(Row, Col - 1) == Graveyard.Space) Col--;
        else return false;

        return true;
    }
}
```

#### Direction.cs

```csharp
public enum Direction
{
    North,
    East,
    South,
    West,
}
```

#### MoveResult.cs

```csharp
// What happened when you tried to take a step.
public enum MoveResult
{
    Moved,
    Blocked,      // A wall or a gravestone
    Free,         // You stepped out through the gap in the wall
    FellIntoHole, // One of your own holes
    Scared,       // You walked into a skeleton
}
```

#### Ending.cs

```csharp
public enum Ending
{
    Free,         // Out through the gap in the wall
    FellIntoHole, // Into one of your own holes
    Scared,       // Scared to death by a skeleton
    Midnight,     // More than 60 moves
    GaveUp,       // No more input
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "give me a line, in capitals". Where it comes from
// (keyboard, test, a very nervous grave digger) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    string? AskForLine();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public string? AskForLine()
    {
        Console.Write("? ");
        return Console.ReadLine()?.Trim().ToUpperInvariant();
    }
}
```

#### IScreen.cs

```csharp
// CLS, kept out of the game so a test never has to clear a real terminal.
public interface IScreen
{
    void Clear();
}
```

#### ConsoleScreen.cs

```csharp
public class ConsoleScreen : IScreen
{
    public void Clear() => Console.Write("\x1b[2J\x1b[H"); // Like CLS
}
```

</details>


---

---

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

SPACE, PLAYER, STONE, HOLE, WALL, SKELETON = " ", "*", "+", "O", ":", "X"
TIME_LIMIT = 60


def ask():
    try:
        return input("? ").strip().upper()
    except EOFError:
        return None


def show_prompt(moves):
    print()
    print(f"ENTER MOVE {moves}")
    print("(YOU CAN GO N,S,E OR W)")


def scared():
    print("URK! YOU'VE BEEN SCARED")
    print("TO DEATH BY A SKELETON")


print("GRAVE DIGGER")

# The graveyard is 10 rows by 20 columns. Row and column 0 are never used,
# so the numbers match the BASIC arrays.
board = [[SPACE] * 22 for _ in range(12)]
for row in range(1, 11):
    board[row][1] = board[row][20] = WALL
for col in range(1, 21):
    board[1][col] = board[10][col] = WALL
board[9][20] = SPACE  # The gap in the wall: the way out

for _ in range(20):
    board[random.randint(2, 8)][random.randint(3, 17)] = STONE

row, col = 2, 2                            # You
skeletons = [[4, 19], [3, 19], [2, 19]]    # Row and column of each skeleton
moves = 0
holes_left = 5
last_row, last_col = row, col              # Where you stood when the screen was drawn

while True:
    for skeleton in skeletons:
        board[skeleton[0]][skeleton[1]] = SKELETON
    board[row][col] = PLAYER

    print("\x1b[2J\x1b[H", end="")           # Clear the screen, like CLS
    last_row, last_col = row, col
    moves += 1
    if moves > TIME_LIMIT:
        print("THE CLOCK'S STRUCK")
        print("MIDNIGHT")
        print("AGHHHHH!!!!")
        break
    for line in board[1:11]:
        print("".join(line[1:21]))

    show_prompt(moves)
    while True:
        move = ask()
        if move is None:
            raise SystemExit  # No more input: give up quietly
        if move not in ("N", "E", "S", "W"):
            continue

        new_row = row + (move == "S") - (move == "N")
        new_col = col + (move == "E") - (move == "W")

        if move == "E" and board[new_row][new_col] == SPACE and col == 19:
            print("YOU'RE FREE**")
            print(f"YOUR PERFORMANCE RATING IS {(TIME_LIMIT - moves) * (96 + holes_left) // TIME_LIMIT}%")
            raise SystemExit

        target = board[new_row][new_col]
        if target == SPACE:
            break
        if target == HOLE:
            print("YOU'VE FALLEN INTO")
            print("ONE OF YOUR OWN HOLES")
            raise SystemExit
        if target == SKELETON:
            scared()
            raise SystemExit
        print("THAT WAY'S BLOCKED")
        show_prompt(moves)

    board[row][col] = SPACE
    row, col = new_row, new_col
    board[row][col] = PLAYER

    if holes_left > 0:
        print()
        print("WOULD YOU LIKE TO DIG")
        print("A HOLE (Y OR N)")
        answer = ask()
        if answer is None:
            raise SystemExit
        if answer == "Y":
            holes_left -= 1
            board[last_row][last_col] = HOLE  # The hole is where you just were

    for skeleton in skeletons:
        r, c = skeleton
        if PLAYER in (board[r][c + 1], board[r][c - 1], board[r - 1][c], board[r + 1][c]):
            scared()
            raise SystemExit
        if move == "S" and board[r + 1][c] == SPACE:
            skeleton[0] += 1
        elif move == "N" and board[r - 1][c] == SPACE:
            skeleton[0] -= 1
        elif move == "E" and board[r][c + 1] == SPACE and col > c:
            skeleton[1] += 1
        elif move == "E" and board[r][c - 1] == SPACE:
            skeleton[1] -= 1
        else:
            continue
        board[r][c] = SPACE
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class Gravedigger {
    static final char SPACE = ' ', PLAYER = '*', STONE = '+', HOLE = 'O', WALL = ':', SKELETON = 'X';
    static final int TIME_LIMIT = 60;

    // The graveyard is 10 rows by 20 columns. Row and column 0 are never
    // used, so the numbers match the BASIC arrays.
    static char[][] board = new char[12][22];
    static Scanner keyboard = new Scanner(System.in);

    public static void main(String[] args) {
        Random random = new Random();

        for (char[] line : board)
            java.util.Arrays.fill(line, SPACE);
        for (int r = 1; r <= 10; r++)
            board[r][1] = board[r][20] = WALL;
        for (int c = 1; c <= 20; c++)
            board[1][c] = board[10][c] = WALL;
        board[9][20] = SPACE; // The gap in the wall: the way out

        for (int i = 0; i < 20; i++)
            board[2 + random.nextInt(7)][3 + random.nextInt(15)] = STONE;

        int row = 2, col = 2;                                      // You
        int[][] skeletons = { { 4, 19 }, { 3, 19 }, { 2, 19 } };   // Row and column of each skeleton
        int moves = 0;
        int holesLeft = 5;

        while (true) {
            for (int[] skeleton : skeletons)
                board[skeleton[0]][skeleton[1]] = SKELETON;
            board[row][col] = PLAYER;

            System.out.print("\u001b[2J\u001b[H"); // Clear the screen, like CLS
            int lastRow = row, lastCol = col;       // Where you stood when the screen was drawn
            moves++;
            if (moves > TIME_LIMIT) {
                System.out.println("THE CLOCK'S STRUCK");
                System.out.println("MIDNIGHT");
                System.out.println("AGHHHHH!!!!");
                return;
            }
            for (int r = 1; r <= 10; r++) {
                for (int c = 1; c <= 20; c++)
                    System.out.print(board[r][c]);
                System.out.println();
            }

            showPrompt(moves);
            String move;
            int newRow, newCol;
            while (true) {
                String line = ask();
                if (line == null) return; // No more input: give up quietly
                if (!line.equals("N") && !line.equals("E") && !line.equals("S") && !line.equals("W"))
                    continue;
                move = line;

                newRow = row + (move.equals("S") ? 1 : 0) - (move.equals("N") ? 1 : 0);
                newCol = col + (move.equals("E") ? 1 : 0) - (move.equals("W") ? 1 : 0);

                if (move.equals("E") && board[newRow][newCol] == SPACE && col == 19) {
                    System.out.println("YOU'RE FREE**");
                    int rating = (TIME_LIMIT - moves) * (96 + holesLeft) / TIME_LIMIT;
                    System.out.println("YOUR PERFORMANCE RATING IS " + rating + "%");
                    return;
                }

                char target = board[newRow][newCol];
                if (target == SPACE)
                    break;
                if (target == HOLE) {
                    System.out.println("YOU'VE FALLEN INTO");
                    System.out.println("ONE OF YOUR OWN HOLES");
                    return;
                }
                if (target == SKELETON) {
                    scared();
                    return;
                }
                System.out.println("THAT WAY'S BLOCKED");
                showPrompt(moves);
            }

            board[row][col] = SPACE;
            row = newRow;
            col = newCol;
            board[row][col] = PLAYER;

            if (holesLeft > 0) {
                System.out.println();
                System.out.println("WOULD YOU LIKE TO DIG");
                System.out.println("A HOLE (Y OR N)");
                String answer = ask();
                if (answer == null) return;
                if (answer.equals("Y")) {
                    holesLeft--;
                    board[lastRow][lastCol] = HOLE; // The hole is where you just were
                }
            }

            for (int[] skeleton : skeletons) {
                int r = skeleton[0], c = skeleton[1];
                if (board[r][c + 1] == PLAYER || board[r][c - 1] == PLAYER ||
                    board[r - 1][c] == PLAYER || board[r + 1][c] == PLAYER) {
                    scared();
                    return;
                }
                if (move.equals("S") && board[r + 1][c] == SPACE) skeleton[0]++;
                else if (move.equals("N") && board[r - 1][c] == SPACE) skeleton[0]--;
                else if (move.equals("E") && board[r][c + 1] == SPACE && col > c) skeleton[1]++;
                else if (move.equals("E") && board[r][c - 1] == SPACE) skeleton[1]--;
                else continue; // This skeleton stays where it is
                board[r][c] = SPACE;
            }
        }
    }

    static String ask() {
        System.out.print("? ");
        System.out.flush();
        if (!keyboard.hasNextLine()) return null;
        return keyboard.nextLine().trim().toUpperCase();
    }

    static void showPrompt(int moves) {
        System.out.println();
        System.out.println("ENTER MOVE " + moves);
        System.out.println("(YOU CAN GO N,S,E OR W)");
    }

    static void scared() {
        System.out.println("URK! YOU'VE BEEN SCARED");
        System.out.println("TO DEATH BY A SKELETON");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same graveyard.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same graveyard: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        GravediggerGame game = new GravediggerGame(new Graveyard(random), new ConsoleInput(), new ConsoleScreen());
        game.run();
    }
}
```

#### GravediggerGame.java

```java
import java.util.Optional;

// The game loop: one move, maybe a hole, then the skeletons take their turn.
public class GravediggerGame {
    private static final int TIME_LIMIT = 60;

    private final Graveyard graveyard;
    private final PlayerInput input;
    private final Screen screen;

    public GravediggerGame(Graveyard graveyard, PlayerInput input, Screen screen) {
        this.graveyard = graveyard;
        this.input = input;
        this.screen = screen;
    }

    public Ending run() {
        System.out.println("GRAVE DIGGER");

        for (int moves = 1; ; moves++) {
            screen.clear();
            if (moves > TIME_LIMIT) {
                System.out.println("THE CLOCK'S STRUCK");
                System.out.println("MIDNIGHT");
                System.out.println("AGHHHHH!!!!");
                return Ending.MIDNIGHT;
            }
            System.out.println(graveyard.draw());

            Direction direction;
            while (true) {
                showPrompt(moves);
                Optional<Direction> asked = askForDirection();
                if (asked.isEmpty()) return Ending.GAVE_UP;
                direction = asked.get();

                MoveResult result = graveyard.tryMove(direction);
                if (result == MoveResult.FREE) {
                    System.out.println("YOU'RE FREE**");
                    System.out.println("YOUR PERFORMANCE RATING IS " + rating(moves) + "%");
                    return Ending.FREE;
                }
                if (result == MoveResult.FELL_INTO_HOLE) {
                    System.out.println("YOU'VE FALLEN INTO");
                    System.out.println("ONE OF YOUR OWN HOLES");
                    return Ending.FELL_INTO_HOLE;
                }
                if (result == MoveResult.SCARED) {
                    tellAboutSkeleton();
                    return Ending.SCARED;
                }
                if (result == MoveResult.MOVED)
                    break;
                System.out.println("THAT WAY'S BLOCKED");
            }

            if (graveyard.getHolesLeft() > 0) {
                System.out.println();
                System.out.println("WOULD YOU LIKE TO DIG");
                System.out.println("A HOLE (Y OR N)");

                Optional<String> answer = input.askForLine();
                if (answer.isEmpty()) return Ending.GAVE_UP;
                if (answer.get().equals("Y")) graveyard.digHole();
            }

            if (graveyard.skeletonsCatchYou(direction)) {
                tellAboutSkeleton();
                return Ending.SCARED;
            }
        }
    }

    private int rating(int moves) {
        return (TIME_LIMIT - moves) * (96 + graveyard.getHolesLeft()) / TIME_LIMIT;
    }

    private static void showPrompt(int moves) {
        System.out.println();
        System.out.println("ENTER MOVE " + moves);
        System.out.println("(YOU CAN GO N,S,E OR W)");
    }

    // Keeps asking until it gets N, E, S or W. Empty when the input ends.
    private Optional<Direction> askForDirection() {
        while (true) {
            Optional<String> line = input.askForLine();
            if (line.isEmpty()) return Optional.empty();

            switch (line.get()) {
                case "N": return Optional.of(Direction.NORTH);
                case "E": return Optional.of(Direction.EAST);
                case "S": return Optional.of(Direction.SOUTH);
                case "W": return Optional.of(Direction.WEST);
                default: break;
            }
        }
    }

    private static void tellAboutSkeleton() {
        System.out.println("URK! YOU'VE BEEN SCARED");
        System.out.println("TO DEATH BY A SKELETON");
    }
}
```

#### Graveyard.java

```java
import java.util.List;
import java.util.Random;

// The graveyard: 10 rows by 20 columns. Row and column 0 are never used, so
// the numbers match the BASIC arrays.
public class Graveyard {
    public static final char SPACE = ' ', PLAYER = '*', STONE = '+', HOLE = 'O', WALL = ':', SKELETON_MARK = 'X';

    private final char[][] cells = new char[12][22];
    private final List<Skeleton> skeletons = List.of(new Skeleton(4, 19), new Skeleton(3, 19), new Skeleton(2, 19));
    private int row = 2, col = 2;
    private int drawnRow = 2, drawnCol = 2; // Where you stood when the screen was drawn
    private int holesLeft = 5;

    public Graveyard(Random random) {
        for (char[] line : cells)
            java.util.Arrays.fill(line, SPACE);
        for (int r = 1; r <= 10; r++)
            cells[r][1] = cells[r][20] = WALL;
        for (int c = 1; c <= 20; c++)
            cells[1][c] = cells[10][c] = WALL;
        cells[9][20] = SPACE; // The gap in the wall: the way out

        for (int i = 0; i < 20; i++)
            cells[2 + random.nextInt(7)][3 + random.nextInt(15)] = STONE;
    }

    public int getHolesLeft() { return holesLeft; }

    public char at(int r, int c) { return cells[r][c]; }

    public String draw() {
        for (Skeleton skeleton : skeletons)
            cells[skeleton.getRow()][skeleton.getCol()] = SKELETON_MARK;
        cells[row][col] = PLAYER;
        drawnRow = row;
        drawnCol = col;

        StringBuilder text = new StringBuilder();
        for (int r = 1; r <= 10; r++) {
            text.append(new String(cells[r], 1, 20));
            if (r < 10) text.append(System.lineSeparator());
        }
        return text.toString();
    }

    public MoveResult tryMove(Direction direction) {
        int newRow = row + (direction == Direction.SOUTH ? 1 : 0) - (direction == Direction.NORTH ? 1 : 0);
        int newCol = col + (direction == Direction.EAST ? 1 : 0) - (direction == Direction.WEST ? 1 : 0);

        char target = cells[newRow][newCol];
        if (direction == Direction.EAST && target == SPACE && col == 19)
            return MoveResult.FREE;
        if (target == HOLE)
            return MoveResult.FELL_INTO_HOLE;
        if (target == SKELETON_MARK)
            return MoveResult.SCARED;
        if (target != SPACE)
            return MoveResult.BLOCKED;

        cells[row][col] = SPACE;
        row = newRow;
        col = newCol;
        cells[row][col] = PLAYER;
        return MoveResult.MOVED;
    }

    // The hole goes where you stood before your last step
    public void digHole() {
        holesLeft--;
        cells[drawnRow][drawnCol] = HOLE;
    }

    // Moves the skeletons and returns true if one of them has reached you
    public boolean skeletonsCatchYou(Direction youWent) {
        for (Skeleton skeleton : skeletons) {
            if (skeleton.isNextToYou(this))
                return true;

            int oldRow = skeleton.getRow(), oldCol = skeleton.getCol();
            if (skeleton.follow(this, youWent, col))
                cells[oldRow][oldCol] = SPACE;
        }
        return false;
    }
}
```

#### Skeleton.java

```java
// A skeleton knows where it is and how it follows you. It never moves on its
// own: it only moves when you step east, north or south.
public class Skeleton {
    private int row;
    private int col;

    public Skeleton(int row, int col) {
        this.row = row;
        this.col = col;
    }

    public int getRow() { return row; }
    public int getCol() { return col; }

    public boolean isNextToYou(Graveyard graveyard) {
        return graveyard.at(row, col + 1) == Graveyard.PLAYER
            || graveyard.at(row, col - 1) == Graveyard.PLAYER
            || graveyard.at(row - 1, col) == Graveyard.PLAYER
            || graveyard.at(row + 1, col) == Graveyard.PLAYER;
    }

    // Takes one step if it can, and returns true if it did
    public boolean follow(Graveyard graveyard, Direction youWent, int yourCol) {
        if (youWent == Direction.SOUTH && graveyard.at(row + 1, col) == Graveyard.SPACE) row++;
        else if (youWent == Direction.NORTH && graveyard.at(row - 1, col) == Graveyard.SPACE) row--;
        else if (youWent == Direction.EAST && graveyard.at(row, col + 1) == Graveyard.SPACE && yourCol > col) col++;
        else if (youWent == Direction.EAST && graveyard.at(row, col - 1) == Graveyard.SPACE) col--;
        else return false;

        return true;
    }
}
```

#### Direction.java

```java
public enum Direction {
    NORTH,
    EAST,
    SOUTH,
    WEST
}
```

#### MoveResult.java

```java
// What happened when you tried to take a step.
public enum MoveResult {
    MOVED,
    BLOCKED,        // A wall or a gravestone
    FREE,           // You stepped out through the gap in the wall
    FELL_INTO_HOLE, // One of your own holes
    SCARED          // You walked into a skeleton
}
```

#### Ending.java

```java
public enum Ending {
    FREE,           // Out through the gap in the wall
    FELL_INTO_HOLE, // Into one of your own holes
    SCARED,         // Scared to death by a skeleton
    MIDNIGHT,       // More than 60 moves
    GAVE_UP         // No more input
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "give me a line, in capitals". Where it comes from
// (keyboard, test, a very nervous grave digger) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<String> askForLine();
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<String> askForLine() {
        System.out.print("? ");
        System.out.flush();

        if (!scanner.hasNextLine())
            return Optional.empty();

        return Optional.of(scanner.nextLine().trim().toUpperCase());
    }
}
```

#### Screen.java

```java
// CLS, kept out of the game so a test never has to clear a real terminal.
public interface Screen {
    void clear();
}
```

#### ConsoleScreen.java

```java
public class ConsoleScreen implements Screen {
    @Override
    public void clear() {
        System.out.print("\u001b[2J\u001b[H"); // Like CLS
    }
}
```

</details>


---

---

---

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <string>
#include <random>
#include <cctype>
using namespace std;

const char SPACE = ' ', PLAYER = '*', STONE = '+', HOLE = 'O', WALL = ':', SKELETON = 'X';
const int TIME_LIMIT = 60;

// The graveyard is 10 rows by 20 columns. Row and column 0 are never
// used, so the numbers match the BASIC arrays.
char board[12][22];

bool ask(string& answer)
{
    cout << "? " << flush;
    if (!getline(cin, answer)) return false;
    size_t first = answer.find_first_not_of(" \t\r");
    size_t last = answer.find_last_not_of(" \t\r");
    answer = first == string::npos ? "" : answer.substr(first, last - first + 1);
    for (char& ch : answer) ch = toupper(static_cast<unsigned char>(ch));
    return true;
}

void showPrompt(int moves)
{
    cout << "\nENTER MOVE " << moves << "\n(YOU CAN GO N,S,E OR W)\n";
}

void scared()
{
    cout << "URK! YOU'VE BEEN SCARED\nTO DEATH BY A SKELETON\n";
}

int main()
{
    random_device device;
    mt19937 random(device());

    for (auto& line : board)
        for (char& cell : line)
            cell = SPACE;
    for (int r = 1; r <= 10; r++)
        board[r][1] = board[r][20] = WALL;
    for (int c = 1; c <= 20; c++)
        board[1][c] = board[10][c] = WALL;
    board[9][20] = SPACE; // The gap in the wall: the way out

    for (int i = 0; i < 20; i++)
        board[uniform_int_distribution<int>(2, 8)(random)][uniform_int_distribution<int>(3, 17)(random)] = STONE;

    int row = 2, col = 2;                                      // You
    int skeletons[3][2] = { { 4, 19 }, { 3, 19 }, { 2, 19 } }; // Row and column of each skeleton
    int moves = 0;
    int holesLeft = 5;

    while (true)
    {
        for (auto& skeleton : skeletons)
            board[skeleton[0]][skeleton[1]] = SKELETON;
        board[row][col] = PLAYER;

        cout << "\x1b[2J\x1b[H"; // Clear the screen, like CLS
        int lastRow = row, lastCol = col; // Where you stood when the screen was drawn
        moves++;
        if (moves > TIME_LIMIT)
        {
            cout << "THE CLOCK'S STRUCK\nMIDNIGHT\nAGHHHHH!!!!\n";
            return 0;
        }
        for (int r = 1; r <= 10; r++)
        {
            for (int c = 1; c <= 20; c++)
                cout << board[r][c];
            cout << "\n";
        }

        showPrompt(moves);
        string move;
        int newRow, newCol;
        while (true)
        {
            if (!ask(move)) return 0; // No more input: give up quietly
            if (move != "N" && move != "E" && move != "S" && move != "W")
                continue;

            newRow = row + (move == "S") - (move == "N");
            newCol = col + (move == "E") - (move == "W");

            if (move == "E" && board[newRow][newCol] == SPACE && col == 19)
            {
                cout << "YOU'RE FREE**\n";
                int rating = (TIME_LIMIT - moves) * (96 + holesLeft) / TIME_LIMIT;
                cout << "YOUR PERFORMANCE RATING IS " << rating << "%\n";
                return 0;
            }

            char target = board[newRow][newCol];
            if (target == SPACE)
                break;
            if (target == HOLE)
            {
                cout << "YOU'VE FALLEN INTO\nONE OF YOUR OWN HOLES\n";
                return 0;
            }
            if (target == SKELETON)
            {
                scared();
                return 0;
            }
            cout << "THAT WAY'S BLOCKED\n";
            showPrompt(moves);
        }

        board[row][col] = SPACE;
        row = newRow;
        col = newCol;
        board[row][col] = PLAYER;

        if (holesLeft > 0)
        {
            cout << "\nWOULD YOU LIKE TO DIG\nA HOLE (Y OR N)\n";
            string answer;
            if (!ask(answer)) return 0;
            if (answer == "Y")
            {
                holesLeft--;
                board[lastRow][lastCol] = HOLE; // The hole is where you just were
            }
        }

        for (auto& skeleton : skeletons)
        {
            int r = skeleton[0], c = skeleton[1];
            if (board[r][c + 1] == PLAYER || board[r][c - 1] == PLAYER ||
                board[r - 1][c] == PLAYER || board[r + 1][c] == PLAYER)
            {
                scared();
                return 0;
            }
            if (move == "S" && board[r + 1][c] == SPACE) skeleton[0]++;
            else if (move == "N" && board[r - 1][c] == SPACE) skeleton[0]--;
            else if (move == "E" && board[r][c + 1] == SPACE && col > c) skeleton[1]++;
            else if (move == "E" && board[r][c - 1] == SPACE) skeleton[1]--;
            else continue; // This skeleton stays where it is
            board[r][c] = SPACE;
        }
    }
}
```

</details>

---

## Explanation

You are `*` in a graveyard of 10 rows by 20 columns. You start in the top left corner, three skeletons (`X`) wait in the right-hand column, and 20 gravestones (`+`) are scattered across the middle. The only way out is the gap in the wall on row 9, on the right.

Every move you type `N`, `S`, `E` or `W`. A move into a wall or a gravestone is "blocked" and does not cost anything, because the program jumps back to the `INPUT` without counting. Step into a skeleton or one of your own holes and the game is over. After each move you may dig a hole (at most five). The hole is dug on the square you just left, because the program remembers where you stood when the screen was drawn (`R` and `S`). You have 60 moves until midnight.

A few things about the original:

- Skeletons only move when you go north, south or east. Walk west and they stand still.
- A skeleton can only step onto an empty square. That means your holes never swallow a skeleton, they only get in its way. The story says you trap them, but the listing does not.
- A skeleton next to you ends the game before it moves. That is the check on lines 1140 to 1170.
- The rating is `INT((60-W)/60*(96+X))`. `W` is the move number and `X` is the number of holes you have left, so the fewer moves you use and the fewer holes you dig, the higher it gets.
- The book's listing is the ZX81 listing and the lines marked with symbols are conversions for other computers, so there are no extra ZX81 lines to add.
- Line 140 sets `C=CODE("O")` for the holes. In the scan the letter looks like a capital O, and the story calls it `0`. We use the letter.

---

## Challenges

1. **More Skeletons** – Add extra enemies for higher difficulty.
2. **Fatigue System** – Reduce movement speed after digging holes.
3. **Night Mode** – Randomly hide parts of the graveyard each turn.
4. **Treasure Graves** – Occasionally hide rewards under gravestones.
5. **Skeleton Intelligence** – Make skeletons move strategically toward you.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
