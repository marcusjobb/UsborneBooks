# Ghost Guzzler

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

The ghosts are loose! 👻
Numbers rush across your screen — each one a **ghostly apparition** trying to invade your computer.
Your only defense is the **Ghost Guzzler**, a strange contraption that devours numbers — but only when you match the right one!

Press **X** to activate your guzzler when the number matches the attacking ghost.
Press **M** to increase your guzzler’s setting (0-9, looping back to 0).
If you fail to catch the ghost, it steals one of your lives.
Lose them all and the ghosts will **haunt your machine forever**...

---

## Pseudocode

```plaintext
START
SET score = 0
SET guzzler = 0
SET lives = 3

LOOP WHILE lives > 0
    PICK a random ghost number from 0 to 9
    SET caught = FALSE

    FOR step = 1 TO 17
        CLEAR the screen
        DISPLAY the lives as slashes
        DISPLAY the ghost at position step, and the guzzler number at the right edge
        WAIT a short while
        LOOK at the keyboard once

        IF key = X AND guzzler = ghost THEN
            PRINT "GOT IT"
            SET score = score + (18 - step)
            SET caught = TRUE
            LEAVE the FOR loop
        END IF
        IF key = M THEN
            SET guzzler = guzzler + 1
            IF guzzler = 10 THEN SET guzzler = 0
        END IF
    END FOR

    IF caught = FALSE THEN
        SET lives = lives - 1
    END IF
END LOOP

CLEAR the screen
PRINT "YOUR GHOST GUZZLING SCORE IS" score
ASK "ANOTHER GO ? (PRESS Y OR N)"
IF the answer is Y THEN start again from START
```

