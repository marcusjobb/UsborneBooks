# Missile!

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

In "Missile!", you control three missile bases and must shoot down enemy planes using your missiles. The game stands out by utilizing graphics instead of text, providing an engaging visual experience. Success depends on your ability to judge the height, speed, and trajectory of enemy planes, and timing your missiles effectively.

## Pseudocode

```plaintext
START
place three missiles on their bases at x = 16, 32 and 48
pick a random even height for the plane, 4 to 40
FOR each step x = 1 TO 48:
    move the plane one step to the right
    IF a key is pressed AND missiles are left THEN fire the next missile
    FOR each missile:
        IF fired AND not at the top THEN climb one step
        IF the missile is at the plane's height AND under the plane THEN
            display "HIT" and END
NEXT step
display "MISSED"
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> Init[Missiles on bases, plane at random height]
    Init --> Step[Plane moves one step right]
    Step --> Key{Key pressed and missiles left?}
    Key -->|Yes| Fire[Fire the next missile]
    Key -->|No| Climb[Fired missiles climb one step]
    Fire --> Climb
    Climb --> Hit{Missile at the plane?}
    Hit -->|Yes| Win[HIT]
    Hit -->|No| Edge{Plane at the right edge?}
    Edge -->|No| Step
    Edge -->|Yes| Miss[MISSED]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 DIM Y(3)
30 DIM F(3)
40 LET N=1
50 LET P=INT(RND*19+2)*2
60 FOR I=1 TO 48
70 PLOT I,P
80 PLOT I+1,P
90 UNPLOT I-1,P
100 LET B$=INKEY$
110 IF B$="" OR N>3 THEN GOTO 140
120 LET F(N)=1
130 LET N=N+1
140 FOR J=1 TO 3
150 IF F(J)=0 THEN GOTO 190
160 UNPLOT J*16,Y(J)
170 IF Y(J)=42 THEN GOTO 210
180 LET Y(J)=Y(J)+1
190 PLOT J*16,Y(J)
200 IF P=Y(J) AND (J*16=I OR J*16=I+1) THEN GOTO 260
210 NEXT J
220 NEXT I
230 CLS
240 PRINT "MISSED"
250 STOP
260 CLS
270 PRINT "HIT"
280 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Text;
using System.Threading;

class Missile
{
    const int Width = 50;      // The plane flies from x = 1 to x = 49
    const int Height = 43;     // Missiles climb from y = 0 to y = 42
    const int Top = 42;        // A missile that reaches the top is gone
    const int FrameMs = 100;   // The ZX81 needed about this long per step

    static int firePresses = 0; // Enter presses waiting to be handled

    static void Main()
    {
        Random random = new Random();

        Console.WriteLine("Missile!");
        Console.WriteLine("Shoot down the plane. Press Enter to fire,");
        Console.WriteLine("the left missile first. You have three missiles.");
        Console.Write("Press Enter to start ");
        if (Console.ReadLine() is null) return; // No more input: give up quietly

        // Read Enter presses in the background, so the plane never waits for you
        var reader = new Thread(() =>
        {
            while (Console.ReadLine() is not null)
                Interlocked.Increment(ref firePresses);
        }) { IsBackground = true };
        reader.Start();

        int[] y = new int[4];        // Height of each missile, counted from 1 like the book
        bool[] fired = new bool[4];
        int next = 1;                // The missile that fires next
        int plane = random.Next(2, 21) * 2;

        for (int x = 1; x <= 48; x++)
        {
            if (Interlocked.Exchange(ref firePresses, 0) > 0 && next <= 3)
            {
                fired[next] = true;
                next++;
            }

            bool hit = false;
            for (int j = 1; j <= 3; j++)
            {
                if (fired[j])
                {
                    if (y[j] == Top) continue; // This one flew off the screen
                    y[j]++;
                }
                if (plane == y[j] && (j * 16 == x || j * 16 == x + 1)) hit = true;
            }

            Draw(x, plane, y, fired, 4 - next);
            if (hit)
            {
                Console.WriteLine("HIT");
                return;
            }
            Thread.Sleep(FrameMs);
        }

        Console.WriteLine("MISSED");
    }

    static void Draw(int planeX, int plane, int[] y, bool[] fired, int missilesLeft)
    {
        var screen = new StringBuilder("\u001b[H\u001b[J"); // Move to the top and clear the screen
        for (int row = Height - 1; row >= 0; row--)
        {
            for (int column = 0; column < Width; column++)
            {
                bool isPlane = row == plane && (column == planeX || column == planeX + 1);
                bool isMissile = false;
                for (int j = 1; j <= 3; j++)
                    if (column == j * 16 && row == y[j] && !(fired[j] && y[j] == Top))
                        isMissile = true;

                screen.Append(isPlane ? '=' : isMissile ? '^' : ' ');
            }
            screen.AppendLine();
        }
        screen.AppendLine($"Missiles left: {missilesLeft}");
        Console.Write(screen);
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. The `Plane` flies, each `Missile` climbs on its own, the `Battery` fires them in order, and the `Screen` draws the sky. `MissileGame` runs the clock, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same plane.

#### Program.cs

```csharp
// Pick a seed to replay the same plane: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new MissileGame(Plane.Random(random), new Battery(), new ConsoleInput(), new Screen());
game.Run();
```

#### MissileGame.cs

```csharp
// The game loop: one step of the plane per frame, and the missiles climb.
public class MissileGame(Plane plane, Battery battery, IPlayerInput input, Screen screen)
{
    private const int FrameMs = 100; // The ZX81 needed about this long per step

