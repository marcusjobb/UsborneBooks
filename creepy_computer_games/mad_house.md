# Mad House

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

You’re trapped in a weird house where everything moves — even the walls!
If the doorways would just line up for a second, you might escape…

You’ve found a console that seems to control the movements in the house.
Keys **X** and **C** change the direction of the **top** doorway.
Keys **N** and **M** do the same for the **bottom** doorway.
There’s no way to control the **center** one — it moves on its own, and time is running out!

You can hear the phantom footsteps echoing closer and closer.
The counter at the top left of the screen shows how close they are.
If you can’t escape before they reach you...
**...you’ll become just another ghost wandering the Mad House!**

---

## Pseudocode

```plaintext
START
SET footsteps = 240
SET the directions: top doorway moves right, bottom doorway moves left, middle stands still
PUT each doorway at a random position
CLEAR screen

LOOP:
    FOR EACH doorway (at rows 5, 10 and 15):
        DRAW a row of stars
        DRAW the doorway "> <" at its position
    PRINT footsteps at the top left

    IF footsteps is less than 0 THEN
        PRINT "TOO LATE! THE FOOT STEPS HAVE STOPPED." and "ARGHHH!!!"
        END GAME

    IF all three doorways are at the same position THEN
        DRAW an M running down through the doorways
        PRINT "YOU ARE FREE !!"
        END GAME

    IF a key was pressed THEN
        X: top doorway moves left
        C: top doorway moves right
        N: bottom doorway moves left
        M: bottom doorway moves right

    IF footsteps can be divided by 25 THEN
        MOVE the middle doorway a random distance (-10 to 9)
    DECREASE footsteps by 1
    MOVE the top and bottom doorways one step in their direction
    KEEP every doorway inside the screen
END LOOP
```

---

## Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Footsteps 240, set directions, random doorway positions]
    B --> C[Draw the three doorways and the footsteps]
    C --> D{Footsteps below 0?}
    D -->|Yes| E["Print TOO LATE! THE FOOT STEPS HAVE STOPPED"]
    D -->|No| F{All three doorways in line?}
    F -->|Yes| G["Dash through and print YOU ARE FREE"]
    F -->|No| H{Key pressed?}
    H -->|"X, C, N or M"| I[Change the direction of the top or bottom doorway]
    H -->|No key| J
    I --> J{Footsteps divisible by 25?}
    J -->|Yes| K[Move the middle doorway at random]
    J -->|No| L
    K --> L[Footsteps minus 1, move top and bottom doorway, keep them on screen]
    L --> C
    E --> Z([End])
    G --> Z
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 DIM P(3)
20 DIM S(3)
30 CLS
40 PRINT "MAD HOUSE"
50 LET L$=""
60 LET W=31
70 FOR I=1 TO W
80 LET L$=L$+"*"
90 NEXT I
100 LET CT=240
110 LET S(1)=1
120 LET S(3)=-1
130 FOR I=1 TO 3
140 LET P(I)=INT(RND*(W-4)+1)
150 NEXT I
160 CLS
170 FOR I=5 TO 15 STEP 5
180 PRINT AT I,0;L$
190 PRINT AT I,P(I/5);"> <"
200 NEXT I
210 PRINT AT 0,0;CT;"  "
220 IF CT<0 THEN GOTO 450
230 IF P(1)=P(2) AND P(2)=P(3) THEN GOTO 390
240 LET Z$=INKEY$
250 IF Z$="" THEN GOTO 300
260 IF Z$="X" THEN LET S(1)=-1
270 IF Z$="C" THEN LET S(1)=1
280 IF Z$="N" THEN LET S(3)=-1
290 IF Z$="M" THEN LET S(3)=1
300 IF CT/25=INT(CT/25) THEN LET P(2)=P(2)+INT(RND*20)-10
310 LET CT=CT-1
320 LET P(1)=P(1)+S(1)
330 LET P(3)=P(3)+S(3)
340 FOR I=1 TO 3
350 IF P(I)<1 THEN LET P(I)=1
360 IF P(I)>(W-4) THEN LET P(I)=W-4
370 NEXT I
380 GOTO 170
390 LET L=P(1)+1
400 FOR I=1 TO 15
410 PRINT AT I,L;"M"
420 NEXT I
430 PRINT "YOU ARE FREE !!"
440 STOP
450 PRINT "TOO LATE!  THE FOOT STEPS HAVE STOPPED."
460 PRINT "ARGHHH!!!"
470 STOP
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Threading;