---

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Score = 0, guzzler = 0, lives = 3]
    B --> C[Pick a ghost number 0-9, step = 1]
    C --> D[Show lives, the ghost at its step and the guzzler number]
    D --> E[Wait a short while and look at the keyboard]
    E --> F{Which key?}
    F -->|X and numbers match| G[GOT IT, score = score + 18 - step]
    F -->|M| H[Guzzler number + 1, 9 goes back to 0]
    F -->|Anything else| I[Step = step + 1]
    H --> I
    G --> C
    I --> J{Step under 18?}
    J -->|Yes| D
    J -->|No| K[Lives = lives - 1]
    K --> L{Lives over 0?}
    L -->|Yes| C
    L -->|No| M[Show the score and ask ANOTHER GO?]
    M --> N{Answer Y?}
    N -->|Yes| B
    N -->|No| O[End]
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "GHOST GUZZLER"
20 LET S=0
30 LET Y=0
40 LET L=3
50 LET N=INT(RND*10)
60 LET I=1
70 CLS
80 FOR J=1 TO L
90 PRINT "/";
100 NEXT J
110 PRINT
120 PRINT TAB(I);N;TAB(18);":";Y
130 LET B$=INKEY$
140 IF B$="X" THEN GOTO 220
150 IF B$="M" THEN LET Y=Y+1
160 IF Y=10 THEN LET Y=0
170 LET I=I+1
180 IF I<18 THEN GOTO 70
190 LET L=L-1
200 IF L>0 THEN GOTO 50
210 GOTO 270
220 IF Y<>N THEN GOTO 170
230 PRINT "GOT IT"
240 PRINT "******"
250 LET S=S+(18-I)
260 GOTO 50
270 CLS
280 PRINT "YOUR GHOST GUZZLING"
290 PRINT "SCORE IS ";S
300 PRINT
310 PRINT "ANOTHER GO ? (PRESS Y OR N)"
320 INPUT A$
330 IF A$="Y" THEN RUN
340 IF A$="N" THEN STOP
```

</details>

---

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Collections.Concurrent;
using System.Threading;

class GhostGuzzler
{
    // The speed of the game: how long a ghost waits before it takes a step.
    // A lower number makes the ghosts faster.
    const int MillisecondsPerStep = 200;

    const int EndOfInput = -1;
    const int NoKey = -2;

    // Keys typed by the player ('\n' is Enter). EndOfInput means there is no more input.
    static readonly BlockingCollection<int> Keys = new();

    static void Main()
    {
        // A background thread reads the keyboard, like INKEY$ on the ZX81
        var reader = new Thread(() =>
        {
            string? line;
            while ((line = Console.ReadLine()) != null)
            {
                foreach (char key in line.ToUpperInvariant())
                {
                    if (key != ' ') Keys.Add(key);
                }
                Keys.Add('\n');
            }
            Keys.Add(EndOfInput);
        }) { IsBackground = true };
        reader.Start();

        Console.WriteLine("GHOST GUZZLER");
        Console.WriteLine("Type X to guzzle a ghost and M to raise your number. Press Enter after your keys.");
        Console.WriteLine("Press Enter to start.");
        while (true)
        {
            int key = Keys.Take();
            if (key == EndOfInput) return;
            if (key == '\n') break;
        }

        var random = new Random();
        while (true)
        {
            int score = Play(random);
            if (score == EndOfInput) return; // No more input: give up quietly
            if (!AnotherGo(score)) return;
        }
    }

    // The next key typed, or NoKey if there is none. Enter does not count.
    static int Look()
    {
        while (Keys.TryTake(out int key))
        {
            if (key != '\n') return key;
        }
        return NoKey;
    }

    static void Show(int lives, int ghost, int guzzler, int step)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine(new string('/', lives));
        Console.WriteLine(new string(' ', step) + ghost + new string(' ', 17 - step) + ":" + guzzler);
    }

    // Returns the score, or EndOfInput if the input ended
    static int Play(Random random)
    {
        int score = 0;
        int guzzler = 0;
        int lives = 3;

        while (lives > 0)
        {
            int ghost = random.Next(0, 10);
            bool caught = false;

            for (int step = 1; step < 18; step++)
            {
                Show(lives, ghost, guzzler, step);
                Thread.Sleep(MillisecondsPerStep);

                // Look at the keyboard once per step
                int key = Look();
                if (key == EndOfInput) return EndOfInput;

                if (key == 'X' && guzzler == ghost)
                {
                    Console.WriteLine("GOT IT");
                    Console.WriteLine("******");
                    Thread.Sleep(500);
                    score += 18 - step;
                    caught = true;
                    break;
                }
                if (key == 'M') guzzler = (guzzler + 1) % 10;
            }

            if (!caught) lives--; // The ghost got through
        }

        return score;
    }

    static bool AnotherGo(int score)
    {
        // Forget old keys, but not the end of the input
        while (Keys.TryTake(out int old))
        {
            if (old == EndOfInput) return false;
        }

        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine("YOUR GHOST GUZZLING");
        Console.WriteLine($"SCORE IS {score}");
        Console.WriteLine();
        Console.WriteLine("ANOTHER GO ? (PRESS Y OR N)");

        while (true)
        {
            int key = Keys.Take();
            if (key == EndOfInput || key == 'N') return false;
            if (key == 'Y') return true;
        }
    }
}
```

</details>


<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Ghosts` picks the numbers, `Guzzler` is the machine with the number on it, and `GuzzlerGame` runs the steps and counts the lives. The keyboard hides behind `IPlayerInput`, so the game never has to know that a background thread is listening. Thirty-odd lines of BASIC became seven files. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same ghosts. Type `x` or `m` and press Enter. You can type several keys at once, such as `mmmx`: the game takes one key per step.

#### Program.cs

```csharp
// Pick a seed to replay the same ghosts: dotnet run -- 42
Random random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new GuzzlerGame(new Ghosts(random), new ConsoleInput());
game.Run();
```

#### GuzzlerGame.cs

```csharp
public class GuzzlerGame(Ghosts ghosts, IPlayerInput input)
{
    // The speed of the game: how long a ghost waits before it takes a step.
    // A lower number makes the ghosts faster.
    public static readonly TimeSpan TimePerStep = TimeSpan.FromMilliseconds(200);