    public void Run()
    {
        Console.WriteLine("Missile!");
        Console.WriteLine("Shoot down the plane. Press Enter to fire,");
        Console.WriteLine("the left missile first. You have three missiles.");
        if (!input.WaitForStart()) return; // No more input: give up quietly

        while (plane.Fly())
        {
            if (input.FirePressed()) battery.FireNext();
            battery.Climb();

            screen.Draw(plane, battery);
            if (battery.AnyHits(plane))
            {
                Console.WriteLine("HIT");
                return;
            }
            Thread.Sleep(FrameMs);
        }

        Console.WriteLine("MISSED");
    }
}
```

#### Plane.cs

```csharp
// The enemy plane: two pixels wide, flying left to right at one height.
public class Plane
{
    private const int LastX = 48;

    public int X { get; private set; }
    public int Height { get; }

    private Plane(int height)
    {
        Height = height;
    }

    // An even height between 4 and 40, like the book
    public static Plane Random(Random random) => new(random.Next(2, 21) * 2);

    // Moves one step to the right. Returns false when the plane has passed.
    public bool Fly()
    {
        if (X == LastX) return false;
        X++;
        return true;
    }

    public bool Covers(int column) => column == X || column == X + 1;
}
```

#### Missile.cs

```csharp
// One missile. It waits on its base until fired, then climbs one step per frame.
public class Missile(int column)
{
    public const int Top = 42; // A missile that reaches the top is gone

    public int Column { get; } = column;
    public int Height { get; private set; }
    public bool IsFired { get; private set; }
    public bool IsGone => IsFired && Height == Top;

    public void Fire() => IsFired = true;

    public void Climb()
    {
        if (IsFired && !IsGone) Height++;
    }

    public bool Hits(Plane plane) => !IsGone && Height == plane.Height && plane.Covers(Column);
}
```

#### Battery.cs

```csharp
// The three missile bases, fired in order from left to right.
public class Battery
{
    private readonly Missile[] missiles = [new(16), new(32), new(48)];
    private int next = 0;

    public IReadOnlyList<Missile> Missiles => missiles;
    public int MissilesLeft => missiles.Length - next;

    public void FireNext()
    {
        if (next < missiles.Length) missiles[next++].Fire();
    }

    public void Climb()
    {
        foreach (var missile in missiles) missile.Climb();
    }

    public bool AnyHits(Plane plane) => missiles.Any(missile => missile.Hits(plane));
}
```

#### Screen.cs

```csharp
using System.Text;

