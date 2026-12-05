# Death Valley

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

In this game, you must steer your spaceship, the "Speed Dart," through a treacherous narrow passage known as "Death Valley." The player controls the ship by pressing **Q** to move left and **P** to move right. The width of the valley is determined at the start of the game. The goal is to make it through the valley without crashing into the walls.

## Pseudocode

```plaintext
START
PRINT "DEATH VALLEY"
SET S = 0              // Steps flown so far
SET M = 200            // Steps needed to get through
INPUT width W
SET W = W / 2 (rounded down)
SET L = 10             // Spaces before the left wall
SET Y = W              // Spaces between the left wall and the ship
SET R = W              // Spaces between the ship and the right wall

REPEAT
    PICK D at random: -1, 0 or 1
    IF L + D is below 0 or above 20 THEN pick D again
    MOVE the walls: L = L + D, Y = Y - D, R = R + D
    PRINT L spaces, "I", Y spaces, "*", R spaces, "I" on one line

    READ a key without waiting
    IF Q THEN Y = Y - 1, R = R + 1     // ship moves left
    IF P THEN Y = Y + 1, R = R - 1     // ship moves right

    IF Y < 1 OR R < 1 THEN
        PRINT "YOU CRASHED INTO THE WALL AND DISINTEGRATED"
        END
    S = S + 1
UNTIL S = M

PRINT "WELL DONE-YOU MADE IT THROUGH DEATH VALLEY"
END
```

## Flowchart

```mermaid
graph TD
    A[Start] --> B[Print 'DEATH VALLEY']
    B --> C[Input width W, halve it]
    C --> D[Set L=10, Y=W, R=W, S=0]
    D --> E[Pick drift D: -1, 0 or 1]
    E --> F{L+D between 0 and 20?}
    F -->|No| E
    F -->|Yes| G[Move walls: L+D, Y-D, R+D]
    G --> H[Print one row: wall, ship, wall]
    H --> I{Key pressed?}
    I -->|Q| J[Ship one step left]
    I -->|P| K[Ship one step right]
    I -->|None| L{Y or R below 1?}
    J --> L
    K --> L
    L -->|Yes| M[Print 'YOU CRASHED INTO THE WALL']
    L -->|No| N[S = S + 1]
    N --> O{S below 200?}
    O -->|Yes| E
    O -->|No| P[Print 'WELL DONE-YOU MADE IT']
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "DEATH VALLEY"
20 LET S=0
30 LET M=200
40 PRINT "WIDTH?"
50 INPUT W
60 LET W=INT(W/2)
70 LET L=10
80 LET Y=W
90 LET R=W
100 LET D=INT(RND*3-1)
110 IF L+D<0 OR L+D>20 THEN GOTO 100
120 LET L=L+D
130 LET Y=Y-D
140 LET R=R+D
145 SCROLL
150 LET N=L
160 GOSUB 1000
170 PRINT "I";
180 LET N=Y
190 GOSUB 1000
200 PRINT "*";
210 LET N=R
220 GOSUB 1000
230 PRINT "I"
240 LET I$=INKEY$
250 IF I$<>"Q" THEN GOTO 280
260 LET Y=Y-1
270 LET R=R+1
280 IF I$<>"P" THEN GOTO 310
290 LET Y=Y+1
300 LET R=R-1
310 IF Y<1 OR R<1 THEN GOTO 370
320 LET S=S+1
330 IF S<M THEN GOTO 100
340 PRINT "WELL DONE-YOU MADE IT"
350 PRINT "THROUGH DEATH VALLEY"
360 STOP
370 PRINT "YOU CRASHED INTO THE WALL"
380 PRINT "AND DISINTEGRATED"
390 STOP
1000 IF N=0 THEN RETURN
1010 FOR I=1 TO N
1020 PRINT " ";
1030 NEXT I
1040 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Collections.Concurrent;

class DeathValley
{
    const int Steps = 200;                  // M in the original
    const int TickMilliseconds = 200;       // How fast the valley scrolls

    static void Main()
    {
        Console.WriteLine("DEATH VALLEY");
        Console.WriteLine("Steer with Q (left) and P (right), then press Enter.");
        Console.WriteLine("Type QQ or PP to move two steps.");

        int? answer = AskForWidth();
        if (answer is null) return; // No more input: give up quietly

        int width = answer.Value / 2;
        int left = 10;      // Spaces before the left wall
        int ship = width;   // Spaces between the left wall and your ship
        int right = width;  // Spaces between your ship and the right wall

        // The ZX81 read the keyboard with INKEY$ without stopping the game.
        // Here a background thread collects keys while the valley scrolls.
        var keys = new ConcurrentQueue<char>();
        var reader = new Thread(() =>
        {
            string? line;
            while ((line = Console.ReadLine()) is not null)
                foreach (char c in line.ToUpper()) keys.Enqueue(c);
        }) { IsBackground = true };
        reader.Start();

        var random = new Random();

        for (int step = 0; step < Steps; step++)
        {
            int drift;
            do
            {
                drift = random.Next(-1, 2);
            } while (left + drift < 0 || left + drift > 20);

            left += drift;
            ship -= drift;
            right += drift;

            Console.WriteLine(new string(' ', left) + "I" + new string(' ', ship) + "*" + new string(' ', right) + "I");

            if (keys.TryDequeue(out char key))
            {
                if (key == 'Q') { ship--; right++; }
                if (key == 'P') { ship++; right--; }
            }

            if (ship < 1 || right < 1)
            {
                Console.WriteLine("YOU CRASHED INTO THE WALL");
                Console.WriteLine("AND DISINTEGRATED");
                return;
            }

            Thread.Sleep(TickMilliseconds);
        }

        Console.WriteLine("WELL DONE-YOU MADE IT");
        Console.WriteLine("THROUGH DEATH VALLEY");
    }

    static int? AskForWidth()
    {
        while (true)
        {
            Console.Write("WIDTH? ");
            string? line = Console.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line.Trim(), out int width) && width >= 1)
                return width;

            Console.WriteLine("Please enter a whole number of 1 or more.");
        }
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Valley` knows where the walls and your ship are, `ValleyGame` scrolls it 200 times, and the keyboard hides behind `IPlayerInput`, which peeks at waiting keys without stopping the game, just like `INKEY$`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same valley.