    private const int StartingLives = 3;
    private const int Steps = 17;

    public void Run()
    {
        Console.WriteLine("GHOST GUZZLER");
        Console.WriteLine("Type X to guzzle a ghost and M to raise your number. Press Enter after your keys.");
        Console.WriteLine("Press Enter to start.");
        if (!input.WaitForStart()) return;

        while (true)
        {
            int? score = Play();
            if (score is null) return; // No more input: give up quietly

            input.ForgetTypedKeys();
            Console.Write("\x1b[2J\x1b[H");
            Console.WriteLine("YOUR GHOST GUZZLING");
            Console.WriteLine($"SCORE IS {score}");
            Console.WriteLine();
            Console.WriteLine("ANOTHER GO ? (PRESS Y OR N)");
            if (!input.AnotherGo()) return;
        }
    }

    // Returns the score, or null if the input ended
    private int? Play()
    {
        var guzzler = new Guzzler();
        int score = 0;
        int lives = StartingLives;

        while (lives > 0)
        {
            int ghost = ghosts.Next();
            bool caught = false;

            for (int step = 1; step <= Steps && !caught; step++)
            {
                Show(lives, ghost, guzzler.Number, step);

                switch (input.NextKey(TimePerStep))
                {
                    case Key.EndOfInput:
                        return null;
                    case Key.Guzzle when guzzler.Matches(ghost):
                        Console.WriteLine("GOT IT");
                        Console.WriteLine("******");
                        Thread.Sleep(500);
                        score += Steps + 1 - step;
                        caught = true;
                        break;
                    case Key.Raise:
                        guzzler.Raise();
                        break;
                }
            }

            if (!caught) lives--; // The ghost got through
        }

        return score;
    }

    private static void Show(int lives, int ghost, int guzzlerNumber, int step)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine(new string('/', lives));
        Console.WriteLine(new string(' ', step) + ghost + new string(' ', Steps - step) + ":" + guzzlerNumber);
    }
}
```

#### Guzzler.cs

```csharp
// Your ghost guzzler: a machine with one number on it (0-9).
public class Guzzler
{
    public int Number { get; private set; }

    // 9 goes back to 0 again
    public void Raise() => Number = (Number + 1) % 10;

    public bool Matches(int ghost) => Number == ghost;
}
```

#### Ghosts.cs

```csharp
// Where the ghosts come from: a random number between 0 and 9.
public class Ghosts(Random random)
{
    public int Next() => random.Next(0, 10);
}
```

#### Key.cs

```csharp
// The keys the game cares about. Everything else the player types is None.
public enum Key
{
    None,
    Guzzle,     // X
    Raise,      // M
    EndOfInput
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "wait for a start", "look at the keyboard once per step" and "ask again".
// Where the keys come from (keyboard, test, a sleepy ghost hunter) is somebody else's problem.
public interface IPlayerInput
{
    // Returns false when there is no more input
    bool WaitForStart();

    // Waits one step, then returns the next key that was typed
    Key NextKey(TimeSpan step);

    // Forgets keys that were typed but not used
    void ForgetTypedKeys();

    // Returns false for N, or when there is no more input
    bool AnotherGo();
}
```

#### ConsoleInput.cs

```csharp
using System.Collections.Concurrent;

// Reads the keyboard on a background thread, like INKEY$ on the ZX81,
// so the ghosts keep moving while the player types.
public class ConsoleInput : IPlayerInput
{
    private const int EndOfInput = -1;

    // Keys typed by the player ('\n' is Enter)
    private readonly BlockingCollection<int> keys = new();
    private bool ended;

    public ConsoleInput()
    {
        var reader = new Thread(() =>
        {
            string? line;
            while ((line = Console.ReadLine()) != null)
            {
                foreach (char key in line.ToUpperInvariant())
                {
                    if (key != ' ') keys.Add(key);
                }
                keys.Add('\n');
            }
            keys.Add(EndOfInput);
        }) { IsBackground = true };
        reader.Start();
    }