// Draws the sky: the plane as ==, the missiles as ^.
public class Screen
{
    private const int Width = 50;
    private const int Height = Missile.Top + 1;

    public void Draw(Plane plane, Battery battery)
    {
        var picture = new StringBuilder("\u001b[H\u001b[J"); // Move to the top and clear the screen
        for (int row = Height - 1; row >= 0; row--)
        {
            for (int column = 0; column < Width; column++)
                picture.Append(SymbolAt(column, row, plane, battery));
            picture.AppendLine();
        }
        picture.AppendLine($"Missiles left: {battery.MissilesLeft}");
        Console.Write(picture);
    }

    private static char SymbolAt(int column, int row, Plane plane, Battery battery)
    {
        if (row == plane.Height && plane.Covers(column)) return '=';
        if (battery.Missiles.Any(m => !m.IsGone && m.Column == column && m.Height == row)) return '^';
        return ' ';
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "start?" and "fire?". Where the answers come from
// (keyboard, test, a trigger-happy robot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns false when there is no more input
    bool WaitForStart();

    // True if the player asked to fire since the last frame
    bool FirePressed();
}
```

#### ConsoleInput.cs

```csharp
// Reads Enter presses in the background, so the plane never waits for you.
public class ConsoleInput : IPlayerInput
{
    private int firePresses = 0;

    public bool WaitForStart()
    {
        Console.Write("Press Enter to start ");
        if (Console.ReadLine() is null) return false;

        var reader = new Thread(() =>
        {
            while (Console.ReadLine() is not null)
                Interlocked.Increment(ref firePresses);
        }) { IsBackground = true };
        reader.Start();
        return true;
    }

    public bool FirePressed() => Interlocked.Exchange(ref firePresses, 0) > 0;
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random
import sys
import threading
import time

WIDTH = 50       # The plane flies from x = 1 to x = 49
HEIGHT = 43      # Missiles climb from y = 0 to y = 42
TOP = 42         # A missile that reaches the top is gone
FRAME = 0.1      # The ZX81 needed about this long per step

fire_presses = 0  # Enter presses waiting to be handled
lock = threading.Lock()


def read_presses():
    global fire_presses
    for _ in sys.stdin:
        with lock:
            fire_presses += 1


def take_presses():
    global fire_presses
    with lock:
        presses, fire_presses = fire_presses, 0
    return presses


def draw(plane_x, plane, y, fired, missiles_left):
    screen = ["\x1b[H\x1b[J"]  # Move to the top and clear the screen
    for row in range(HEIGHT - 1, -1, -1):
        line = []
        for column in range(WIDTH):
            is_plane = row == plane and column in (plane_x, plane_x + 1)
            is_missile = any(column == j * 16 and row == y[j] and not (fired[j] and y[j] == TOP)
                             for j in range(1, 4))
            line.append("=" if is_plane else "^" if is_missile else " ")
        screen.append("".join(line) + "\n")
    screen.append(f"Missiles left: {missiles_left}\n")
    print("".join(screen), end="", flush=True)


def main():
    print("Missile!")
    print("Shoot down the plane. Press Enter to fire,")
    print("the left missile first. You have three missiles.")
    try:
        input("Press Enter to start ")
    except EOFError:
        return  # No more input: give up quietly

    # Read Enter presses in the background, so the plane never waits for you
    threading.Thread(target=read_presses, daemon=True).start()

    y = [0] * 4          # Height of each missile, counted from 1 like the book
    fired = [False] * 4
    next_missile = 1     # The missile that fires next
    plane = random.randint(2, 20) * 2

    for x in range(1, 49):
        if take_presses() > 0 and next_missile <= 3:
            fired[next_missile] = True
            next_missile += 1

        hit = False
        for j in range(1, 4):
            if fired[j]:
                if y[j] == TOP:
                    continue  # This one flew off the screen
                y[j] += 1
            if plane == y[j] and (j * 16 == x or j * 16 == x + 1):
                hit = True

        draw(x, plane, y, fired, 4 - next_missile)
        if hit:
            print("HIT")
            return
        time.sleep(FRAME)