#### Program.cs

```csharp
// Pick a seed to replay the same valley: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new ValleyGame(new ConsoleInput(), random, tick: TimeSpan.FromMilliseconds(200));
game.Run();
```

#### ValleyGame.cs

```csharp
// The game loop: the valley scrolls 200 times, and you steer while it moves.
public class ValleyGame(IPlayerInput input, Random random, TimeSpan tick)
{
    private const int Steps = 200; // M in the original

    public void Run()
    {
        Console.WriteLine("DEATH VALLEY");
        Console.WriteLine("Steer with Q (left) and P (right), then press Enter.");
        Console.WriteLine("Type QQ or PP to move two steps.");

        int? width = input.AskForNumber("WIDTH?", number => number >= 1);
        if (width is null) return; // No more input: give up quietly

        var valley = new Valley(width.Value);
        input.StartListening();

        GameOutcome outcome = Fly(valley);
        Console.WriteLine(Describe(outcome));
    }

    private GameOutcome Fly(Valley valley)
    {
        for (int step = 0; step < Steps; step++)
        {
            valley.Drift(random);
            Console.WriteLine(valley.Draw());

            char? key = input.NextKey();
            if (key == 'Q') valley.SteerLeft();
            if (key == 'P') valley.SteerRight();

            if (valley.HasCrashed)
                return GameOutcome.Crashed;

            Thread.Sleep(tick);
        }

        return GameOutcome.MadeIt;
    }

    private static string Describe(GameOutcome outcome) => outcome switch
    {
        GameOutcome.MadeIt => "WELL DONE-YOU MADE IT\nTHROUGH DEATH VALLEY",
        GameOutcome.Crashed => "YOU CRASHED INTO THE WALL\nAND DISINTEGRATED",
        _ => "",
    };
}
```