    public bool WaitForStart()
    {
        while (true)
        {
            int key = keys.Take();
            if (key == EndOfInput) return false;
            if (key == '\n') return true;
        }
    }

    public Key NextKey(TimeSpan step)
    {
        Thread.Sleep(step);

        // Enter does not count as a key
        while (keys.TryTake(out int key))
        {
            if (key == EndOfInput) return Key.EndOfInput;
            if (key == 'X') return Key.Guzzle;
            if (key == 'M') return Key.Raise;
            if (key != '\n') return Key.None;
        }
        return Key.None;
    }

    public void ForgetTypedKeys()
    {
        while (keys.TryTake(out int key))
        {
            if (key == EndOfInput) ended = true;
        }
    }

    public bool AnotherGo()
    {
        while (!ended)
        {
            int key = keys.Take();
            if (key == EndOfInput) ended = true;
            else if (key == 'Y') return true;
            else if (key == 'N') return false;
        }
        return false;
    }
}
```

</details>

---

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import queue
import random
import sys
import threading
import time

# The speed of the game: how long a ghost waits before it takes a step.
# A lower number makes the ghosts faster.
SECONDS_PER_STEP = 0.2

# Keys typed by the player ("\n" is Enter). None means there is no more input.
keys = queue.Queue()


def read_keys():
    # A background thread reads the keyboard, like INKEY$ on the ZX81
    for line in sys.stdin:
        for key in line.strip().upper():
            if key != " ":
                keys.put(key)
        keys.put("\n")
    keys.put(None)


def look():
    # The next key typed, or "" if there is none. Enter does not count.
    while True:
        try:
            key = keys.get_nowait()
        except queue.Empty:
            return ""
        if key != "\n":
            return key


def show(lives, ghost, guzzler, step):
    print("\x1b[2J\x1b[H", end="")
    print("/" * lives)
    print(" " * step + str(ghost) + " " * (17 - step) + ":" + str(guzzler), flush=True)


def play():
    # Returns the score, or None if the input ended
    score = 0
    guzzler = 0
    lives = 3

    while lives > 0:
        ghost = random.randint(0, 9)
        caught = False

        for step in range(1, 18):
            show(lives, ghost, guzzler, step)
            time.sleep(SECONDS_PER_STEP)

            # Look at the keyboard once per step
            key = look()
            if key is None:
                return None

            if key == "X" and guzzler == ghost:
                print("GOT IT")
                print("******", flush=True)
                time.sleep(0.5)
                score += 18 - step
                caught = True
                break
            if key == "M":
                guzzler = (guzzler + 1) % 10

        if not caught:
            lives -= 1  # The ghost got through

    return score


def another_go(score):
    # Forget old keys, but not the end of the input
    while True:
        try:
            if keys.get_nowait() is None:
                return False
        except queue.Empty:
            break

    print("\x1b[2J\x1b[H", end="")
    print("YOUR GHOST GUZZLING")
    print(f"SCORE IS {score}")
    print()
    print("ANOTHER GO ? (PRESS Y OR N)", flush=True)

    while True:
        key = keys.get()
        if key is None or key == "N":
            return False
        if key == "Y":
            return True


threading.Thread(target=read_keys, daemon=True).start()

print("GHOST GUZZLER")
print("Type X to guzzle a ghost and M to raise your number. Press Enter after your keys.")
print("Press Enter to start.", flush=True)
while True:
    key = keys.get()
    if key is None:
        sys.exit()
    if key == "\n":
        break

while True:
    score = play()
    if score is None:
        sys.exit()  # No more input: give up quietly
    if not another_go(score):
        break
```

</details>

---

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Random;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;

public class GhostGuzzler {
    // The speed of the game: how long a ghost waits before it takes a step.
    // A lower number makes the ghosts faster.
    static final int MILLISECONDS_PER_STEP = 200;

