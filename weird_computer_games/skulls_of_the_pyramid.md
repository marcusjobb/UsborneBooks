# Skulls of the Pyramid

**Book**: _[Weird Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTb2VxczM3WGNBLUE/view?resourcekey=0-j1yS0V3ZGPVB-DbKtMQw8Q)_   
**Author**: [Usborne Publishing](https://usborne.com/row/books/computer-and-coding-books)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

A mind without a body, that's all you've been since that terrible accident all those years ago, during the building of the Pyramid. It takes all your mental energy to satisfy the Evil Spirit Master's demands. Every day he forces a number into your mind. You must will skulls to fall off the Pyramid onto the numbered stones below, in an attempt to score that number.

Press `1`, `2`, `3` or `4` to release a skull. You must use five skulls each go, no more and no less. Score the right number and rid yourself of the Curse of the Pyramid.

## Pseudocode

```plaintext
SET rating = 0
LOOP
    SET target = random 10 to 39
    PRINT "YOU ARE REQUIRED TO GET", target
    DRAW the pyramid with the numbers 1-4 on top and 1-9 below
    SET score = 0
    FOR skull FROM 1 TO 5
        REPEAT ask for a row until it is 1, 2, 3 or 4
        SET x = 6 + 2 * row, y = 3, flag = 0
        REPEAT
            SHOW the skull at x, y and wait
            REMOVE the skull
            IF flag = 0 AND y < 13 THEN
                SET x = x + random step of -1 or +1
            END IF
            SET y = y + 1
            SET flag = 1 - flag
        UNTIL y = 14
        SET score = score + (x - 1) / 2
        PRINT skull number and score
    END FOR
    SET difference = ABS(score - target)
    SET rating = rating + difference
    PRINT "YOUR RATING IS NOW", rating
    IF difference <= 1 THEN
        PRINT "AND YOU CAN GO FREE!"
        STOP
    END IF
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    A[Start: rating = 0] --> B[Pick target 10-39 and show it]
    B --> C[Draw the pyramid]
    C --> D[score = 0, skull = 1]
    D --> E[Ask for row 1-4 until valid]
    E --> F[Skull starts at the top of that row]
    F --> G[Show skull, wait, remove it]
    G --> H{Bounce allowed?}
    H -->|Yes| I[Move one column left or right]
    H -->|No| J[Stay in the column]
    I --> K[Move down one row]
    J --> K
    K --> L{Reached the bottom?}
    L -->|No| G
    L -->|Yes| M[Add the column to score]
    M --> N{Five skulls used?}
    N -->|No| E
    N -->|Yes| O[difference = score - target, rating += difference]
    O --> P{Difference 1 or less?}
    P -->|Yes| Q[AND YOU CAN GO FREE!]
    P -->|No| B
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 LET TS=0:LET I$="0":LET SP=3
20 LET N=INT(RND(1)*30)+10
30 CLS:PRINT
40 PRINT "SKULLS OF THE PYRAMIDS"
50 PRINT
60 PRINT "YOU ARE REQUIRED"
70 PRINT "TO GET ";N:PRINT
80 LET K=3000:GOSUB 540
90 CLS:LET Y=2
100 FOR I=1 TO 4
110 LET A$=STR$(I):LET X=6+2*I
120 GOSUB 560
130 NEXT I
140 LET A$="^":FOR I=1 TO 5
150 LET Y=2+2*I
160 FOR J=1 TO I+3
170 LET X=7-I+2*J
180 GOSUB 560
190 NEXT J
200 NEXT I
210 LET Y=14
220 FOR I=1 TO 9:LET A$=STR$(I)
230 LET X=1+2*I:GOSUB 560
240 NEXT I
250 LET S=0
260 FOR I=1 TO 5
270 LET A$="CHOOSE ROW"
280 LET X=0:LET Y=0:GOSUB 560
290 LET I$=INKEY$
300 IF I$="" THEN GOTO 290
310 LET R=VAL(I$)
320 IF R<1 OR R>4 THEN GOTO 290
330 LET Y=3:LET K=400:LET X=6+2*R
340 LET F=0
350 LET A$="O"
360 GOSUB 560
370 GOSUB 540
380 LET A$=" ":GOSUB 560
390 IF F=0 AND Y<13 THEN LET X=X+SGN(RND(1)-.5)
400 LET Y=Y+1:LET F=1-F
410 IF Y<14 THEN GOTO 350
420 LET S=S+(X-1)/2
430 LET X=15:LET Y=0
440 LET A$=STR$(I)+":"+STR$(S)
450 GOSUB 560
460 NEXT I
470 LET K=1000:GOSUB 540
480 LET D=ABS(S-N):LET TS=TS+D
490 CLS:PRINT:PRINT
500 PRINT "YOUR RATING IS NOW ";TS
510 IF D>1 THEN LET K=3000:GOSUB 540:GOTO 20
520 PRINT "AND YOU CAN GO FREE!"
530 STOP
540 FOR T=1 TO K STEP SP:NEXT T
550 RETURN
560 PRINT TAB(X,Y);A$
570 RETURN
```

</details>

## Modern Implementations

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Globalization;

const int SP = 3; // line 10: increase to speed up the program

var random = new Random();
int totalScore = 0; // TS, the rating, sum of all the misses

while (true)
{
    int target = (int)(random.NextDouble() * 30) + 10; // line 20: between 10 and 39

    ClearScreen();
    Console.WriteLine();
    Console.WriteLine("SKULLS OF THE PYRAMIDS");
    Console.WriteLine();
    Console.WriteLine("YOU ARE REQUIRED");
    Console.WriteLine($"TO GET {target.ToString(CultureInfo.InvariantCulture)}");
    Console.WriteLine();
    Pause(3000);

    // Lines 90-240: draw the pyramid with the numbers on top and at the bottom
    ClearScreen();
    for (int i = 1; i <= 4; i++)
        PrintAt(6 + 2 * i, 2, i.ToString(CultureInfo.InvariantCulture));
    for (int i = 1; i <= 5; i++)
        for (int j = 1; j <= i + 3; j++)
            PrintAt(7 - i + 2 * j, 2 + 2 * i, "^");
    for (int i = 1; i <= 9; i++)
        PrintAt(1 + 2 * i, 14, i.ToString(CultureInfo.InvariantCulture));

    int score = 0;
    for (int skull = 1; skull <= 5; skull++)
    {
        PrintAt(0, 0, "CHOOSE ROW");
        int? row = ReadRow();
        if (row is null) return; // No more input: give up quietly

        int x = 6 + 2 * row.Value;
        int y = 3;
        int flag = 0; // F, 1 when the previous move was a sideways bounce
        do
        {
            PrintAt(x, y, "O"); // lines 350-370: show the skull and wait
            Pause(400);
            PrintAt(x, y, " "); // line 380: remove the skull
            if (flag == 0 && y < 13) // line 390: bounce left or right
                x += Math.Sign(random.NextDouble() - 0.5);
            y++;
            flag = 1 - flag;
        } while (y < 14);

        score += (int)Math.Floor((x - 1) / 2.0); // line 420: the column the skull ended in
        PrintAt(15, 0, $"{skull}:{score}");
    }

    Pause(1000);
    int difference = Math.Abs(score - target);
    totalScore += difference;

    ClearScreen();
    Console.WriteLine();
    Console.WriteLine();
    Console.WriteLine($"YOUR RATING IS NOW {totalScore}");
    if (difference > 1)
    {
        Pause(3000);
        continue; // line 510: go back for another go
    }
    Console.WriteLine("AND YOU CAN GO FREE!");
    break;
}

// Lines 560-570: print text at column x, row y (counted from 0)
static void PrintAt(int x, int y, string text)
{
    Console.Write($"\u001b[{y + 1};{x + 1}H{text}");
    Console.Out.Flush();
}

static void ClearScreen() => Console.Write("\u001b[2J\u001b[H");

// Lines 540-550: the book wastes time counting from 1 to K in steps of SP
static void Pause(int k) => Thread.Sleep(k / SP);

// Lines 290-320: wait for a key from 1 to 4. Returns null when there is no more input.
static int? ReadRow()
{
    while (true)
    {
        Console.Write("> ");
        string? line = Console.ReadLine();
        if (line is null) return null;

        string key = line.Trim();
        if (key.Length > 0 && key[0] >= '1' && key[0] <= '4')
            return key[0] - '0';
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Skull` knows how to roll and bounce down the pyramid, `SkullsGame` keeps the rating and runs the five drops, `Screen` hides the terminal tricks and the keyboard hides behind `IPlayerInput`. Fifty-odd lines of BASIC became six files, because code that is easy to change is worth a few extra files.

Run it with `dotnet run`, or `dotnet run -- 5` to replay a game where the right choice of rows frees you on the first go. It needs a terminal that understands ANSI codes.

#### Program.cs

```csharp
// Pick a seed to replay the same game: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new SkullsGame(new Screen(), new ConsoleInput(), random);
game.Run();
```

#### SkullsGame.cs

```csharp
// The game loop: get a number from the Evil Spirit Master, drop five skulls,
// and see how far off you were. Be within one and the curse is lifted.
public class SkullsGame(Screen screen, IPlayerInput input, Random random)
{
    private const int SkullsPerGo = 5;

    private int rating; // the sum of all your misses, lower is better

    public void Run()
    {
        while (true)
        {
            int target = random.Next(10, 40);
            ShowTarget(target);
            screen.DrawPyramid();

            int? total = DropSkulls();
            if (total is null) return; // No more input: give up quietly

            screen.Pause(1000);
            int difference = Math.Abs(total.Value - target);
            rating += difference;

            screen.Clear();
            Console.WriteLine();
            Console.WriteLine();
            Console.WriteLine($"YOUR RATING IS NOW {rating}");

            if (difference <= 1)
            {
                Console.WriteLine("AND YOU CAN GO FREE!");
                return;
            }

            screen.Pause(3000); // too far off, go back for another go
        }
    }

    private void ShowTarget(int target)
    {
        screen.Clear();
        Console.WriteLine();
        Console.WriteLine("SKULLS OF THE PYRAMIDS");
        Console.WriteLine();
        Console.WriteLine("YOU ARE REQUIRED");
        Console.WriteLine($"TO GET {target}");
        Console.WriteLine();
        screen.Pause(3000);
    }

    // Returns the total of the five skulls, or null when the input ran out
    private int? DropSkulls()
    {
        int total = 0;
        for (int number = 1; number <= SkullsPerGo; number++)
        {
            screen.PrintAt(0, 0, "CHOOSE ROW");
            int? row = input.AskForRow();
            if (row is null) return null;

            var skull = new Skull(row.Value, random);
            while (!skull.HasLanded)
            {
                screen.PrintAt(skull.X, skull.Y, "O");
                screen.Pause(400);
                screen.PrintAt(skull.X, skull.Y, " ");
                skull.Fall();
            }

            total += skull.Column;
            screen.PrintAt(15, 0, $"{number}:{total}");
        }

        return total;
    }
}
```

#### Skull.cs

```csharp
// A skull rolling down the pyramid. Every other step it bounces
// one column to the left or to the right.
public class Skull(int row, Random random)
{
    private const int FirstStep = 3;
    private const int Bottom = 14;
    private const int LastBounce = 13;

    private bool bouncedLastStep; // the book's flag F

    public int X { get; private set; } = 6 + 2 * row;
    public int Y { get; private set; } = FirstStep;

    public bool HasLanded => Y >= Bottom;

    // The numbers at the bottom sit on odd columns: 1 is at X=3, 2 is at X=5 and so on
    public int Column => (X - 1) / 2;

    public void Fall()
    {
        if (!bouncedLastStep && Y < LastBounce)
            X += Math.Sign(random.NextDouble() - 0.5);

        Y++;
        bouncedLastStep = !bouncedLastStep;
    }
}
```

#### Screen.cs

```csharp
// Everything that touches the terminal: ANSI codes stand in for CLS and TAB(X,Y),
// and Pause stands in for the empty FOR loop the book uses as a timer.
public class Screen
{
    private const int Speed = 3; // the book's SP, increase to speed up the game

    public void Clear() => Console.Write("\u001b[2J\u001b[H");

    // Column x, row y, both counted from 0
    public void PrintAt(int x, int y, string text)
    {
        Console.Write($"\u001b[{y + 1};{x + 1}H{text}");
        Console.Out.Flush();
    }

    public void Pause(int time) => Thread.Sleep(time / Speed);

    public void DrawPyramid()
    {
        Clear();
        for (int number = 1; number <= 4; number++)
            PrintAt(6 + 2 * number, 2, number.ToString());

        for (int level = 1; level <= 5; level++)
            for (int stone = 1; stone <= level + 3; stone++)
                PrintAt(7 - level + 2 * stone, 2 + 2 * level, "^");

        for (int number = 1; number <= 9; number++)
            PrintAt(1 + 2 * number, 14, number.ToString());
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs to know which row to drop the skull from. Where the answer
// comes from (keyboard, test, an unusually patient ghost) is somebody else's problem.
public interface IPlayerInput
{
    // Returns 1 to 4, or null when there is no more input
    int? AskForRow();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    public int? AskForRow()
    {
        while (true)
        {
            Console.Write("> ");
            string? answer = Console.ReadLine();

            if (answer is null)
                return null;

            answer = answer.Trim();

            if (answer.Length > 0 && answer[0] is >= '1' and <= '4')
                return answer[0] - '0';
        }
    }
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
import time

SP = 3  # line 10: increase to speed up the program

def clear_screen():
    print("\033[2J\033[H", end="")

def print_at(x, y, text):
    """Lines 560-570: print text at column x, row y (counted from 0)."""
    print(f"\033[{y + 1};{x + 1}H{text}", end="", flush=True)

def pause(k):
    """Lines 540-550: the book wastes time counting from 1 to K in steps of SP."""
    time.sleep(k / SP / 1000)

def read_row():
    """Lines 290-320: wait for a key from 1 to 4.
    Returns None when there is no more input."""
    while True:
        try:
            line = input("> ")
        except EOFError:
            return None
        key = line.strip()[:1]
        if key in ("1", "2", "3", "4"):
            return int(key)

def sgn(value):
    return (value > 0) - (value < 0)

total_score = 0  # TS, the rating, sum of all the misses

while True:
    target = int(random.random() * 30) + 10  # line 20: between 10 and 39

    clear_screen()
    print()
    print("SKULLS OF THE PYRAMIDS")
    print()
    print("YOU ARE REQUIRED")
    print(f"TO GET {target}")
    print()
    pause(3000)

    # Lines 90-240: draw the pyramid with the numbers on top and at the bottom
    clear_screen()
    for i in range(1, 5):
        print_at(6 + 2 * i, 2, str(i))
    for i in range(1, 6):
        for j in range(1, i + 4):
            print_at(7 - i + 2 * j, 2 + 2 * i, "^")
    for i in range(1, 10):
        print_at(1 + 2 * i, 14, str(i))

    score = 0
    for skull in range(1, 6):
        print_at(0, 0, "CHOOSE ROW")
        row = read_row()
        if row is None:
            sys.exit(0)  # No more input: give up quietly

        x = 6 + 2 * row
        y = 3
        flag = 0  # F, 1 when the previous move was a sideways bounce
        while True:
            print_at(x, y, "O")  # lines 350-370: show the skull and wait
            pause(400)
            print_at(x, y, " ")  # line 380: remove the skull
            if flag == 0 and y < 13:  # line 390: bounce left or right
                x += sgn(random.random() - 0.5)
            y += 1
            flag = 1 - flag
            if y >= 14:
                break

        score += math.floor((x - 1) / 2)  # line 420: the column the skull ended in
        print_at(15, 0, f"{skull}:{score}")

    pause(1000)
    difference = abs(score - target)
    total_score += difference

    clear_screen()
    print()
    print()
    print(f"YOUR RATING IS NOW {total_score}")
    if difference > 1:
        pause(3000)
        continue  # line 510: go back for another go
    print("AND YOU CAN GO FREE!")
    break
```

</details>
<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class Skulls {
    static final int SP = 3; // line 10: increase to speed up the program
    static final Random random = new Random();
    static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        int totalScore = 0; // TS, the rating, sum of all the misses

        while (true) {
            int target = (int) (random.nextDouble() * 30) + 10; // line 20: between 10 and 39

            clearScreen();
            System.out.println();
            System.out.println("SKULLS OF THE PYRAMIDS");
            System.out.println();
            System.out.println("YOU ARE REQUIRED");
            System.out.println("TO GET " + target);
            System.out.println();
            pause(3000);

            // Lines 90-240: draw the pyramid with the numbers on top and at the bottom
            clearScreen();
            for (int i = 1; i <= 4; i++)
                printAt(6 + 2 * i, 2, String.valueOf(i));
            for (int i = 1; i <= 5; i++)
                for (int j = 1; j <= i + 3; j++)
                    printAt(7 - i + 2 * j, 2 + 2 * i, "^");
            for (int i = 1; i <= 9; i++)
                printAt(1 + 2 * i, 14, String.valueOf(i));

            int score = 0;
            for (int skull = 1; skull <= 5; skull++) {
                printAt(0, 0, "CHOOSE ROW");
                int row = readRow();
                if (row == 0) return; // No more input: give up quietly

                int x = 6 + 2 * row;
                int y = 3;
                int flag = 0; // F, 1 when the previous move was a sideways bounce
                do {
                    printAt(x, y, "O"); // lines 350-370: show the skull and wait
                    pause(400);
                    printAt(x, y, " "); // line 380: remove the skull
                    if (flag == 0 && y < 13) // line 390: bounce left or right
                        x += (int) Math.signum(random.nextDouble() - 0.5);
                    y++;
                    flag = 1 - flag;
                } while (y < 14);

                score += Math.floorDiv(x - 1, 2); // line 420: the column the skull ended in
                printAt(15, 0, skull + ":" + score);
            }

            pause(1000);
            int difference = Math.abs(score - target);
            totalScore += difference;

            clearScreen();
            System.out.println();
            System.out.println();
            System.out.println("YOUR RATING IS NOW " + totalScore);
            if (difference > 1) {
                pause(3000);
                continue; // line 510: go back for another go
            }
            System.out.println("AND YOU CAN GO FREE!");
            break;
        }
    }

    // Lines 560-570: print text at column x, row y (counted from 0)
    static void printAt(int x, int y, String text) {
        System.out.print("\u001b[" + (y + 1) + ";" + (x + 1) + "H" + text);
        System.out.flush();
    }

    static void clearScreen() {
        System.out.print("\u001b[2J\u001b[H");
    }

    // Lines 540-550: the book wastes time counting from 1 to K in steps of SP
    static void pause(int k) {
        try {
            Thread.sleep(k / SP);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    // Lines 290-320: wait for a key from 1 to 4. Returns 0 when there is no more input.
    static int readRow() {
        while (true) {
            System.out.print("> ");
            System.out.flush();
            if (!scanner.hasNextLine()) return 0;

            String key = scanner.nextLine().trim();
            if (!key.isEmpty() && key.charAt(0) >= '1' && key.charAt(0) <= '4')
                return key.charAt(0) - '0';
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 5` to replay a game where the right choice of rows frees you on the first go.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same game: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        SkullsGame game = new SkullsGame(new Screen(), new ConsoleInput(), random);
        game.run();
    }
}
```

#### SkullsGame.java

```java
import java.util.OptionalInt;
import java.util.Random;

// The game loop: get a number from the Evil Spirit Master, drop five skulls,
// and see how far off you were. Be within one and the curse is lifted.
public class SkullsGame {
    private static final int SKULLS_PER_GO = 5;

    private final Screen screen;
    private final PlayerInput input;
    private final Random random;
    private int rating; // the sum of all your misses, lower is better

    public SkullsGame(Screen screen, PlayerInput input, Random random) {
        this.screen = screen;
        this.input = input;
        this.random = random;
    }

    public void run() {
        while (true) {
            int target = random.nextInt(10, 40);
            showTarget(target);
            screen.drawPyramid();

            OptionalInt total = dropSkulls();
            if (total.isEmpty()) return; // No more input: give up quietly

            screen.pause(1000);
            int difference = Math.abs(total.getAsInt() - target);
            rating += difference;

            screen.clear();
            System.out.println();
            System.out.println();
            System.out.println("YOUR RATING IS NOW " + rating);

            if (difference <= 1) {
                System.out.println("AND YOU CAN GO FREE!");
                return;
            }

            screen.pause(3000); // too far off, go back for another go
        }
    }

    private void showTarget(int target) {
        screen.clear();
        System.out.println();
        System.out.println("SKULLS OF THE PYRAMIDS");
        System.out.println();
        System.out.println("YOU ARE REQUIRED");
        System.out.println("TO GET " + target);
        System.out.println();
        screen.pause(3000);
    }

    // Returns the total of the five skulls, or empty when the input ran out
    private OptionalInt dropSkulls() {
        int total = 0;
        for (int number = 1; number <= SKULLS_PER_GO; number++) {
            screen.printAt(0, 0, "CHOOSE ROW");
            OptionalInt row = input.askForRow();
            if (row.isEmpty()) return OptionalInt.empty();

            Skull skull = new Skull(row.getAsInt(), random);
            while (!skull.hasLanded()) {
                screen.printAt(skull.x(), skull.y(), "O");
                screen.pause(400);
                screen.printAt(skull.x(), skull.y(), " ");
                skull.fall();
            }

            total += skull.column();
            screen.printAt(15, 0, number + ":" + total);
        }

        return OptionalInt.of(total);
    }
}
```

#### Skull.java

```java
import java.util.Random;

// A skull rolling down the pyramid. Every other step it bounces
// one column to the left or to the right.
public class Skull {
    private static final int FIRST_STEP = 3;
    private static final int BOTTOM = 14;
    private static final int LAST_BOUNCE = 13;

    private final Random random;
    private int x;
    private int y = FIRST_STEP;
    private boolean bouncedLastStep; // the book's flag F

    public Skull(int row, Random random) {
        this.random = random;
        this.x = 6 + 2 * row;
    }

    public int x() { return x; }
    public int y() { return y; }

    public boolean hasLanded() { return y >= BOTTOM; }

    // The numbers at the bottom sit on odd columns: 1 is at x=3, 2 is at x=5 and so on
    public int column() { return (x - 1) / 2; }

    public void fall() {
        if (!bouncedLastStep && y < LAST_BOUNCE)
            x += (int) Math.signum(random.nextDouble() - 0.5);

        y++;
        bouncedLastStep = !bouncedLastStep;
    }
}
```

#### Screen.java

```java
// Everything that touches the terminal: ANSI codes stand in for CLS and TAB(X,Y),
// and pause stands in for the empty FOR loop the book uses as a timer.
public class Screen {
    private static final int SPEED = 3; // the book's SP, increase to speed up the game

    public void clear() {
        System.out.print("\u001b[2J\u001b[H");
    }

    // Column x, row y, both counted from 0
    public void printAt(int x, int y, String text) {
        System.out.print("\u001b[" + (y + 1) + ";" + (x + 1) + "H" + text);
        System.out.flush();
    }

    public void pause(int time) {
        try {
            Thread.sleep(time / SPEED);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    public void drawPyramid() {
        clear();
        for (int number = 1; number <= 4; number++)
            printAt(6 + 2 * number, 2, String.valueOf(number));

        for (int level = 1; level <= 5; level++)
            for (int stone = 1; stone <= level + 3; stone++)
                printAt(7 - level + 2 * stone, 2 + 2 * level, "^");

        for (int number = 1; number <= 9; number++)
            printAt(1 + 2 * number, 14, String.valueOf(number));
    }
}
```

#### PlayerInput.java

```java
import java.util.OptionalInt;

// The game only needs to know which row to drop the skull from. Where the answer
// comes from (keyboard, test, an unusually patient ghost) is somebody else's problem.
public interface PlayerInput {
    // 1 to 4, or empty when there is no more input
    OptionalInt askForRow();
}
```

#### ConsoleInput.java

```java
import java.util.OptionalInt;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public OptionalInt askForRow() {
        while (true) {
            System.out.print("> ");
            System.out.flush();

            if (!scanner.hasNextLine())
                return OptionalInt.empty();

            String answer = scanner.nextLine().trim();

            if (!answer.isEmpty() && answer.charAt(0) >= '1' && answer.charAt(0) <= '4')
                return OptionalInt.of(answer.charAt(0) - '0');
        }
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <chrono>
#include <cmath>
#include <iostream>
#include <random>
#include <string>
#include <thread>

using namespace std;

const int SP = 3; // line 10: increase to speed up the program

mt19937 rng(random_device{}());

// Like RND(1): a number from 0 up to, but not including, 1
double rnd() { return uniform_real_distribution<double>(0.0, 1.0)(rng); }

int sgn(double value) { return (value > 0) - (value < 0); }

// Lines 560-570: print text at column x, row y (counted from 0)
void printAt(int x, int y, const string& text) {
    cout << "\033[" << y + 1 << ";" << x + 1 << "H" << text << flush;
}

void clearScreen() { cout << "\033[2J\033[H"; }

// Lines 540-550: the book wastes time counting from 1 to K in steps of SP
void pause(int k) { this_thread::sleep_for(chrono::milliseconds(k / SP)); }

// Lines 290-320: wait for a key from 1 to 4. Returns 0 when there is no more input.
int readRow() {
    while (true) {
        cout << "> " << flush;
        string line;
        if (!getline(cin, line)) return 0;

        size_t start = line.find_first_not_of(" \t\r");
        if (start == string::npos) continue;

        if (line[start] >= '1' && line[start] <= '4') return line[start] - '0';
    }
}

int main() {
    int totalScore = 0; // TS, the rating, sum of all the misses

    while (true) {
        int target = static_cast<int>(rnd() * 30) + 10; // line 20: between 10 and 39

        clearScreen();
        cout << "\nSKULLS OF THE PYRAMIDS\n\nYOU ARE REQUIRED\nTO GET " << target << "\n\n";
        pause(3000);

        // Lines 90-240: draw the pyramid with the numbers on top and at the bottom
        clearScreen();
        for (int i = 1; i <= 4; i++)
            printAt(6 + 2 * i, 2, to_string(i));
        for (int i = 1; i <= 5; i++)
            for (int j = 1; j <= i + 3; j++)
                printAt(7 - i + 2 * j, 2 + 2 * i, "^");
        for (int i = 1; i <= 9; i++)
            printAt(1 + 2 * i, 14, to_string(i));

        int score = 0;
        for (int skull = 1; skull <= 5; skull++) {
            printAt(0, 0, "CHOOSE ROW");
            int row = readRow();
            if (row == 0) return 0; // No more input: give up quietly

            int x = 6 + 2 * row;
            int y = 3;
            int flag = 0; // F, 1 when the previous move was a sideways bounce
            do {
                printAt(x, y, "O"); // lines 350-370: show the skull and wait
                pause(400);
                printAt(x, y, " "); // line 380: remove the skull
                if (flag == 0 && y < 13) // line 390: bounce left or right
                    x += sgn(rnd() - 0.5);
                y++;
                flag = 1 - flag;
            } while (y < 14);

            score += static_cast<int>(floor((x - 1) / 2.0)); // line 420: the column the skull ended in
            printAt(15, 0, to_string(skull) + ":" + to_string(score));
        }

        pause(1000);
        int difference = abs(score - target);
        totalScore += difference;

        clearScreen();
        cout << "\n\nYOUR RATING IS NOW " << totalScore << "\n";
        if (difference > 1) {
            pause(3000);
            continue; // line 510: go back for another go
        }
        cout << "AND YOU CAN GO FREE!\n";
        break;
    }
}
```

</details>
## Explanation

The book draws everything with `PRINT TAB(X,Y);A$` in the subroutine on line 560, so the whole game is a question of picking the right `X` and `Y`. The pyramid is five rows of `^` (lines 140-200), with the numbers 1 to 4 above it and 1 to 9 below it. A skull starts at `X=6+2*R` on row 3, so your choice of row decides where it starts.

Every skull falls one row at a time. `F` is a flag that flips between 0 and 1, so the skull bounces sideways on every other row (`SGN(RND(1)-.5)` is -1 or +1) and just rolls down in between. It bounces five times (rows 3, 5, 7, 9 and 11), which is why it always ends on an odd `X`, directly above one of the bottom numbers. `(X-1)/2` turns that position into the number it scored. That means one skull scores between 1 and 9, and you steer by starting a little to the left or right of where you want to end up.

After five skulls, `D=ABS(S-N)` is how far you missed. Your rating `TS` adds up all the misses, so lower is better. A miss of 0 or 1 sets you free, otherwise you get a new number and another go. Nothing in the game can end it other than success, so the program has no losing ending.

A few details come straight from the book and are kept on purpose:

- The timer on line 540 is an empty `FOR` loop. The ports sleep for the same proportion instead, `K / SP` milliseconds.
- `TAB(X,Y)` counts from 0, so the ports move the cursor to column `X+1` and row `Y+1` with an ANSI escape code, and `CLS` becomes another one.
- `INKEY$` reads one key without Enter. The ports ask for a line and look at its first character, which must be 1 to 4. Anything else asks again.
- The book's `STR$(I)` would print a leading space on some computers. The ports print `1:12` without one.
- The `^` stones and the `O` skull can be replaced with graphics characters, the book suggests it.
- There is no ZX-81 conversion in the book. The listing is standard BASIC with `TAB(X,Y)`, so a real ZX-81 needs line 560 changed to `PRINT AT Y,X;A$`.

The OOP versions split the same rules into `Skull` (the fall and the bounces), `SkullsGame` (the rating and the five drops) and `Screen` (everything on the terminal). Pass seed `5` to get a game that can be won on the first go.

## Challenges

1. **More Skulls** – The book says you can't work out how to add more skulls each go. Change the five and see what the target numbers should be.
2. **Other Limits** – Change the limits of the number to be scored on line 20, and see how the pyramid can still reach it.
3. **Thuds** – Add a thudding sound each time a skull bumps down a row, and replace the `O` with a graphics character.

## Copyright

These programs are adaptations of the original _Usborne Computer Guides_ published in the 1980s. The books are free to download for personal or educational use from [Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Weird Computer Games](./).