#### Valley.cs

```csharp
// One row of the valley: the left wall, your ship and the right wall.
// The ship stays put on the screen. It is the walls that wander.
public class Valley(int width)
{
    private const int FarthestLeft = 20;

    private int left = 10;          // Spaces before the left wall
    private int ship = width / 2;   // Spaces between the left wall and your ship
    private int right = width / 2;  // Spaces between your ship and the right wall

    public bool HasCrashed => ship < 1 || right < 1;

    public void Drift(Random random)
    {
        int drift;
        do
        {
            drift = random.Next(-1, 2);
        } while (left + drift < 0 || left + drift > FarthestLeft);

        left += drift;
        ship -= drift;
        right += drift;
    }

    public void SteerLeft()
    {
        ship--;
        right++;
    }

    public void SteerRight()
    {
        ship++;
        right--;
    }

    public string Draw() =>
        new string(' ', left) + "I" + new string(' ', ship) + "*" + new string(' ', right) + "I";
}
```

#### GameOutcome.cs

```csharp
public enum GameOutcome
{
    MadeIt,
    Crashed,
}
```

#### IPlayerInput.cs

```csharp
// The game asks for a number once, then keeps peeking at the keyboard
// without waiting, just like INKEY$ on the ZX81.
public interface IPlayerInput
{
    // Returns null when there is no more input
    int? AskForNumber(string question, Func<int, bool> isAllowed);

    // Start collecting keys in the background
    void StartListening();

    // The next key pressed, or null if none is waiting
    char? NextKey();
}
```

#### ConsoleInput.cs