    static final int END_OF_INPUT = -1;
    static final int NO_KEY = -2;

    // Keys typed by the player ('\n' is Enter). END_OF_INPUT means there is no more input.
    static final BlockingQueue<Integer> KEYS = new LinkedBlockingQueue<>();

    public static void main(String[] args) throws InterruptedException {
        // A background thread reads the keyboard, like INKEY$ on the ZX81
        Thread reader = new Thread(() -> {
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
            try {
                String line;
                while ((line = in.readLine()) != null) {
                    for (char key : line.toUpperCase().toCharArray()) {
                        if (key != ' ') KEYS.add((int) key);
                    }
                    KEYS.add((int) '\n');
                }
            } catch (IOException ignored) {
                // Treat a broken keyboard as no more input
            }
            KEYS.add(END_OF_INPUT);
        });
        reader.setDaemon(true);
        reader.start();

        System.out.println("GHOST GUZZLER");
        System.out.println("Type X to guzzle a ghost and M to raise your number. Press Enter after your keys.");
        System.out.println("Press Enter to start.");
        while (true) {
            int key = KEYS.take();
            if (key == END_OF_INPUT) return;
            if (key == '\n') break;
        }

        Random random = new Random();
        while (true) {
            int score = play(random);
            if (score == END_OF_INPUT) return; // No more input: give up quietly
            if (!anotherGo(score)) return;
        }
    }

    // The next key typed, or NO_KEY if there is none. Enter does not count.
    static int look() {
        Integer key;
        while ((key = KEYS.poll()) != null) {
            if (key != '\n') return key;
        }
        return NO_KEY;
    }

    static void show(int lives, int ghost, int guzzler, int step) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println("/".repeat(lives));
        System.out.println(" ".repeat(step) + ghost + " ".repeat(17 - step) + ":" + guzzler);
        System.out.flush();
    }

    // Returns the score, or END_OF_INPUT if the input ended
    static int play(Random random) throws InterruptedException {
        int score = 0;
        int guzzler = 0;
        int lives = 3;

        while (lives > 0) {
            int ghost = random.nextInt(10);
            boolean caught = false;

            for (int step = 1; step < 18; step++) {
                show(lives, ghost, guzzler, step);
                Thread.sleep(MILLISECONDS_PER_STEP);

                // Look at the keyboard once per step
                int key = look();
                if (key == END_OF_INPUT) return END_OF_INPUT;

                if (key == 'X' && guzzler == ghost) {
                    System.out.println("GOT IT");
                    System.out.println("******");
                    Thread.sleep(500);
                    score += 18 - step;
                    caught = true;
                    break;
                }
                if (key == 'M') guzzler = (guzzler + 1) % 10;
            }

            if (!caught) lives--; // The ghost got through
        }

        return score;
    }

    static boolean anotherGo(int score) throws InterruptedException {
        // Forget old keys, but not the end of the input
        Integer old;
        while ((old = KEYS.poll()) != null) {
            if (old == END_OF_INPUT) return false;
        }

        System.out.print("\u001b[2J\u001b[H");
        System.out.println("YOUR GHOST GUZZLING");
        System.out.println("SCORE IS " + score);
        System.out.println();
        System.out.println("ANOTHER GO ? (PRESS Y OR N)");
        System.out.flush();

        while (true) {
            int key = KEYS.take();
            if (key == END_OF_INPUT || key == 'N') return false;
            if (key == 'Y') return true;
        }
    }
}
```

</details>


<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Ghosts` picks the numbers, `Guzzler` is the machine with the number on it, and `GuzzlerGame` runs the steps and counts the lives. The keyboard hides behind `PlayerInput`, so the game never has to know that a background thread is listening. Thirty-odd lines of BASIC became seven files. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `java Main`, or `java Main 42` to replay the same ghosts. Type `x` or `m` and press Enter. You can type several keys at once, such as `mmmx`: the game takes one key per step.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same ghosts: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        GuzzlerGame game = new GuzzlerGame(new Ghosts(random), new ConsoleInput());
        game.run();
    }
}
```

#### GuzzlerGame.java

```java
import java.time.Duration;