class MadHouse
{
    const int Width = 31;         // The width of the screen
    const int FrameDelay = 100;   // Milliseconds per step. A ZX81 was slow all by itself.

    static void Main()
    {
        if (Console.IsInputRedirected)
        {
            Console.WriteLine("MAD HOUSE needs a keyboard. Run it in a terminal.");
            return;
        }

        Random random = new Random();
        string wall = new string('*', Width); // A row of stars, like L$ in the book
        int[] positions = new int[3];         // Where the doorways are
        for (int i = 0; i < 3; i++)
            positions[i] = random.Next(1, Width - 3);
        int[] directions = { 1, 0, -1 };      // Which way they move. The middle one never changes.
        int footsteps = 240;

        Console.Clear();
        while (true)
        {
            for (int i = 0; i < 3; i++)
            {
                int row = (i + 1) * 5;
                At(row, 0, wall);
                At(row, positions[i], "> <");
            }
            At(0, 0, footsteps + "  ");

            if (footsteps < 0)
            {
                At(17, 0, "TOO LATE!  THE FOOT STEPS HAVE STOPPED.");
                At(18, 0, "ARGHHH!!!");
                Console.WriteLine();
                return;
            }

            if (positions[0] == positions[1] && positions[1] == positions[2])
            {
                for (int row = 1; row <= 15; row++) // Dash through the doorways
                {
                    At(row, positions[0] + 1, "M");
                    Thread.Sleep(FrameDelay / 2);
                }
                At(17, 0, "YOU ARE FREE !!");
                Console.WriteLine();
                return;
            }

            while (Console.KeyAvailable)
            {
                switch (char.ToUpperInvariant(Console.ReadKey(true).KeyChar))
                {
                    case 'X': directions[0] = -1; break;
                    case 'C': directions[0] = 1; break;
                    case 'N': directions[2] = -1; break;
                    case 'M': directions[2] = 1; break;
                }
            }

            if (footsteps % 25 == 0) // The middle doorway jumps every 25 footsteps
                positions[1] += random.Next(-10, 10);
            footsteps--;
            positions[0] += directions[0];
            positions[2] += directions[2];
            for (int i = 0; i < 3; i++)
                positions[i] = Math.Clamp(positions[i], 1, Width - 4); // Keep it on the screen

            Thread.Sleep(FrameDelay);
        }
    }