```csharp
using System.Collections.Concurrent;

public class ConsoleInput : IPlayerInput
{
    private readonly ConcurrentQueue<char> keys = new();

    public int? AskForNumber(string question, Func<int, bool> isAllowed)
    {
        while (true)
        {
            Console.Write($"{question} ");
            string? answer = Console.ReadLine();
            if (answer is null) return null;

            if (int.TryParse(answer.Trim(), out int number) && isAllowed(number))
                return number;

            Console.WriteLine("Please enter a whole number of 1 or more.");
        }
    }

    public void StartListening()
    {
        var reader = new Thread(() =>
        {
            string? line;
            while ((line = Console.ReadLine()) is not null)
                foreach (char c in line.Trim().ToUpper()) keys.Enqueue(c);
        }) { IsBackground = true };

        reader.Start();
    }

    public char? NextKey() => keys.TryDequeue(out char key) ? key : null;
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

STEPS = 200            # M in the original
TICK_SECONDS = 0.2     # How fast the valley scrolls


def ask_for_width():
    while True:
        print("WIDTH? ", end="", flush=True)
        line = sys.stdin.readline()
        if line == "":
            return None  # No more input
        try:
            width = int(line.strip())
            if width >= 1:
                return width
        except ValueError:
            pass
        print("Please enter a whole number of 1 or more.")


def read_keys(keys):
    # The ZX81 read the keyboard with INKEY$ without stopping the game.
    # Here a background thread collects keys while the valley scrolls.
    for line in sys.stdin:
        for c in line.strip().upper():
            keys.put(c)


def main():
    print("DEATH VALLEY")
    print("Steer with Q (left) and P (right), then press Enter.")
    print("Type QQ or PP to move two steps.")

    answer = ask_for_width()
    if answer is None:
        return  # No more input: give up quietly

    width = answer // 2
    left = 10       # Spaces before the left wall
    ship = width    # Spaces between the left wall and your ship
    right = width   # Spaces between your ship and the right wall

    keys = queue.Queue()
    threading.Thread(target=read_keys, args=(keys,), daemon=True).start()

    for _ in range(STEPS):
        drift = random.randint(-1, 1)
        while left + drift < 0 or left + drift > 20:
            drift = random.randint(-1, 1)

        left += drift
        ship -= drift
        right += drift

        print(" " * left + "I" + " " * ship + "*" + " " * right + "I", flush=True)

        try:
            key = keys.get_nowait()
            if key == "Q":
                ship -= 1
                right += 1
            if key == "P":
                ship += 1
                right -= 1
        except queue.Empty:
            pass

        if ship < 1 or right < 1:
            print("YOU CRASHED INTO THE WALL")
            print("AND DISINTEGRATED")
            return

        time.sleep(TICK_SECONDS)

    print("WELL DONE-YOU MADE IT")
    print("THROUGH DEATH VALLEY")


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
import java.util.Random;
import java.util.concurrent.ConcurrentLinkedQueue;

public class DeathValley {
    static final int STEPS = 200;              // M in the original
    static final int TICK_MILLISECONDS = 200;  // How fast the valley scrolls

    public static void main(String[] args) throws InterruptedException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));

        System.out.println("DEATH VALLEY");
        System.out.println("Steer with Q (left) and P (right), then press Enter.");
        System.out.println("Type QQ or PP to move two steps.");

        Integer answer = askForWidth(in);
        if (answer == null) return; // No more input: give up quietly

        int width = answer / 2;
        int left = 10;      // Spaces before the left wall
        int ship = width;   // Spaces between the left wall and your ship
        int right = width;  // Spaces between your ship and the right wall

        // The ZX81 read the keyboard with INKEY$ without stopping the game.
        // Here a background thread collects keys while the valley scrolls.
        ConcurrentLinkedQueue<Character> keys = new ConcurrentLinkedQueue<>();
        Thread reader = new Thread(() -> {
            try {
                String line;
                while ((line = in.readLine()) != null)
                    for (char c : line.trim().toUpperCase().toCharArray()) keys.add(c);
            } catch (IOException ignored) {
                // Input closed: no more keys
            }
        });
        reader.setDaemon(true);
        reader.start();

        Random random = new Random();

        for (int step = 0; step < STEPS; step++) {
            int drift;
            do {
                drift = random.nextInt(3) - 1;
            } while (left + drift < 0 || left + drift > 20);

            left += drift;
            ship -= drift;
            right += drift;

            System.out.println(" ".repeat(left) + "I" + " ".repeat(ship) + "*" + " ".repeat(right) + "I");

            Character key = keys.poll();
            if (key != null) {
                if (key == 'Q') { ship--; right++; }
                if (key == 'P') { ship++; right--; }
            }

            if (ship < 1 || right < 1) {
                System.out.println("YOU CRASHED INTO THE WALL");
                System.out.println("AND DISINTEGRATED");
                return;
            }

            Thread.sleep(TICK_MILLISECONDS);
        }

        System.out.println("WELL DONE-YOU MADE IT");
        System.out.println("THROUGH DEATH VALLEY");
    }

    static Integer askForWidth(BufferedReader in) {
        while (true) {
            System.out.print("WIDTH? ");
            System.out.flush();
            String line;
            try {
                line = in.readLine();
            } catch (IOException e) {
                return null;
            }
            if (line == null) return null;

            try {
                int width = Integer.parseInt(line.trim());
                if (width >= 1) return width;
            } catch (NumberFormatException ignored) {
                // Not a number: ask again
            }
            System.out.println("Please enter a whole number of 1 or more.");
        }
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same valley.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same valley: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        ValleyGame game = new ValleyGame(new ConsoleInput(), random, 200);
        game.run();
    }
}
```

#### ValleyGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: the valley scrolls 200 times, and you steer while it moves.
public class ValleyGame {
    private static final int STEPS = 200; // M in the original

    private final PlayerInput input;
    private final Random random;
    private final long tickMilliseconds;

    public ValleyGame(PlayerInput input, Random random, long tickMilliseconds) {
        this.input = input;
        this.random = random;
        this.tickMilliseconds = tickMilliseconds;
    }