    print("MISSED")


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
import java.util.Random;
import java.util.concurrent.atomic.AtomicInteger;

public class Missile {
    static final int WIDTH = 50;      // The plane flies from x = 1 to x = 49
    static final int HEIGHT = 43;     // Missiles climb from y = 0 to y = 42
    static final int TOP = 42;        // A missile that reaches the top is gone
    static final int FRAME_MS = 100;  // The ZX81 needed about this long per step

    static final AtomicInteger firePresses = new AtomicInteger(); // Enter presses waiting to be handled

    public static void main(String[] args) throws InterruptedException {
        Random random = new Random();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));

        System.out.println("Missile!");
        System.out.println("Shoot down the plane. Press Enter to fire,");
        System.out.println("the left missile first. You have three missiles.");
        System.out.print("Press Enter to start ");
        System.out.flush();
        if (readLine(in) == null) return; // No more input: give up quietly

        // Read Enter presses in the background, so the plane never waits for you
        Thread reader = new Thread(() -> {
            while (readLine(in) != null)
                firePresses.incrementAndGet();
        });
        reader.setDaemon(true);
        reader.start();

        int[] y = new int[4];          // Height of each missile, counted from 1 like the book
        boolean[] fired = new boolean[4];
        int next = 1;                  // The missile that fires next
        int plane = random.nextInt(2, 21) * 2;

        for (int x = 1; x <= 48; x++) {
            if (firePresses.getAndSet(0) > 0 && next <= 3) {
                fired[next] = true;
                next++;
            }

            boolean hit = false;
            for (int j = 1; j <= 3; j++) {
                if (fired[j]) {
                    if (y[j] == TOP) continue; // This one flew off the screen
                    y[j]++;
                }
                if (plane == y[j] && (j * 16 == x || j * 16 == x + 1)) hit = true;
            }

            draw(x, plane, y, fired, 4 - next);
            if (hit) {
                System.out.println("HIT");
                return;
            }
            Thread.sleep(FRAME_MS);
        }

        System.out.println("MISSED");
    }

    static String readLine(BufferedReader in) {
        try {
            return in.readLine();
        } catch (IOException e) {
            return null;
        }
    }

    static void draw(int planeX, int plane, int[] y, boolean[] fired, int missilesLeft) {
        StringBuilder screen = new StringBuilder("\u001b[H\u001b[J"); // Move to the top and clear the screen
        for (int row = HEIGHT - 1; row >= 0; row--) {
            for (int column = 0; column < WIDTH; column++) {
                boolean isPlane = row == plane && (column == planeX || column == planeX + 1);
                boolean isMissile = false;
                for (int j = 1; j <= 3; j++)
                    if (column == j * 16 && row == y[j] && !(fired[j] && y[j] == TOP))
                        isMissile = true;

                screen.append(isPlane ? '=' : isMissile ? '^' : ' ');
            }
            screen.append('\n');
        }
        screen.append("Missiles left: ").append(missilesLeft).append('\n');
        System.out.print(screen);
        System.out.flush();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same plane.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same plane: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        MissileGame game = new MissileGame(Plane.random(random), new Battery(), new ConsoleInput(), new Screen());
        game.run();
    }
}
```

#### MissileGame.java

```java
// The game loop: one step of the plane per frame, and the missiles climb.
public class MissileGame {
    private static final int FRAME_MS = 100; // The ZX81 needed about this long per step

    private final Plane plane;
    private final Battery battery;
    private final PlayerInput input;
    private final Screen screen;

    public MissileGame(Plane plane, Battery battery, PlayerInput input, Screen screen) {
        this.plane = plane;
        this.battery = battery;
        this.input = input;
        this.screen = screen;
    }

    public void run() {
        System.out.println("Missile!");
        System.out.println("Shoot down the plane. Press Enter to fire,");
        System.out.println("the left missile first. You have three missiles.");
        if (!input.waitForStart()) return; // No more input: give up quietly

        while (plane.fly()) {
            if (input.firePressed()) battery.fireNext();
            battery.climb();

            screen.draw(plane, battery);
            if (battery.anyHits(plane)) {
                System.out.println("HIT");
                return;
            }
            pause();
        }

        System.out.println("MISSED");
    }