public class GuzzlerGame {
    // The speed of the game: how long a ghost waits before it takes a step.
    // A lower number makes the ghosts faster.
    public static final Duration TIME_PER_STEP = Duration.ofMillis(200);

    private static final int STARTING_LIVES = 3;
    private static final int STEPS = 17;
    private static final int END_OF_INPUT = -1;

    private final Ghosts ghosts;
    private final PlayerInput input;

    public GuzzlerGame(Ghosts ghosts, PlayerInput input) {
        this.ghosts = ghosts;
        this.input = input;
    }

    public void run() {
        System.out.println("GHOST GUZZLER");
        System.out.println("Type X to guzzle a ghost and M to raise your number. Press Enter after your keys.");
        System.out.println("Press Enter to start.");
        if (!input.waitForStart()) return;

        while (true) {
            int score = play();
            if (score == END_OF_INPUT) return; // No more input: give up quietly

            input.forgetTypedKeys();
            System.out.print("\u001b[2J\u001b[H");
            System.out.println("YOUR GHOST GUZZLING");
            System.out.println("SCORE IS " + score);
            System.out.println();
            System.out.println("ANOTHER GO ? (PRESS Y OR N)");
            System.out.flush();
            if (!input.anotherGo()) return;
        }
    }

    // Returns the score, or END_OF_INPUT if the input ended
    private int play() {
        Guzzler guzzler = new Guzzler();
        int score = 0;
        int lives = STARTING_LIVES;

        while (lives > 0) {
            int ghost = ghosts.next();
            boolean caught = false;

            for (int step = 1; step <= STEPS && !caught; step++) {
                show(lives, ghost, guzzler.number(), step);

                Key key = input.nextKey(TIME_PER_STEP);
                if (key == Key.END_OF_INPUT) return END_OF_INPUT;

                if (key == Key.GUZZLE && guzzler.matches(ghost)) {
                    System.out.println("GOT IT");
                    System.out.println("******");
                    pause(500);
                    score += STEPS + 1 - step;
                    caught = true;
                } else if (key == Key.RAISE) {
                    guzzler.raise();
                }
            }

            if (!caught) lives--; // The ghost got through
        }

        return score;
    }

    private static void show(int lives, int ghost, int guzzlerNumber, int step) {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println("/".repeat(lives));
        System.out.println(" ".repeat(step) + ghost + " ".repeat(STEPS - step) + ":" + guzzlerNumber);
        System.out.flush();
    }

    private static void pause(int milliseconds) {
        try {
            Thread.sleep(milliseconds);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }
}
```

#### Guzzler.java

```java
// Your ghost guzzler: a machine with one number on it (0-9).
public class Guzzler {
    private int number = 0;

    public int number() {
        return number;
    }

    // 9 goes back to 0 again
    public void raise() {
        number = (number + 1) % 10;
    }

    public boolean matches(int ghost) {
        return number == ghost;
    }
}
```

#### Ghosts.java

```java
import java.util.Random;

// Where the ghosts come from: a random number between 0 and 9.
public class Ghosts {
    private final Random random;

    public Ghosts(Random random) {
        this.random = random;
    }

    public int next() {
        return random.nextInt(10);
    }
}
```

#### Key.java

```java
// The keys the game cares about. Everything else the player types is NONE.
public enum Key {
    NONE,
    GUZZLE,     // X
    RAISE,      // M
    END_OF_INPUT
}
```

#### PlayerInput.java

```java
import java.time.Duration;

// The game only needs "wait for a start", "look at the keyboard once per step" and "ask again".
// Where the keys come from (keyboard, test, a sleepy ghost hunter) is somebody else's problem.
public interface PlayerInput {
    // Returns false when there is no more input
    boolean waitForStart();

    // Waits one step, then returns the next key that was typed
    Key nextKey(Duration step);

