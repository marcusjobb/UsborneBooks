# Computer Nightmare

**Book**: _[Creepy Computer Games](https://drive.google.com/file/d/0Bxv0SsvibDMTRUl3SFRONGN0MFk/view?resourcekey=0-kcOvkkPmrMYcDp7xGzxcdg)_   
**Author**: [Brendon Kavanagh, Colin Reynolds, Val Robinson, Alan Ramsey, Keith Campbell, Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

---

## Story

You are a late-night computer addict who’s fallen asleep at the keyboard.
Suddenly, your computer comes alive and starts **hurling numbers and insults** at you!

To survive, you must match the numbers as they appear on the screen.
You begin with a score of **300** — hitting the right number increases it,
missing decreases it. Reach **500** and you break the curse.
Drop to **0**, and you’ll become a slave to your computer forever.

Can you stay sane?

---

## Pseudocode

```plaintext
START
SET score = 300
SET last key = "0"
STORE five computer comments in a list

LOOP
    CLEAR the screen
    PICK a random number N from 1 to 9
    DISPLAY N and the score at different places on the screen

    IF a random number is 0.5 or less THEN
        DISPLAY the comment for the score (score / 100, rounded down)
    END IF
    IF score < 60 THEN DISPLAY "<THERE'S NO HOPE>"
    IF score > 440 THEN DISPLAY "URK! HELP!!"

    LISTEN to the keyboard for a short while
        EACH time a key is pressed, SET last key = that key

    SET score = score - 10
    IF last key = N THEN
        SET score = score + 10 + N * 2
    END IF

    IF score < 0 THEN
        PRINT "YOU'RE NOW MY SLAVE"
        STOP
    END IF
    IF score > 500 THEN
        PRINT "OK. YOU WIN (THIS TIME)"
        STOP
    END IF
END LOOP
```

---

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B[Score = 300, last key = 0]
    B --> C[Clear screen, pick random number N 1-9]
    C --> D[Show N and the score]
    D --> E{Random 0.5 or less?}
    E -->|Yes| F[Show a comment for the score]
    E -->|No| G
    F --> G{Score under 60 or over 440?}
    G -->|Yes| H[Show NO HOPE or URK]
    G -->|No| I
    H --> I[Listen to the keyboard for a short while, remember the last key]
    I --> J[Score = Score - 10]
    J --> K{Last key = N?}
    K -->|Yes| L[Score = Score + 10 + N * 2]
    K -->|No| M
    L --> M{Score under 0?}
    M -->|Yes| N[YOU'RE NOW MY SLAVE]
    M -->|No| O{Score over 500?}
    O -->|Yes| P[OK. YOU WIN - THIS TIME]
    O -->|No| C
    N --> Q[End]
    P --> Q
```

---

## Code

---

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
5 LET F$="0"
10 DIM C$(5,23)
20 LET S=300
30 LET C$(1)="** MICROS RULE! **"
40 LET C$(2)="*PEOPLE ARE STUPID*"
50 LET C$(3)="+A ROBOT FOR PRESIDENT!"
60 LET C$(4)="!COMPUTERS ARE GREAT!"
70 LET C$(5)="*I'M BETTER THAN YOU!*"
80 CLS
90 LET N=INT(RND*9)+1
100 PRINT TAB(5);N
110 PRINT TAB(15);S
120 IF RND>0.5 THEN GOTO 150
130 PRINT
140 PRINT C$(INT(S/100)+1)
150 IF S<60 THEN PRINT "<THERE'S NO HOPE>"
160 IF S>440 THEN PRINT "URK! HELP!!"
170 FOR I=1 TO 10
180 LET A$=INKEY$
190 IF A$<>"" THEN LET F$=A$
200 NEXT I
210 LET S=S-10
220 IF VAL(F$)<>N THEN GOTO 240
230 LET S=S+10+N*2
240 IF S<0 THEN GOTO 270
250 IF S>500 THEN GOTO 290
260 GOTO 80
270 PRINT "YOU'RE NOW MY SLAVE"
280 STOP
290 PRINT "OK. YOU WIN (THIS TIME)"
300 STOP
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

class ComputerNightmare
{
    // The speed of the game: how long each number stays on the screen.
    // A higher number makes the game slower.
    const double SecondsPerTurn = 2.0;

    static readonly string[] Comments =
    {
        "** MICROS RULE! **",
        "*PEOPLE ARE STUPID*",
        "+A ROBOT FOR PRESIDENT!",
        "!COMPUTERS ARE GREAT!",
        "*I'M BETTER THAN YOU!*",
    };

    // Lines typed by the player. null means there is no more input.
    static readonly BlockingCollection<string?> Lines = new();

    static void Main()
    {
        // A background thread reads the keyboard, like INKEY$ on the ZX81
        var reader = new Thread(() =>
        {
            string? line;
            while ((line = Console.ReadLine()) != null) Lines.Add(line);
            Lines.Add(null);
        }) { IsBackground = true };
        reader.Start();

        Console.WriteLine("COMPUTER NIGHTMARE");
        Console.WriteLine("Type the number on the screen and press Enter before it changes.");
        Console.WriteLine("Press Enter to start.");
        if (Lines.Take() is null) return;

        var random = new Random();
        string lastKey = "0";
        int score = 300;

        while (true)
        {
            Console.Write("\x1b[2J\x1b[H");
            int n = random.Next(1, 10);
            Console.WriteLine(new string(' ', 5) + n);
            Console.WriteLine(new string(' ', 15) + score);

            if (random.NextDouble() <= 0.5)
            {
                Console.WriteLine();
                // The book would run out of comments at exactly 500, so stop at the last one
                Console.WriteLine(Comments[Math.Min(score / 100, Comments.Length - 1)]);
            }
            if (score < 60) Console.WriteLine("<THERE'S NO HOPE>");
            if (score > 440) Console.WriteLine("URK! HELP!!");

            // Listen until the time is up. The last key you typed counts, even from an earlier turn.
            DateTime deadline = DateTime.UtcNow.AddSeconds(SecondsPerTurn);
            while (true)
            {
                TimeSpan left = deadline - DateTime.UtcNow;
                if (left <= TimeSpan.Zero || !Lines.TryTake(out string? line, left)) break;
                if (line is null) return; // No more input: give up quietly

                line = line.Trim();
                if (line.Length > 0) lastKey = line.Substring(0, 1);
            }

            score -= 10;
            if (lastKey == n.ToString()) score += 10 + n * 2;

            if (score < 0)
            {
                Console.WriteLine("YOU'RE NOW MY SLAVE");
                return;
            }
            if (score > 500)
            {
                Console.WriteLine("OK. YOU WIN (THIS TIME)");
                return;
            }
        }
    }
}
```

</details>


<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Computer` picks the numbers and does the muttering, `Score` knows when you have won or lost, and `NightmareGame` runs the turns. The keyboard hides behind `IPlayerInput`, so the game never has to know that a background thread is listening. Thirty lines of BASIC became seven files. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same numbers. Type the number and press Enter before it changes.

#### Program.cs

```csharp
// Pick a seed to replay the same numbers: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new NightmareGame(new Computer(random), new ConsoleInput());
game.Run();
```

#### NightmareGame.cs

```csharp
// The game loop: show a number, listen for a while, then settle the score.
public class NightmareGame(Computer computer, IPlayerInput input)
{
    // The speed of the game: how long each number stays on the screen.
    // A higher number makes the game slower.
    public static readonly TimeSpan TimePerNumber = TimeSpan.FromSeconds(2.0);

    private readonly Score score = new();
    private char lastKey = '0'; // The last key you typed counts, even from an earlier turn

    public void Run()
    {
        Console.WriteLine("COMPUTER NIGHTMARE");
        Console.WriteLine("Type the number on the screen and press Enter before it changes.");
        Console.WriteLine("Press Enter to start.");
        if (!input.WaitForStart()) return;

        while (!score.IsLost && !score.IsWon)
        {
            int number = computer.PickNumber();
            Show(number);

            Listening heard = input.Listen(TimePerNumber);
            if (heard.InputEnded) return; // No more input: give up quietly
            if (heard.LastKey is char key) lastKey = key;

            score.Settle(hit: lastKey == (char)('0' + number), number);
        }

        Console.WriteLine(score.IsWon ? "OK. YOU WIN (THIS TIME)" : "YOU'RE NOW MY SLAVE");
    }

    private void Show(int number)
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine(new string(' ', 5) + number);
        Console.WriteLine(new string(' ', 15) + score.Value);

        foreach (string line in computer.Mutter(score.Value))
            Console.WriteLine(line);
    }
}
```

#### Computer.cs

```csharp
// The computer that came alive. It throws numbers at you and says rude things.
public class Computer(Random random)
{
    private static readonly string[] Comments =
    [
        "** MICROS RULE! **",
        "*PEOPLE ARE STUPID*",
        "+A ROBOT FOR PRESIDENT!",
        "!COMPUTERS ARE GREAT!",
        "*I'M BETTER THAN YOU!*",
    ];

    public int PickNumber() => random.Next(1, 10);

    // What the computer says this turn. It gets ruder the better it is doing.
    public IEnumerable<string> Mutter(int score)
    {
        if (random.NextDouble() <= 0.5)
        {
            yield return "";
            // The book would run out of comments at exactly 500, so stop at the last one
            yield return Comments[Math.Min(score / 100, Comments.Length - 1)];
        }
        if (score < 60) yield return "<THERE'S NO HOPE>";
        if (score > 440) yield return "URK! HELP!!";
    }
}
```

#### Score.cs

```csharp
// Your score: start at 300, reach above 500 to win, drop below 0 and you're a slave.
public class Score
{
    public int Value { get; private set; } = 300;

    public bool IsLost => Value < 0;
    public bool IsWon => Value > 500;

    public void Settle(bool hit, int number)
    {
        Value -= 10;
        if (hit) Value += 10 + number * 2;
    }
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "wait for a start" and "listen for keys for a while".
// Where the keys come from (keyboard, test, a sleepy addict) is somebody else's problem.
public interface IPlayerInput
{
    // Returns false when there is no more input
    bool WaitForStart();

    Listening Listen(TimeSpan time);
}
```

#### Listening.cs

```csharp
// What the player typed while the number was on the screen
public record Listening(bool InputEnded, char? LastKey);
```

#### ConsoleInput.cs

```csharp
using System.Collections.Concurrent;

// Reads the keyboard on a background thread, like INKEY$ on the ZX81,
// so the game can keep going while it waits.
public class ConsoleInput : IPlayerInput
{
    private readonly BlockingCollection<string?> lines = new(); // null = no more input

    public ConsoleInput()
    {
        var reader = new Thread(() =>
        {
            string? line;
            while ((line = Console.ReadLine()) != null) lines.Add(line);
            lines.Add(null);
        }) { IsBackground = true };
        reader.Start();
    }

    public bool WaitForStart() => lines.Take() is not null;

    public Listening Listen(TimeSpan time)
    {
        DateTime deadline = DateTime.UtcNow + time;
        char? lastKey = null;

        while (true)
        {
            TimeSpan left = deadline - DateTime.UtcNow;
            if (left <= TimeSpan.Zero || !lines.TryTake(out string? line, left))
                return new Listening(false, lastKey);
            if (line is null)
                return new Listening(true, lastKey);

            line = line.Trim();
            if (line.Length > 0) lastKey = line[0];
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
import queue
import random
import sys
import threading
import time

# The speed of the game: how long each number stays on the screen.
# A higher number makes the game slower.
SECONDS_PER_TURN = 2.0

COMMENTS = [
    "** MICROS RULE! **",
    "*PEOPLE ARE STUPID*",
    "+A ROBOT FOR PRESIDENT!",
    "!COMPUTERS ARE GREAT!",
    "*I'M BETTER THAN YOU!*",
]

# Lines typed by the player. None means there is no more input.
lines = queue.Queue()


def read_lines():
    # A background thread reads the keyboard, like INKEY$ on the ZX81
    for line in sys.stdin:
        lines.put(line)
    lines.put(None)


threading.Thread(target=read_lines, daemon=True).start()

print("COMPUTER NIGHTMARE")
print("Type the number on the screen and press Enter before it changes.")
print("Press Enter to start.", flush=True)
if lines.get() is None:
    sys.exit()

last_key = "0"
score = 300

while True:
    print("\x1b[2J\x1b[H", end="")
    n = random.randint(1, 9)
    print(" " * 5 + str(n))
    print(" " * 15 + str(score))

    if random.random() <= 0.5:
        print()
        # The book would run out of comments at exactly 500, so stop at the last one
        print(COMMENTS[min(score // 100, len(COMMENTS) - 1)])
    if score < 60:
        print("<THERE'S NO HOPE>")
    if score > 440:
        print("URK! HELP!!")
    sys.stdout.flush()

    # Listen until the time is up. The last key you typed counts, even from an earlier turn.
    deadline = time.monotonic() + SECONDS_PER_TURN
    while (left := deadline - time.monotonic()) > 0:
        try:
            line = lines.get(timeout=left)
        except queue.Empty:
            break
        if line is None:
            sys.exit()  # No more input: give up quietly
        line = line.strip()
        if line:
            last_key = line[0]

    score -= 10
    if last_key == str(n):
        score += 10 + n * 2

    if score < 0:
        print("YOU'RE NOW MY SLAVE")
        break
    if score > 500:
        print("OK. YOU WIN (THIS TIME)")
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
import java.util.Optional;
import java.util.Random;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

public class ComputerNightmare {
    // The speed of the game: how long each number stays on the screen.
    // A higher number makes the game slower.
    static final double SECONDS_PER_TURN = 2.0;

    static final String[] COMMENTS = {
        "** MICROS RULE! **",
        "*PEOPLE ARE STUPID*",
        "+A ROBOT FOR PRESIDENT!",
        "!COMPUTERS ARE GREAT!",
        "*I'M BETTER THAN YOU!*",
    };

    // Lines typed by the player. Optional.empty() means there is no more input.
    static final BlockingQueue<Optional<String>> LINES = new LinkedBlockingQueue<>();

    public static void main(String[] args) throws InterruptedException {
        // A background thread reads the keyboard, like INKEY$ on the ZX81
        Thread reader = new Thread(() -> {
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
            try {
                String line;
                while ((line = in.readLine()) != null) LINES.add(Optional.of(line));
            } catch (IOException ignored) {
                // Treat a broken keyboard as no more input
            }
            LINES.add(Optional.empty());
        });
        reader.setDaemon(true);
        reader.start();

        System.out.println("COMPUTER NIGHTMARE");
        System.out.println("Type the number on the screen and press Enter before it changes.");
        System.out.println("Press Enter to start.");
        if (LINES.take().isEmpty()) return;

        Random random = new Random();
        String lastKey = "0";
        int score = 300;

        while (true) {
            System.out.print("\033[2J\033[H");
            int n = random.nextInt(1, 10);
            System.out.println(" ".repeat(5) + n);
            System.out.println(" ".repeat(15) + score);

            if (random.nextDouble() <= 0.5) {
                System.out.println();
                // The book would run out of comments at exactly 500, so stop at the last one
                System.out.println(COMMENTS[Math.min(score / 100, COMMENTS.length - 1)]);
            }
            if (score < 60) System.out.println("<THERE'S NO HOPE>");
            if (score > 440) System.out.println("URK! HELP!!");

            // Listen until the time is up. The last key you typed counts, even from an earlier turn.
            long deadline = System.nanoTime() + (long) (SECONDS_PER_TURN * 1_000_000_000L);
            while (true) {
                long left = deadline - System.nanoTime();
                if (left <= 0) break;
                Optional<String> line = LINES.poll(left, TimeUnit.NANOSECONDS);
                if (line == null) break;
                if (line.isEmpty()) return; // No more input: give up quietly

                String text = line.get().trim();
                if (!text.isEmpty()) lastKey = text.substring(0, 1);
            }

            score -= 10;
            if (lastKey.equals(String.valueOf(n))) score += 10 + n * 2;

            if (score < 0) {
                System.out.println("YOU'RE NOW MY SLAVE");
                return;
            }
            if (score > 500) {
                System.out.println("OK. YOU WIN (THIS TIME)");
                return;
            }
        }
    }
}
```

</details>


<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same numbers.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same numbers: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        NightmareGame game = new NightmareGame(new Computer(random), new ConsoleInput());
        game.run();
    }
}
```

#### NightmareGame.java

```java
import java.time.Duration;

// The game loop: show a number, listen for a while, then settle the score.
public class NightmareGame {
    // The speed of the game: how long each number stays on the screen.
    // A higher number makes the game slower.
    public static final Duration TIME_PER_NUMBER = Duration.ofMillis(2000);

    private final Computer computer;
    private final PlayerInput input;
    private final Score score = new Score();
    private char lastKey = '0'; // The last key you typed counts, even from an earlier turn

    public NightmareGame(Computer computer, PlayerInput input) {
        this.computer = computer;
        this.input = input;
    }

    public void run() {
        System.out.println("COMPUTER NIGHTMARE");
        System.out.println("Type the number on the screen and press Enter before it changes.");
        System.out.println("Press Enter to start.");
        if (!input.waitForStart()) return;

        while (!score.isLost() && !score.isWon()) {
            int number = computer.pickNumber();
            show(number);

            Listening heard = input.listen(TIME_PER_NUMBER);
            if (heard.inputEnded()) return; // No more input: give up quietly
            if (heard.lastKey() != null) lastKey = heard.lastKey();

            score.settle(lastKey == (char) ('0' + number), number);
        }

        System.out.println(score.isWon() ? "OK. YOU WIN (THIS TIME)" : "YOU'RE NOW MY SLAVE");
    }

    private void show(int number) {
        System.out.print("\033[2J\033[H");
        System.out.println(" ".repeat(5) + number);
        System.out.println(" ".repeat(15) + score.value());

        for (String line : computer.mutter(score.value()))
            System.out.println(line);
    }
}
```

#### Computer.java

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

// The computer that came alive. It throws numbers at you and says rude things.
public class Computer {
    private static final String[] COMMENTS = {
        "** MICROS RULE! **",
        "*PEOPLE ARE STUPID*",
        "+A ROBOT FOR PRESIDENT!",
        "!COMPUTERS ARE GREAT!",
        "*I'M BETTER THAN YOU!*",
    };

    private final Random random;

    public Computer(Random random) {
        this.random = random;
    }

    public int pickNumber() {
        return random.nextInt(1, 10);
    }

    // What the computer says this turn. It gets ruder the better it is doing.
    public List<String> mutter(int score) {
        List<String> lines = new ArrayList<>();
        if (random.nextDouble() <= 0.5) {
            lines.add("");
            // The book would run out of comments at exactly 500, so stop at the last one
            lines.add(COMMENTS[Math.min(score / 100, COMMENTS.length - 1)]);
        }
        if (score < 60) lines.add("<THERE'S NO HOPE>");
        if (score > 440) lines.add("URK! HELP!!");
        return lines;
    }
}
```

#### Score.java

```java
// Your score: start at 300, reach above 500 to win, drop below 0 and you're a slave.
public class Score {
    private int value = 300;

    public int value() { return value; }
    public boolean isLost() { return value < 0; }
    public boolean isWon() { return value > 500; }

    public void settle(boolean hit, int number) {
        value -= 10;
        if (hit) value += 10 + number * 2;
    }
}
```

#### PlayerInput.java

```java
import java.time.Duration;

// The game only needs "wait for a start" and "listen for keys for a while".
// Where the keys come from (keyboard, test, a sleepy addict) is somebody else's problem.
public interface PlayerInput {
    // Returns false when there is no more input
    boolean waitForStart();

    Listening listen(Duration time);
}
```

#### Listening.java

```java
// What the player typed while the number was on the screen (lastKey is null if nothing)
public record Listening(boolean inputEnded, Character lastKey) {
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.time.Duration;
import java.util.Optional;
import java.util.concurrent.BlockingQueue;
import java.util.concurrent.LinkedBlockingQueue;
import java.util.concurrent.TimeUnit;

// Reads the keyboard on a background thread, like INKEY$ on the ZX81,
// so the game can keep going while it waits.
public class ConsoleInput implements PlayerInput {
    // Optional.empty() means there is no more input
    private final BlockingQueue<Optional<String>> lines = new LinkedBlockingQueue<>();

    public ConsoleInput() {
        Thread reader = new Thread(() -> {
            BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
            try {
                String line;
                while ((line = in.readLine()) != null) lines.add(Optional.of(line));
            } catch (IOException ignored) {
                // Treat a broken keyboard as no more input
            }
            lines.add(Optional.empty());
        });
        reader.setDaemon(true);
        reader.start();
    }

    @Override
    public boolean waitForStart() {
        try {
            return lines.take().isPresent();
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return false;
        }
    }

    @Override
    public Listening listen(Duration time) {
        long deadline = System.nanoTime() + time.toNanos();
        Character lastKey = null;

        try {
            while (true) {
                long left = deadline - System.nanoTime();
                if (left <= 0) return new Listening(false, lastKey);

                Optional<String> line = lines.poll(left, TimeUnit.NANOSECONDS);
                if (line == null) return new Listening(false, lastKey);
                if (line.isEmpty()) return new Listening(true, lastKey);

                String text = line.get().trim();
                if (!text.isEmpty()) lastKey = text.charAt(0);
            }
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return new Listening(true, lastKey);
        }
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
#include <algorithm>
#include <chrono>
#include <cstdlib>
#include <condition_variable>
#include <deque>
#include <iostream>
#include <mutex>
#include <random>
#include <string>
#include <thread>

using namespace std;
using Clock = chrono::steady_clock;

// The speed of the game: how long each number stays on the screen.
// A higher number makes the game slower.
const double SECONDS_PER_TURN = 2.0;

const string COMMENTS[] = {
    "** MICROS RULE! **",
    "*PEOPLE ARE STUPID*",
    "+A ROBOT FOR PRESIDENT!",
    "!COMPUTERS ARE GREAT!",
    "*I'M BETTER THAN YOU!*",
};

// Lines typed by the player, filled by a background thread (like INKEY$ on the ZX81)
mutex lock_;
condition_variable changed;
deque<string> lines;
bool endOfInput = false;

void readLines() {
    string line;
    while (getline(cin, line)) {
        lock_guard<mutex> guard(lock_);
        lines.push_back(line);
        changed.notify_one();
    }
    lock_guard<mutex> guard(lock_);
    endOfInput = true;
    changed.notify_one();
}

enum class Got { Line, Timeout, End };

// Waits for the next line until the deadline
Got nextLine(Clock::time_point deadline, string& line) {
    unique_lock<mutex> guard(lock_);
    if (!changed.wait_until(guard, deadline, [] { return !lines.empty() || endOfInput; }))
        return Got::Timeout;
    if (lines.empty()) return Got::End;
    line = lines.front();
    lines.pop_front();
    return Got::Line;
}

// The reader thread may still be waiting for the keyboard, so leave without cleaning up
[[noreturn]] void quit() {
    cout << flush;
    quick_exit(0);
}

int main() {
    thread(readLines).detach();

    cout << "COMPUTER NIGHTMARE" << endl;
    cout << "Type the number on the screen and press Enter before it changes." << endl;
    cout << "Press Enter to start." << endl;
    string line;
    if (nextLine(Clock::now() + chrono::hours(24), line) != Got::Line) quit();

    mt19937 random(random_device{}());
    uniform_int_distribution<int> number(1, 9);
    uniform_real_distribution<double> chance(0.0, 1.0);

    char lastKey = '0';
    int score = 300;

    while (true) {
        cout << "\x1b[2J\x1b[H";
        int n = number(random);
        cout << string(5, ' ') << n << endl;
        cout << string(15, ' ') << score << endl;

        if (chance(random) <= 0.5) {
            cout << endl;
            // The book would run out of comments at exactly 500, so stop at the last one
            cout << COMMENTS[min(score / 100, 4)] << endl;
        }
        if (score < 60) cout << "<THERE'S NO HOPE>" << endl;
        if (score > 440) cout << "URK! HELP!!" << endl;

        // Listen until the time is up. The last key you typed counts, even from an earlier turn.
        auto deadline = Clock::now() + chrono::duration_cast<Clock::duration>(
                                           chrono::duration<double>(SECONDS_PER_TURN));
        while (true) {
            Got got = nextLine(deadline, line);
            if (got == Got::Timeout) break;
            if (got == Got::End) quit(); // No more input: give up quietly

            auto first = line.find_first_not_of(" \t\r");
            if (first != string::npos) lastKey = line[first];
        }

        score -= 10;
        if (lastKey == '0' + n) score += 10 + n * 2;

        if (score < 0) {
            cout << "YOU'RE NOW MY SLAVE" << endl;
            quit();
        }
        if (score > 500) {
            cout << "OK. YOU WIN (THIS TIME)" << endl;
            quit();
        }
    }
}
```

</details>

---

## Explanation

The computer shows a random number (1-9) and your score. You have a short while to type the same number. The speed of the game is one constant, `SecondsPerTurn` (the book's `FOR I=1 TO 10` loop on line 170), and a higher number makes the game slower.

- **The last key counts.** Like `INKEY$` in the book, the program remembers the last key you pressed, even if you pressed it during an earlier turn. So pressing the right number early still works, and so does holding on to an old key.
- **Every turn costs 10 points.** Hit the right number and you get `10 + number * 2` back.
- **You win above 500** and lose below 0. In the book the checks are `S>500` and `S<0`, so exactly 500 or exactly 0 keeps the game going.
- **The computer mutters** on about half of the turns. Its comment depends on your score: the better the computer is doing, the ruder it is. The book picks it with `C$(INT(S/100)+1)`, which would run out of comments at exactly 500, so the modern versions stop at the last one.
- **Keyboard:** the ZX81 reads keys while the program runs. The modern versions read a line on a background thread, so you type the number and press Enter.

---

## Challenges

1. **Variable speed** – Adjust how fast the numbers appear depending on score.
2. **Insult bank** – Add more taunts or make them trigger based on your mistakes.
3. **Letter mode** – Modify the code to display letters instead of numbers.
4. **Double trouble** – Occasionally show two numbers and require both to be pressed in order.
5. **Memory overload** – Add a timer penalty if you wait too long before responding.

---

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s.
The books are free to download for personal or educational use from
[Usborne’s Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books).
Programs and adaptations may **not** be used for commercial purposes.

Return to [Creepy Computer Games](./).