    public void run() {
        System.out.println("DEATH VALLEY");
        System.out.println("Steer with Q (left) and P (right), then press Enter.");
        System.out.println("Type QQ or PP to move two steps.");

        Optional<Integer> width = input.askForNumber("WIDTH?", number -> number >= 1);
        if (width.isEmpty()) return; // No more input: give up quietly

        Valley valley = new Valley(width.get());
        input.startListening();

        GameOutcome outcome = fly(valley);
        System.out.println(describe(outcome));
    }

    private GameOutcome fly(Valley valley) {
        for (int step = 0; step < STEPS; step++) {
            valley.drift(random);
            System.out.println(valley.draw());

            Optional<Character> key = input.nextKey();
            if (key.isPresent() && key.get() == 'Q') valley.steerLeft();
            if (key.isPresent() && key.get() == 'P') valley.steerRight();

            if (valley.hasCrashed())
                return GameOutcome.CRASHED;

            try {
                Thread.sleep(tickMilliseconds);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                return GameOutcome.CRASHED;
            }
        }

        return GameOutcome.MADE_IT;
    }

    private static String describe(GameOutcome outcome) {
        return switch (outcome) {
            case MADE_IT -> "WELL DONE-YOU MADE IT\nTHROUGH DEATH VALLEY";
            case CRASHED -> "YOU CRASHED INTO THE WALL\nAND DISINTEGRATED";
        };
    }
}
```

#### Valley.java

```java
import java.util.Random;

// One row of the valley: the left wall, your ship and the right wall.
// The ship stays put on the screen. It is the walls that wander.
public class Valley {
    private static final int FARTHEST_LEFT = 20;

    private int left = 10;  // Spaces before the left wall
    private int ship;       // Spaces between the left wall and your ship
    private int right;      // Spaces between your ship and the right wall

    public Valley(int width) {
        ship = width / 2;
        right = width / 2;
    }

    public boolean hasCrashed() {
        return ship < 1 || right < 1;
    }

    public void drift(Random random) {
        int drift;
        do {
            drift = random.nextInt(3) - 1;
        } while (left + drift < 0 || left + drift > FARTHEST_LEFT);

        left += drift;
        ship -= drift;
        right += drift;
    }

    public void steerLeft() {
        ship--;
        right++;
    }

    public void steerRight() {
        ship++;
        right--;
    }

    public String draw() {
        return " ".repeat(left) + "I" + " ".repeat(ship) + "*" + " ".repeat(right) + "I";
    }
}
```

#### GameOutcome.java

```java
public enum GameOutcome {
    MADE_IT,
    CRASHED
}
```

#### PlayerInput.java

```java
import java.util.Optional;
import java.util.function.IntPredicate;

// The game asks for a number once, then keeps peeking at the keyboard
// without waiting, just like INKEY$ on the ZX81.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<Integer> askForNumber(String question, IntPredicate isAllowed);

    // Start collecting keys in the background
    void startListening();

    // The next key pressed, or empty if none is waiting
    Optional<Character> nextKey();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Optional;
import java.util.concurrent.ConcurrentLinkedQueue;
import java.util.function.IntPredicate;

public class ConsoleInput implements PlayerInput {
    private final BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
    private final ConcurrentLinkedQueue<Character> keys = new ConcurrentLinkedQueue<>();

    @Override
    public Optional<Integer> askForNumber(String question, IntPredicate isAllowed) {
        while (true) {
            System.out.print(question + " ");
            System.out.flush();

            String answer = readLine();
            if (answer == null) return Optional.empty();

            try {
                int number = Integer.parseInt(answer.trim());
                if (isAllowed.test(number)) return Optional.of(number);
            } catch (NumberFormatException ignored) {
                // Not a number: ask again
            }
            System.out.println("Please enter a whole number of 1 or more.");
        }
    }

    @Override
    public void startListening() {
        Thread reader = new Thread(() -> {
            String line;
            while ((line = readLine()) != null)
                for (char c : line.trim().toUpperCase().toCharArray()) keys.add(c);
        });
        reader.setDaemon(true);
        reader.start();
    }