    // Forgets keys that were typed but not used
    void forgetTypedKeys();

    // Returns false for N, or when there is no more input
    boolean anotherGo();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.time.Duration;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;

// Reads the keyboard on a background thread, like INKEY$ on the ZX81,
// so the ghosts keep moving while the player types.
public class ConsoleInput implements PlayerInput {
    private static final int END_OF_INPUT = -1;

    // Keys typed by the player ('\n' is Enter)
    private final BlockingQueue<Integer> keys = new LinkedBlockingQueue<>();
    private boolean ended = false;

    public ConsoleInput() {
        Thread reader = new Thread(() -> {
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
            try {
                String line;
                while ((line = in.readLine()) != null) {
                    for (char key : line.toUpperCase().toCharArray()) {
                        if (key != ' ') keys.add((int) key);
                    }
                    keys.add((int) '\n');
                }
            } catch (IOException ignored) {
                // Treat a broken keyboard as no more input
            }
            keys.add(END_OF_INPUT);
        });
        reader.setDaemon(true);
        reader.start();
    }

    @Override
    public boolean waitForStart() {
        try {
            while (true) {
                int key = keys.take();
                if (key == END_OF_INPUT) return false;
                if (key == '\n') return true;
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        }
    }

    @Override
    public Key nextKey(Duration step) {
        try {
            Thread.sleep(step.toMillis());
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return Key.END_OF_INPUT;
        }

        // Enter does not count as a key
        Integer key;
        while ((key = keys.poll()) != null) {
            if (key == END_OF_INPUT) return Key.END_OF_INPUT;
            if (key == 'X') return Key.GUZZLE;
            if (key == 'M') return Key.RAISE;
            if (key != '\n') return Key.NONE;
        }
        return Key.NONE;
    }

    @Override
    public void forgetTypedKeys() {
        Integer key;
        while ((key = keys.poll()) != null) {
            if (key == END_OF_INPUT) ended = true;
        }
    }

    @Override
    public boolean anotherGo() {
        try {
            while (!ended) {
                int key = keys.take();
                if (key == END_OF_INPUT) ended = true;
                else if (key == 'Y') return true;
                else if (key == 'N') return false;
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
        return false;
    }
}
```

</details>

---

---

<details>
<summary>C++</summary>
<!-- compiles ok -->

```cpp
#include <chrono>
#include <condition_variable>
#include <cstdlib>
#include <deque>
#include <iostream>
#include <mutex>
#include <random>
#include <string>
#include <thread>

using namespace std;

// The speed of the game: how long a ghost waits before it takes a step.
// A lower number makes the ghosts faster.
const int MILLISECONDS_PER_STEP = 200;

const int END_OF_INPUT = -1;
const int NO_KEY = -2;

// Keys typed by the player ('\n' is Enter), filled by a background thread (like INKEY$ on the ZX81)
mutex lock_;
condition_variable changed;
deque<int> keys;

void addKey(int key) {
    lock_guard<mutex> guard(lock_);
    keys.push_back(key);
    changed.notify_one();
}

void readKeys() {
    string line;
    while (getline(cin, line)) {
        for (char key : line) {
            if (key != ' ' && key != '\r') addKey(toupper(static_cast<unsigned char>(key)));
        }
        addKey('\n');
    }
    addKey(END_OF_INPUT);
}

// Waits until there is a key
int waitForKey() {
    unique_lock<mutex> guard(lock_);
    changed.wait(guard, [] { return !keys.empty(); });
    int key = keys.front();
    keys.pop_front();
    return key;
}

// The next key typed, or NO_KEY if there is none. Enter does not count.
int look() {
    lock_guard<mutex> guard(lock_);
    while (!keys.empty()) {
        int key = keys.front();
        keys.pop_front();
        if (key != '\n') return key;
    }
    return NO_KEY;
}

void sleepFor(int milliseconds) {
    this_thread::sleep_for(chrono::milliseconds(milliseconds));
}

void show(int lives, int ghost, int guzzler, int step) {
    cout << "\x1b[2J\x1b[H";
    cout << string(lives, '/') << endl;
    cout << string(step, ' ') << ghost << string(17 - step, ' ') << ":" << guzzler << endl;
}

// Returns the score, or END_OF_INPUT if the input ended
int play(mt19937& random) {
    uniform_int_distribution<int> number(0, 9);
    int score = 0;
    int guzzler = 0;
    int lives = 3;

    while (lives > 0) {
        int ghost = number(random);
        bool caught = false;

        for (int step = 1; step < 18; step++) {
            show(lives, ghost, guzzler, step);
            sleepFor(MILLISECONDS_PER_STEP);

            // Look at the keyboard once per step
            int key = look();
            if (key == END_OF_INPUT) return END_OF_INPUT;

            if (key == 'X' && guzzler == ghost) {
                cout << "GOT IT" << endl;
                cout << "******" << endl;
                sleepFor(500);
                score += 18 - step;
                caught = true;
                break;
            }
            if (key == 'M') guzzler = (guzzler + 1) % 10;
        }

        if (!caught) lives--; // The ghost got through
    }

    return score;
}

bool anotherGo(int score) {
    {
        // Forget old keys, but not the end of the input
        lock_guard<mutex> guard(lock_);
        while (!keys.empty()) {
            int old = keys.front();
            keys.pop_front();
            if (old == END_OF_INPUT) return false;
        }
    }

    cout << "\x1b[2J\x1b[H";
    cout << "YOUR GHOST GUZZLING" << endl;
    cout << "SCORE IS " << score << endl;
    cout << endl;
    cout << "ANOTHER GO ? (PRESS Y OR N)" << endl;

    while (true) {
        int key = waitForKey();
        if (key == END_OF_INPUT || key == 'N') return false;
        if (key == 'Y') return true;
    }
}

// The reader thread may still be waiting for the keyboard, so leave without cleaning up
[[noreturn]] void quit() {
    cout << flush;
    quick_exit(0);
}

int main() {
    thread(readKeys).detach();

    cout << "GHOST GUZZLER" << endl;
    cout << "Type X to guzzle a ghost and M to raise your number. Press Enter after your keys." << endl;
    cout << "Press Enter to start." << endl;
    while (true) {
        int key = waitForKey();
        if (key == END_OF_INPUT) quit();
        if (key == '\n') break;
    }

    mt19937 random(random_device{}());
    while (true) {
        int score = play(random);
        if (score == END_OF_INPUT) quit(); // No more input: give up quietly
        if (!anotherGo(score)) quit();
    }
}
```

</details>

---

## Explanation

A ghost is a number from 0 to 9 that walks across the screen, one step at a time (17 steps in all). Your guzzler is a number too, shown at the right edge after the colon.

Every step the program clears the screen, draws it again and looks at the keyboard **once**. That is what `INKEY$` does: it never waits, so the ghost keeps moving even if you type nothing.

- **M** raises the guzzler's number by one. After 9 it goes back to 0.
- **X** fires the guzzler. It only works if the guzzler's number is the same as the ghost's. Then you score `18 - step`, so the sooner you catch a ghost the more points you get, and a new ghost appears.
- A wrong **X** does nothing, and the ghost walks on.
- A ghost that reaches the end of the screen takes one of your lives (the slashes at the top left). Lose all three and the game is over.

The other languages have no `INKEY$`, so a background thread reads the keyboard and the game looks at one key per step. You type keys and press Enter. After the game, press Y to play again or N to stop.

---

## Challenges

1. **Sound Effects** – Add spooky sound when you lose a life or catch a ghost.
2. **Speed Control** – Change the step time (line 125 on the other computers in the book) to make ghosts faster.
3. **Difficulty Curve** – Reduce starting lives or increase ghost speed over time.
4. **Ghost Count** – Track how many ghosts you’ve caught.
5. **Two-Player Mode** – Add alternating turns for two ghost hunters.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