    // Like PRINT AT in BASIC: write text at a row and a column
    static void At(int row, int col, string text)
    {
        Console.SetCursorPosition(col, row);
        Console.Write(text);
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Doorway` knows its position and direction and keeps itself inside the house, `House` owns the three doorways and the footsteps, and `MadHouseGame` draws and listens. The keyboard and the screen hide behind `IKeyboard` and `IScreen`, so the game never needs to know about them. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same house.

#### Program.cs

```csharp
// Pick a seed to replay the same house: dotnet run -- 42
const int FrameDelay = 100; // Milliseconds per step. A ZX81 was slow all by itself.

if (Console.IsInputRedirected)
{
    Console.WriteLine("MAD HOUSE needs a keyboard. Run it in a terminal.");
    return;
}

var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new MadHouseGame(new House(random), new ConsoleKeyboard(), new ConsoleScreen(), FrameDelay);
game.Run();
```

#### MadHouseGame.cs

```csharp
// The game loop: draw the house, listen for keys, let the house move.
public class MadHouseGame(House house, IKeyboard keyboard, IScreen screen, int frameDelay)
{
    public Ending Run()
    {
        screen.Clear();
        while (true)
        {
            Draw();

            if (house.CaughtYou)
            {
                screen.At(17, 0, "TOO LATE!  THE FOOT STEPS HAVE STOPPED.");
                screen.At(18, 0, "ARGHHH!!!");
                Console.WriteLine();
                return Ending.TooLate;
            }

            if (house.IsAligned)
            {
                DashThroughDoorways();
                screen.At(17, 0, "YOU ARE FREE !!");
                Console.WriteLine();
                return Ending.Free;
            }

            while (keyboard.ReadKey() is char key)
                house.Press(key);

            house.Tick();
            screen.Pause(frameDelay);
        }
    }

    private void Draw()
    {
        string wall = new('*', House.Width); // A row of stars, like L$ in the book
        Doorway[] doorways = [house.Top, house.Middle, house.Bottom];
        for (int i = 0; i < doorways.Length; i++)
        {
            int row = (i + 1) * 5;
            screen.At(row, 0, wall);
            screen.At(row, doorways[i].Position, "> <");
        }
        screen.At(0, 0, house.Footsteps + "  ");
    }

    private void DashThroughDoorways()
    {
        for (int row = 1; row <= 15; row++)
        {
            screen.At(row, house.Top.Position + 1, "M");
            screen.Pause(frameDelay / 2);
        }
    }
}
```

#### House.cs

```csharp
// The house: three doorways and the footsteps that are catching up.
public class House
{
    public const int Width = 31;

    private readonly Random random;

    public Doorway Top { get; }
    public Doorway Middle { get; } // Nobody controls this one
    public Doorway Bottom { get; }
    public int Footsteps { get; private set; } = 240;

    public House(Random random)
    {
        this.random = random;
        Top = new Doorway(random.Next(Doorway.Leftmost, Doorway.Rightmost + 1), 1);
        Middle = new Doorway(random.Next(Doorway.Leftmost, Doorway.Rightmost + 1), 0);
        Bottom = new Doorway(random.Next(Doorway.Leftmost, Doorway.Rightmost + 1), -1);
    }

    public bool CaughtYou => Footsteps < 0;

    public bool IsAligned => Top.Position == Middle.Position && Middle.Position == Bottom.Position;

    // X and C steer the top doorway, N and M the bottom one
    public void Press(char key)
    {
        switch (key)
        {
            case 'X': Top.Direction = -1; break;
            case 'C': Top.Direction = 1; break;
            case 'N': Bottom.Direction = -1; break;
            case 'M': Bottom.Direction = 1; break;
        }
    }

    public void Tick()
    {
        if (Footsteps % 25 == 0) // The middle doorway jumps every 25 footsteps
            Middle.Shift(random.Next(-10, 10));
        Footsteps--;
        Top.Step();
        Bottom.Step();
    }
}
```

#### Doorway.cs

```csharp
// A doorway slides left and right, and stays inside the house.
public class Doorway(int position, int direction)
{
    public const int Leftmost = 1;
    public const int Rightmost = House.Width - 4; // A doorway is "> <", three characters wide

    public int Position { get; private set; } = position;
    public int Direction { get; set; } = direction; // -1 left, 1 right, 0 stands still

    public void Shift(int amount) => Position = Math.Clamp(Position + amount, Leftmost, Rightmost);

    public void Step() => Shift(Direction);
}
```

#### Ending.cs

```csharp
public enum Ending
{
    Free,    // All three doorways lined up
    TooLate, // The footsteps caught up
}
```

#### IKeyboard.cs

```csharp
// The game only needs "was a key pressed?". It never waits for one.
public interface IKeyboard
{
    // The next key pressed, in capitals, or null if there is none
    char? ReadKey();
}
```

#### ConsoleKeyboard.cs

```csharp
public class ConsoleKeyboard : IKeyboard
{
    public char? ReadKey() =>
        Console.KeyAvailable ? char.ToUpperInvariant(Console.ReadKey(true).KeyChar) : null;
}
```

#### IScreen.cs

```csharp
// Everything the game does to the screen, so a test never has to wait for it.
public interface IScreen
{
    void Clear();
    void At(int row, int col, string text); // Like PRINT AT in BASIC
    void Pause(int milliseconds);
}
```

#### ConsoleScreen.cs

```csharp
public class ConsoleScreen : IScreen
{
    public void Clear() => Console.Clear();

    public void At(int row, int col, string text)
    {
        Console.SetCursorPosition(col, row);
        Console.Write(text);
    }

    public void Pause(int milliseconds) => Thread.Sleep(milliseconds);
}
```

</details>


---

---

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import os
import random
import sys
import time

WIDTH = 31          # The width of the screen
FRAME_DELAY = 0.1   # Seconds per step. A ZX81 was slow all by itself.
WALL = "*" * WIDTH  # A row of stars, like L$ in the book

try:
    import msvcrt   # Windows
except ImportError:
    msvcrt = None
    import select   # Linux and Mac
    import termios
    import tty


def at(row, col):
    """Move the cursor, like PRINT AT in BASIC."""
    return f"\x1b[{row + 1};{col + 1}H"


def keys_pressed():
    """Every key pressed since last time, in capitals, without waiting."""
    keys = ""
    if msvcrt:
        while msvcrt.kbhit():
            keys += msvcrt.getwch().upper()
    else:
        while select.select([sys.stdin], [], [], 0)[0]:
            keys += os.read(sys.stdin.fileno(), 1).decode(errors="ignore").upper()
    return keys


def play():
    positions = [random.randint(1, WIDTH - 4) for _ in range(3)]  # Where the doorways are
    directions = [1, 0, -1]  # Which way they move. The middle one never changes.
    footsteps = 240

    print("\x1b[2J", end="")  # Clear the screen, like CLS
    while True:
        for i, row in enumerate((5, 10, 15)):
            print(at(row, 0) + WALL + at(row, positions[i]) + "> <", end="")
        print(at(0, 0) + f"{footsteps}  ", end="", flush=True)

        if footsteps < 0:
            print(at(17, 0) + "TOO LATE!  THE FOOT STEPS HAVE STOPPED.")
            print("ARGHHH!!!")
            return

        if positions[0] == positions[1] == positions[2]:
            for row in range(1, 16):  # Dash through the doorways
                print(at(row, positions[0] + 1) + "M", end="", flush=True)
                time.sleep(FRAME_DELAY / 2)
            print(at(17, 0) + "YOU ARE FREE !!")
            return

        for key in keys_pressed():
            if key == "X": directions[0] = -1
            if key == "C": directions[0] = 1
            if key == "N": directions[2] = -1
            if key == "M": directions[2] = 1

        if footsteps % 25 == 0:  # The middle doorway jumps every 25 footsteps
            positions[1] += random.randint(-10, 9)
        footsteps -= 1
        positions[0] += directions[0]
        positions[2] += directions[2]
        for i in range(3):
            positions[i] = max(1, min(WIDTH - 4, positions[i]))  # Keep it on the screen

        time.sleep(FRAME_DELAY)


if not sys.stdin.isatty():
    sys.exit("MAD HOUSE needs a keyboard. Run it in a terminal.")

if msvcrt:
    play()
else:
    settings = termios.tcgetattr(sys.stdin)
    try:
        tty.setcbreak(sys.stdin.fileno())  # Read keys at once, without waiting for Enter
        play()
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.io.IOException;
import java.util.Arrays;
import java.util.Random;

public class MadHouse {
    static final int WIDTH = 31;         // The width of the screen
    static final int FRAME_DELAY = 100;  // Milliseconds per step. A ZX81 was slow all by itself.

    public static void main(String[] args) throws IOException, InterruptedException {
        if (System.console() == null) {
            System.out.println("MAD HOUSE needs a keyboard. Run it in a terminal.");
            return;
        }

        Random random = new Random();
        char[] stars = new char[WIDTH];
        Arrays.fill(stars, '*');
        String wall = new String(stars);          // A row of stars, like L$ in the book
        int[] positions = new int[3];             // Where the doorways are
        for (int i = 0; i < 3; i++)
            positions[i] = 1 + random.nextInt(WIDTH - 4);
        int[] directions = { 1, 0, -1 };          // Which way they move. The middle one never changes.
        int footsteps = 240;

        System.out.print("\u001b[2J"); // Clear the screen, like CLS
        while (true) {
            for (int i = 0; i < 3; i++) {
                int row = (i + 1) * 5;
                at(row, 0, wall);
                at(row, positions[i], "> <");
            }
            at(0, 0, footsteps + "  ");
            at(17, 0, ""); // Park the cursor below the house, where the keys you type will show up

            if (footsteps < 0) {
                at(17, 0, "TOO LATE!  THE FOOT STEPS HAVE STOPPED.");
                System.out.println();
                System.out.println("ARGHHH!!!");
                return;
            }

            if (positions[0] == positions[1] && positions[1] == positions[2]) {
                for (int row = 1; row <= 15; row++) { // Dash through the doorways
                    at(row, positions[0] + 1, "M");
                    Thread.sleep(FRAME_DELAY / 2);
                }
                at(17, 0, "YOU ARE FREE !!");
                System.out.println();
                return;
            }

            // A terminal hands Java its keys when you press Enter, so type for
            // example x and Enter. Everything typed since last time is here.
            while (System.in.available() > 0) {
                switch (Character.toUpperCase((char) System.in.read())) {
                    case 'X': directions[0] = -1; break;
                    case 'C': directions[0] = 1; break;
                    case 'N': directions[2] = -1; break;
                    case 'M': directions[2] = 1; break;
                    default: break;
                }
            }

            if (footsteps % 25 == 0) // The middle doorway jumps every 25 footsteps
                positions[1] += random.nextInt(20) - 10;
            footsteps--;
            positions[0] += directions[0];
            positions[2] += directions[2];
            for (int i = 0; i < 3; i++)
                positions[i] = Math.max(1, Math.min(WIDTH - 4, positions[i])); // Keep it on the screen

            Thread.sleep(FRAME_DELAY);
        }
    }

    // Like PRINT AT in BASIC: write text at a row and a column
    static void at(int row, int col, String text) {
        System.out.print("\u001b[" + (row + 1) + ";" + (col + 1) + "H" + text);
        System.out.flush();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same house. Type a key and press Enter.

#### Main.java

```java
import java.util.Random;

public class Main {
    static final int FRAME_DELAY = 100; // Milliseconds per step. A ZX81 was slow all by itself.

    // Pick a seed to replay the same house: java Main 42
    public static void main(String[] args) {
        if (System.console() == null) {
            System.out.println("MAD HOUSE needs a keyboard. Run it in a terminal.");
            return;
        }

        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        MadHouseGame game = new MadHouseGame(new House(random), new ConsoleKeyboard(), new ConsoleScreen(), FRAME_DELAY);
        game.run();
    }
}
```

#### MadHouseGame.java

```java
import java.util.OptionalInt;

// The game loop: draw the house, listen for keys, let the house move.
public class MadHouseGame {
    private final House house;
    private final Keyboard keyboard;
    private final Screen screen;
    private final int frameDelay;

    public MadHouseGame(House house, Keyboard keyboard, Screen screen, int frameDelay) {
        this.house = house;
        this.keyboard = keyboard;
        this.screen = screen;
        this.frameDelay = frameDelay;
    }

    public Ending run() {
        screen.clear();
        while (true) {
            draw();
            screen.at(17, 0, ""); // Park the cursor below the house, where the keys you type will show up

            if (house.caughtYou()) {
                screen.at(17, 0, "TOO LATE!  THE FOOT STEPS HAVE STOPPED.");
                System.out.println();
                System.out.println("ARGHHH!!!");
                return Ending.TOO_LATE;
            }

            if (house.isAligned()) {
                dashThroughDoorways();
                screen.at(17, 0, "YOU ARE FREE !!");
                System.out.println();
                return Ending.FREE;
            }

            OptionalInt key = keyboard.readKey();
            while (key.isPresent()) {
                house.press((char) key.getAsInt());
                key = keyboard.readKey();
            }

            house.tick();
            screen.pause(frameDelay);
        }
    }

    private void draw() {
        String wall = "*".repeat(House.WIDTH); // A row of stars, like L$ in the book
        Doorway[] doorways = { house.getTop(), house.getMiddle(), house.getBottom() };
        for (int i = 0; i < doorways.length; i++) {
            int row = (i + 1) * 5;
            screen.at(row, 0, wall);
            screen.at(row, doorways[i].getPosition(), "> <");
        }
        screen.at(0, 0, house.getFootsteps() + "  ");
    }

    private void dashThroughDoorways() {
        for (int row = 1; row <= 15; row++) {
            screen.at(row, house.getTop().getPosition() + 1, "M");
            screen.pause(frameDelay / 2);
        }
    }
}
```

#### House.java

```java
import java.util.Random;

// The house: three doorways and the footsteps that are catching up.
public class House {
    public static final int WIDTH = 31;

    private final Random random;
    private final Doorway top;
    private final Doorway middle; // Nobody controls this one
    private final Doorway bottom;
    private int footsteps = 240;

    public House(Random random) {
        this.random = random;
        this.top = new Doorway(randomPosition(), 1);
        this.middle = new Doorway(randomPosition(), 0);
        this.bottom = new Doorway(randomPosition(), -1);
    }

    private int randomPosition() {
        return Doorway.LEFTMOST + random.nextInt(Doorway.RIGHTMOST);
    }

    public Doorway getTop() { return top; }
    public Doorway getMiddle() { return middle; }
    public Doorway getBottom() { return bottom; }
    public int getFootsteps() { return footsteps; }

    public boolean caughtYou() { return footsteps < 0; }

    public boolean isAligned() {
        return top.getPosition() == middle.getPosition() && middle.getPosition() == bottom.getPosition();
    }

    // X and C steer the top doorway, N and M the bottom one
    public void press(char key) {
        switch (key) {
            case 'X': top.setDirection(-1); break;
            case 'C': top.setDirection(1); break;
            case 'N': bottom.setDirection(-1); break;
            case 'M': bottom.setDirection(1); break;
            default: break;
        }
    }

    public void tick() {
        if (footsteps % 25 == 0) // The middle doorway jumps every 25 footsteps
            middle.shift(random.nextInt(20) - 10);
        footsteps--;
        top.step();
        bottom.step();
    }
}
```

#### Doorway.java

```java
// A doorway slides left and right, and stays inside the house.
public class Doorway {
    public static final int LEFTMOST = 1;
    public static final int RIGHTMOST = House.WIDTH - 4; // A doorway is "> <", three characters wide

    private int position;
    private int direction; // -1 left, 1 right, 0 stands still

    public Doorway(int position, int direction) {
        this.position = position;
        this.direction = direction;
    }

    public int getPosition() { return position; }

    public void setDirection(int direction) { this.direction = direction; }

    public void shift(int amount) {
        position = Math.max(LEFTMOST, Math.min(RIGHTMOST, position + amount));
    }

    public void step() { shift(direction); }
}
```

#### Ending.java

```java
public enum Ending {
    FREE,    // All three doorways lined up
    TOO_LATE // The footsteps caught up
}
```

#### Keyboard.java

```java
import java.util.OptionalInt;

// The game only needs "was a key pressed?". It never waits for one.
public interface Keyboard {
    // The next key pressed, in capitals, or empty if there is none
    OptionalInt readKey();
}
```

#### ConsoleKeyboard.java

```java
import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.OptionalInt;

public class ConsoleKeyboard implements Keyboard {
    // A terminal hands Java its keys when you press Enter, so type for
    // example x and Enter.
    @Override
    public OptionalInt readKey() {
        try {
            if (System.in.available() == 0)
                return OptionalInt.empty();
            return OptionalInt.of(Character.toUpperCase((char) System.in.read()));
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }
}
```

#### Screen.java

```java
// Everything the game does to the screen, so a test never has to wait for it.
public interface Screen {
    void clear();
    void at(int row, int col, String text); // Like PRINT AT in BASIC
    void pause(int milliseconds);
}
```

#### ConsoleScreen.java

```java
public class ConsoleScreen implements Screen {
    @Override
    public void clear() {
        System.out.print("\u001b[2J"); // Like CLS
    }

    @Override
    public void at(int row, int col, String text) {
        System.out.print("\u001b[" + (row + 1) + ";" + (col + 1) + "H" + text);
        System.out.flush();
    }

    @Override
    public void pause(int milliseconds) {
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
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
#include <algorithm>
#include <chrono>
#include <cctype>
#include <iostream>
#include <random>
#include <string>
#include <thread>

#ifdef _WIN32
#include <conio.h>
#include <windows.h>
#else
#include <poll.h>
#include <termios.h>
#include <unistd.h>
#endif
using namespace std;

const int WIDTH = 31;                  // The width of the screen
const chrono::milliseconds FRAME_DELAY(100); // A ZX81 was slow all by itself

// Like PRINT AT in BASIC: write text at a row and a column
void at(int row, int col, const string& text)
{
    cout << "\x1b[" << row + 1 << ";" << col + 1 << "H" << text << flush;
}

// The next key pressed, in capitals, or 0 if there is none. Never waits.
char key_pressed()
{
#ifdef _WIN32
    if (_kbhit()) return toupper(_getch());
#else
    pollfd keyboard = { STDIN_FILENO, POLLIN, 0 };
    char key;
    if (poll(&keyboard, 1, 0) > 0 && read(STDIN_FILENO, &key, 1) == 1)
        return toupper(static_cast<unsigned char>(key));
#endif
    return 0;
}

int main()
{
#ifdef _WIN32
    SetConsoleMode(GetStdHandle(STD_OUTPUT_HANDLE), ENABLE_PROCESSED_OUTPUT | ENABLE_VIRTUAL_TERMINAL_PROCESSING);
#else
    if (!isatty(STDIN_FILENO))
    {
        cout << "MAD HOUSE needs a keyboard. Run it in a terminal.\n";
        return 1;
    }
    termios original;
    tcgetattr(STDIN_FILENO, &original);
    termios raw = original;
    raw.c_lflag &= ~(ICANON | ECHO); // Read keys at once, without waiting for Enter
    tcsetattr(STDIN_FILENO, TCSANOW, &raw);
#endif

    random_device device;
    mt19937 random(device());

    string wall(WIDTH, '*');                // A row of stars, like L$ in the book
    int positions[3];                       // Where the doorways are
    for (int& position : positions)
        position = uniform_int_distribution<int>(1, WIDTH - 4)(random);
    int directions[3] = { 1, 0, -1 };       // Which way they move. The middle one never changes.
    int footsteps = 240;

    cout << "\x1b[2J"; // Clear the screen, like CLS
    while (true)
    {
        for (int i = 0; i < 3; i++)
        {
            at((i + 1) * 5, 0, wall);
            at((i + 1) * 5, positions[i], "> <");
        }
        at(0, 0, to_string(footsteps) + "  ");

        if (footsteps < 0)
        {
            at(17, 0, "TOO LATE!  THE FOOT STEPS HAVE STOPPED.\nARGHHH!!!\n");
            break;
        }

        if (positions[0] == positions[1] && positions[1] == positions[2])
        {
            for (int row = 1; row <= 15; row++) // Dash through the doorways
            {
                at(row, positions[0] + 1, "M");
                this_thread::sleep_for(FRAME_DELAY / 2);
            }
            at(17, 0, "YOU ARE FREE !!\n");
            break;
        }

        while (char key = key_pressed())
        {
            if (key == 'X') directions[0] = -1;
            if (key == 'C') directions[0] = 1;
            if (key == 'N') directions[2] = -1;
            if (key == 'M') directions[2] = 1;
        }

        if (footsteps % 25 == 0) // The middle doorway jumps every 25 footsteps
            positions[1] += uniform_int_distribution<int>(-10, 9)(random);
        footsteps--;
        positions[0] += directions[0];
        positions[2] += directions[2];
        for (int& position : positions)
            position = clamp(position, 1, WIDTH - 4); // Keep it on the screen

        this_thread::sleep_for(FRAME_DELAY);
    }

#ifndef _WIN32
    tcsetattr(STDIN_FILENO, TCSANOW, &original); // Give the terminal back as we found it
#endif
    return 0;
}
```

</details>

---

## Explanation

Three doorways, one above the other, slide across the screen. You are the one who has to line them up so you can run straight through.

- **X** and **C** make the top doorway go left or right.
- **N** and **M** do the same for the bottom doorway.
- The middle doorway moves on its own. Every 25 footsteps it jumps a random distance, between 10 steps to the left and 9 to the right.

The footstep counter in the top left corner starts at 240 and counts down every step. If it passes 0 before the doorways line up, the footsteps have caught you.

A few things about the original:

- The doorways never stop. They move one square per step, all the time, and the keys only change *direction*. To line up, you have to time it so that both of yours are at the middle doorway on the same step. That is why it feels like a game of chance.
- `INKEY$` does not wait for a key. If nothing is pressed, the program just carries on. The versions here also read every key waiting in the buffer, not just one per step as in the book.
- `PRINT AT row,column` is how the book places text anywhere on the screen. The conversions use the escape code `ESC [ row ; column H` for the same thing.
- A ZX81 is slow and the speed of the game depended on it. Here `FrameDelay` makes each step take 100 milliseconds, so the whole game lasts about 24 seconds. Change it to make the game easier or harder.
- The book's listing is the ZX81 listing. The lines marked with symbols are conversions for other computers, so there are no extra ZX81 lines to add.
- Java can only read what you type after you press Enter, so in the Java versions you type for example `x` and Enter.
- The game needs a real terminal. If the input comes from a file or a pipe, the program says so and stops.

---

## Challenges

1. **Sound Effects** – Add haunting footsteps and a scream when time runs out.
2. **Speed Mode** – Make the footsteps quicken the longer you play.
3. **Mirror Madness** – Randomly reverse doorway controls for extra chaos.
4. **Escape Counter** – Track how many escapes you manage before failing.
5. **Phantom Door** – Add a fourth, random-moving doorway for experts only.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