    @Override
    public Optional<Character> nextKey() {
        return Optional.ofNullable(keys.poll());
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
#include <string>
#include <cctype>
#include <random>
#include <thread>
#include <mutex>
#include <queue>
#include <chrono>
#include <optional>
#include <cstdlib>

using namespace std;

const int STEPS = 200;              // M in the original
const int TICK_MILLISECONDS = 200;  // How fast the valley scrolls

mutex keysLock;
queue<char> keys;

optional<int> askForWidth() {
    while (true) {
        cout << "WIDTH? " << flush;
        string line;
        if (!getline(cin, line)) return nullopt;

        try {
            size_t used = 0;
            int width = stoi(line, &used);
            if (width >= 1 && line.find_first_not_of(" \t\r", used) == string::npos)
                return width;
        } catch (...) {
            // Not a number: ask again
        }
        cout << "Please enter a whole number of 1 or more." << endl;
    }
}

// The ZX81 read the keyboard with INKEY$ without stopping the game.
// Here a background thread collects keys while the valley scrolls.
void readKeys() {
    string line;
    while (getline(cin, line)) {
        lock_guard<mutex> guard(keysLock);
        for (char c : line) keys.push(static_cast<char>(toupper(static_cast<unsigned char>(c))));
    }
}

optional<char> nextKey() {
    lock_guard<mutex> guard(keysLock);
    if (keys.empty()) return nullopt;
    char key = keys.front();
    keys.pop();
    return key;
}

void finish(const string& first, const string& second) {
    cout << first << "\n" << second << endl;
    // The key reader may still be waiting for input, so leave right away
    quick_exit(0);
}

int main() {
    cout << "DEATH VALLEY" << endl;
    cout << "Steer with Q (left) and P (right), then press Enter." << endl;
    cout << "Type QQ or PP to move two steps." << endl;

    optional<int> answer = askForWidth();
    if (!answer) return 0; // No more input: give up quietly

    int width = *answer / 2;
    int left = 10;      // Spaces before the left wall
    int ship = width;   // Spaces between the left wall and your ship
    int right = width;  // Spaces between your ship and the right wall

    thread(readKeys).detach();

    mt19937 random(random_device{}());
    uniform_int_distribution<int> roll(-1, 1);

    for (int step = 0; step < STEPS; ++step) {
        int drift;
        do {
            drift = roll(random);
        } while (left + drift < 0 || left + drift > 20);

        left += drift;
        ship -= drift;
        right += drift;

        cout << string(left, ' ') << "I" << string(ship, ' ') << "*" << string(right, ' ') << "I" << endl;

        if (optional<char> key = nextKey()) {
            if (*key == 'Q') { ship--; right++; }
            if (*key == 'P') { ship++; right--; }
        }

        if (ship < 1 || right < 1)
            finish("YOU CRASHED INTO THE WALL", "AND DISINTEGRATED");

        this_thread::sleep_for(chrono::milliseconds(TICK_MILLISECONDS));
    }

    finish("WELL DONE-YOU MADE IT", "THROUGH DEATH VALLEY");
}
```

</details>

## Explanation

The valley scrolls up the screen one row at a time, 200 rows in all. Each row the walls wander one step left, one step right or stay put, but your ship stays where it is on the screen, so the gap on each side changes. Press **Q** to move left and **P** to move right. If the gap on either side reaches zero, you crash.

The width you type is halved, so a width of 15 gives you 7 spaces on each side. Start with 15 and work down; 8 is quite difficult.

On the ZX81, `INKEY$` checked the keyboard without stopping the program. A modern console only hands over what you type when you press Enter, so the conversions read your keys in a background thread while the valley keeps scrolling: type `Q` or `P` (or `QQ` for two steps) and press Enter. The valley moves five rows a second.

## Challenges

1. **Increase Difficulty**: Reduce the valley's width dynamically as the game progresses.
2. **Add Obstacles**: Introduce obstacles within the valley that the player must avoid.
3. **Variable Speeds**: Make the valley's scrolling speed increase over time.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