    private static void pause() {
        try {
            Thread.sleep(FRAME_MS);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

#### Plane.java

```java
import java.util.Random;

// The enemy plane: two pixels wide, flying left to right at one height.
public class Plane {
    private static final int LAST_X = 48;

    private final int height;
    private int x = 0;

    private Plane(int height) {
        this.height = height;
    }

    // An even height between 4 and 40, like the book
    public static Plane random(Random random) {
        return new Plane(random.nextInt(2, 21) * 2);
    }

    public int height() {
        return height;
    }

    // Moves one step to the right. Returns false when the plane has passed.
    public boolean fly() {
        if (x == LAST_X) return false;
        x++;
        return true;
    }

    public boolean covers(int column) {
        return column == x || column == x + 1;
    }
}
```

#### Missile.java

```java
// One missile. It waits on its base until fired, then climbs one step per frame.
public class Missile {
    public static final int TOP = 42; // A missile that reaches the top is gone

    private final int column;
    private int height = 0;
    private boolean fired = false;

    public Missile(int column) {
        this.column = column;
    }

    public int column() {
        return column;
    }

    public int height() {
        return height;
    }

    public boolean isGone() {
        return fired && height == TOP;
    }

    public void fire() {
        fired = true;
    }

    public void climb() {
        if (fired && !isGone()) height++;
    }

    public boolean hits(Plane plane) {
        return !isGone() && height == plane.height() && plane.covers(column);
    }
}
```

#### Battery.java

```java
import java.util.List;

// The three missile bases, fired in order from left to right.
public class Battery {
    private final List<Missile> missiles = List.of(new Missile(16), new Missile(32), new Missile(48));
    private int next = 0;

    public List<Missile> missiles() {
        return missiles;
    }

    public int missilesLeft() {
        return missiles.size() - next;
    }

    public void fireNext() {
        if (next < missiles.size()) missiles.get(next++).fire();
    }

    public void climb() {
        missiles.forEach(Missile::climb);
    }

    public boolean anyHits(Plane plane) {
        return missiles.stream().anyMatch(missile -> missile.hits(plane));
    }
}
```

#### Screen.java

```java
// Draws the sky: the plane as ==, the missiles as ^.
public class Screen {
    private static final int WIDTH = 50;
    private static final int HEIGHT = Missile.TOP + 1;

    public void draw(Plane plane, Battery battery) {
        StringBuilder picture = new StringBuilder("\u001b[H\u001b[J"); // Move to the top and clear the screen
        for (int row = HEIGHT - 1; row >= 0; row--) {
            for (int column = 0; column < WIDTH; column++)
                picture.append(symbolAt(column, row, plane, battery));
            picture.append('\n');
        }
        picture.append("Missiles left: ").append(battery.missilesLeft()).append('\n');
        System.out.print(picture);
        System.out.flush();
    }

    private static char symbolAt(int column, int row, Plane plane, Battery battery) {
        if (row == plane.height() && plane.covers(column)) return '=';
        boolean missileHere = battery.missiles().stream()
                .anyMatch(m -> !m.isGone() && m.column() == column && m.height() == row);
        return missileHere ? '^' : ' ';
    }
}
```

#### PlayerInput.java

```java
// The game only needs "start?" and "fire?". Where the answers come from
// (keyboard, test, a trigger-happy robot) is somebody else's problem.
public interface PlayerInput {
    // Returns false when there is no more input
    boolean waitForStart();

    // True if the player asked to fire since the last frame
    boolean firePressed();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.concurrent.atomic.AtomicInteger;

// Reads Enter presses in the background, so the plane never waits for you.
public class ConsoleInput implements PlayerInput {
    private final BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
    private final AtomicInteger firePresses = new AtomicInteger();

    @Override
    public boolean waitForStart() {
        System.out.print("Press Enter to start ");
        System.out.flush();
        if (readLine() == null) return false;

        Thread reader = new Thread(() -> {
            while (readLine() != null)
                firePresses.incrementAndGet();
        });
        reader.setDaemon(true);
        reader.start();
        return true;
    }

    @Override
    public boolean firePressed() {
        return firePresses.getAndSet(0) > 0;
    }

    private String readLine() {
        try {
            return in.readLine();
        } catch (IOException e) {
            return null;
        }
    }
}
```

</details>

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <iostream>
#include <cstdlib>
#include <string>
#include <random>
#include <thread>
#include <atomic>
#include <chrono>

using namespace std;

const int WIDTH = 50;      // The plane flies from x = 1 to x = 49
const int HEIGHT = 43;     // Missiles climb from y = 0 to y = 42
const int TOP = 42;        // A missile that reaches the top is gone
const int FRAME_MS = 100;  // The ZX81 needed about this long per step

atomic<int> firePresses{0}; // Enter presses waiting to be handled

void draw(int planeX, int plane, const int y[], const bool fired[], int missilesLeft) {
    string screen = "\x1b[H\x1b[J"; // Move to the top and clear the screen
    for (int row = HEIGHT - 1; row >= 0; row--) {
        for (int column = 0; column < WIDTH; column++) {
            bool isPlane = row == plane && (column == planeX || column == planeX + 1);
            bool isMissile = false;
            for (int j = 1; j <= 3; j++)
                if (column == j * 16 && row == y[j] && !(fired[j] && y[j] == TOP))
                    isMissile = true;

            screen += isPlane ? '=' : isMissile ? '^' : ' ';
        }
        screen += '\n';
    }
    screen += "Missiles left: " + to_string(missilesLeft) + "\n";
    cout << screen << flush;
}

int main() {
    mt19937 rng(random_device{}());

    cout << "Missile!" << endl;
    cout << "Shoot down the plane. Press Enter to fire," << endl;
    cout << "the left missile first. You have three missiles." << endl;
    cout << "Press Enter to start " << flush;
    string line;
    if (!getline(cin, line)) return 0; // No more input: give up quietly

    // Read Enter presses in the background, so the plane never waits for you
    thread reader([] {
        string press;
        while (getline(cin, press)) firePresses++;
    });
    reader.detach();

    int y[4] = {};           // Height of each missile, counted from 1 like the book
    bool fired[4] = {};
    int next = 1;            // The missile that fires next
    int plane = uniform_int_distribution<int>(2, 20)(rng) * 2;

    for (int x = 1; x <= 48; x++) {
        if (firePresses.exchange(0) > 0 && next <= 3) {
            fired[next] = true;
            next++;
        }

        bool hit = false;
        for (int j = 1; j <= 3; j++) {
            if (fired[j]) {
                if (y[j] == TOP) continue; // This one flew off the screen
                y[j]++;
            }
            if (plane == y[j] && (j * 16 == x || j * 16 == x + 1)) hit = true;
        }

        draw(x, plane, y, fired, 4 - next);
        if (hit) {
            cout << "HIT" << endl;
            quick_exit(0); // The reader thread is stuck in getline, so don't wait for it
        }
        this_thread::sleep_for(chrono::milliseconds(FRAME_MS));
    }

    cout << "MISSED" << endl;
    quick_exit(0); // The reader thread is stuck in getline, so don't wait for it
}
```

</details>

## Explanation

The objective of "Missile!" is to shoot down one enemy plane before it crosses the screen. You have three missiles, fired in order from left to right, one per key press. A missile climbs one step for every step the plane flies, so you have to judge the plane's height and fire at the right moment. The game ends with HIT as soon as a missile reaches the plane, or MISSED when the plane has passed. The modern versions use Enter as the fire key and wait 100 ms per step, about as fast as the ZX81 ran the BASIC program.

## Challenges

1. **Increase Difficulty**:

   - Add more planes with varying speeds and heights.
   - Reduce the number of missile bases available to the player.

2. **Add Features**:

   - Include bonus planes that give extra points.
   - Add obstacles that missiles must avoid.

3. **Customize**:
   - Allow players to upgrade missile bases for faster reloads or higher accuracy.
   - Include a multiplayer mode.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
