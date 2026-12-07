# Robospy

**Book**: _[Computer Spy Games](https://drive.google.com/file/d/0Bxv0SsvibDMTdGY0VEQzSGZnelU/view?resourcekey=0-twRy7ZBMfpwWVPpIrYm3rA)_  

**Author**: [Jenny Tyler and Chris Oxlade](https://github.com/marcusjobb/UsborneBooks)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)  

## Story

You are in control of Robospy — a unique remote-operation tracking device which secretly follows enemy agents. You receive details of an agent's movements through the streets — whether he turns left or right — and you must copy these movements exactly when you send signals to Robospy, so that it can stay in touch with the agent.

Unfortunately the agent knows that Robospy is following him. He makes your job harder the longer it keeps up. He has also managed to tamper with your signalling device, re-arranging the keys in an attempt to confuse you. This means that you press L (for left) with your right hand and R (for right) with your left. Can you stick with him, or will he shake you off?

## Pseudocode

```plaintext
SET high_score = 0
LOOP forever
    PRINT "PRESS G TO GO" and wait for G
    SET score = 0, length = 1, rounds_at_length = 0
    LOOP until mistake
        IF 5 rounds have been played at this length THEN
            increase length, reset rounds_at_length
        END IF
        GENERATE a random route of Left/Right turns, `length` long
        CLEAR the screen and SHOW the route
        WAIT 200 * length * speed loops
        CLEAR the screen and PRINT "WHAT WERE THE DIRECTIONS"
        FOR each turn in the route
            READ L or R from the player (other keys are ignored)
            IF it differs from the turn THEN mark mistake
        END FOR
        IF no mistake THEN ADD length to score
        IF score >= high_score THEN SET high_score = score
        IF mistake THEN PRINT "YOU LOST HIM! SOME SPY!"
        PRINT score and high score
        IF no mistake THEN WAIT 500 * speed loops
    END LOOP
END LOOP
```

## Flowchart

```mermaid
flowchart TD
    Start --> Init[Set high score to 0]
    Init --> Go[Print PRESS G TO GO and wait for G]
    Go --> NewGame[Reset score, length 1]
    NewGame --> Grow{5 rounds at this length?}
    Grow -->|Yes| Longer[Increase length]
    Grow -->|No| Gen
    Longer --> Gen[Generate random Left/Right route]
    Gen --> Show[Show the route, then wait]
    Show --> Ask[Clear screen and ask for the directions]
    Ask --> Check{All correct?}
    Check -->|Yes| Add[Add length to score]
    Add --> High[Update high score]
    High --> Scores[Show score and high score]
    Scores --> Pause[Short pause]
    Pause --> Grow
    Check -->|No| High2[Update high score]
    High2 --> Lost["Print: YOU LOST HIM! SOME SPY!"]
    Lost --> Scores2[Show score and high score]
    Scores2 --> Go
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- zx81 ok -->

```basic
10 LET SP=0.3
20 CLS
30 LET H=0
40 LET K=0
42 LET S=0
44 LET L=1
50 PRINT ">>> ROBOSPY <<<"
55 PRINT
60 PRINT "PRESS G TO GO"
70 LET C$=INKEY$
80 IF C$<>"G" THEN GOTO 70
90 CLS
92 PRINT
94 PRINT
100 IF K<>5 THEN GOTO 110
102 LET L=L+1
104 LET K=0
110 LET M$=""
120 LET C$=""
130 FOR T=1 TO L
140 LET N=RND
150 IF N<0.5 THEN GOTO 180
160 PRINT "LEFT"
165 LET M$=M$+"L"
170 GOTO 200
180 PRINT "RIGHT"
185 LET M$=M$+"R"
200 NEXT T
210 LET K=K+1
220 FOR D=1 TO 200*L*SP
230 LET C$=INKEY$
240 NEXT D
250 CLS
252 PRINT
254 PRINT
260 LET E=0
270 PRINT "WHAT WERE THE DIRECTIONS"
280 FOR T=1 TO L
290 PRINT "?";
300 LET C$=INKEY$
310 IF C$<>"R" AND C$<>"L" THEN GOTO 300
320 PRINT C$
330 IF INKEY$<>"" THEN GOTO 330
340 IF C$<>M$(T) THEN LET E=1
350 NEXT T
360 IF E=0 THEN LET S=S+L
370 IF S>=H THEN LET H=S
380 IF E=1 THEN PRINT "YOU LOST HIM. SOME SPY."
390 PRINT "SCORE = ";S
400 PRINT "HIGH SCORE = ";H
410 IF E=1 THEN GOTO 40
420 FOR D=1 TO 500*SP
430 NEXT D
440 GOTO 90
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Collections.Generic;
using System.Globalization;
using System.Text;
using System.Threading;

class Robospy
{
    static readonly Random rnd = new Random();
    static readonly Queue<char> pending = new Queue<char>();

    static void Main(string[] args)
    {
        // Line 10: the speed of the game. Lower is faster.
        // Try: dotnet run -- 0.1
        double sp = 0.3;
        if (args.Length > 0 &&
            double.TryParse(args[0], NumberStyles.Float, CultureInfo.InvariantCulture, out double given) &&
            given > 0)
            sp = given;

        int h = 0; // The high score lives for the whole session

        while (true) // Line 40: a new game
        {
            int k = 0, s = 0, l = 1;
            Console.WriteLine(">>> ROBOSPY <<<");
            Console.WriteLine();
            Console.WriteLine("PRESS G TO GO");
            if (!WaitForKey(c => c == 'G')) return;

            while (true) // Line 90: a new round
            {
                NewScreen();
                if (k == 5) { l++; k = 0; }

                var m = new StringBuilder();
                for (int t = 1; t <= l; t++)
                {
                    if (rnd.NextDouble() >= 0.5) { Console.WriteLine("LEFT"); m.Append('L'); }
                    else { Console.WriteLine("RIGHT"); m.Append('R'); }
                }
                k++;
                Thread.Sleep((int)(200 * l * sp * 10)); // 200*L*SP loops, 10 ms each

                NewScreen();
                bool e = false;
                Console.WriteLine("WHAT WERE THE DIRECTIONS");
                for (int t = 0; t < l; t++)
                {
                    Console.Write("?");
                    char? c = WaitForKey(x => x == 'L' || x == 'R') ? lastKey : null;
                    if (c is null) return; // No more input: give up quietly
                    Console.WriteLine(c.Value);
                    if (c.Value != m[t]) e = true;
                }

                if (!e) s += l;
                if (s >= h) h = s;
                if (e) Console.WriteLine("YOU LOST HIM! SOME SPY!");
                Console.WriteLine($"SCORE = {s}");
                Console.WriteLine($"HIGH SCORE = {h}");
                if (e) break;

                Thread.Sleep((int)(500 * sp * 10));
            }
        }
    }

    static char lastKey;

    // Waits for an accepted key, like INKEY$ in a loop. Other keys are ignored.
    // Returns false when there is no more input.
    static bool WaitForKey(Func<char, bool> accepts)
    {
        while (true)
        {
            while (pending.Count == 0)
            {
                string? line = Console.ReadLine();
                if (line is null) return false;
                foreach (char ch in line.ToUpper()) pending.Enqueue(ch);
            }
            lastKey = pending.Dequeue();
            if (accepts(lastKey)) return true;
        }
    }

    static void NewScreen()
    {
        Console.Write("\x1b[2J\x1b[H"); // CLS
        Console.WriteLine();
        Console.WriteLine();
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Route` holds the agent's turns, `Level` decides how long they get, `Scoreboard` keeps the score and the high score, and `Pace` owns the book's `SP` speed. `RobospyGame` runs the rounds, and the keyboard hides behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42 0.1` to replay game 42 at a faster speed.

#### Program.cs

```csharp
using System.Globalization;

// Pick a seed to replay the same game, and a speed (lower is faster):
//   dotnet run -- 42 0.1
var random = args.Length > 0 && int.TryParse(args[0], out int seed) ? new Random(seed) : new Random();

double speed = 0.3;
if (args.Length > 1 &&
    double.TryParse(args[1], NumberStyles.Float, CultureInfo.InvariantCulture, out double given) &&
    given > 0)
    speed = given;

var game = new RobospyGame(random, new ConsoleInput(), new Pace(speed));
game.Run();
```

#### RobospyGame.cs

```csharp
// The game loop: watch the agent, then repeat his turns from memory.
public class RobospyGame(Random random, IPlayerInput input, Pace pace)
{
    private readonly Scoreboard scoreboard = new();

    public void Run()
    {
        while (true)
        {
            Console.WriteLine(">>> ROBOSPY <<<");
            Console.WriteLine();
            Console.WriteLine("PRESS G TO GO");
            if (!input.WaitForGo()) return;

            scoreboard.StartGame();
            if (!PlayUntilLost()) return; // No more input
        }
    }

    // Plays rounds until you lose him. Returns false if the input ran out.
    private bool PlayUntilLost()
    {
        var level = new Level();

        while (true)
        {
            level.NextRound();
            Route route = Route.Generate(level.Length, random);

            Screen.Clear();
            Screen.Show(route);
            pace.Watch(level.Length);

            Screen.Clear();
            Console.WriteLine("WHAT WERE THE DIRECTIONS");

            bool correct = true;
            for (int i = 0; i < route.Length; i++)
            {
                Console.Write("?");
                Direction? answer = input.NextDirection();
                if (answer is null) return false;

                Screen.Echo(answer.Value);
                if (!route.Matches(i, answer.Value)) correct = false;
            }

            if (correct) scoreboard.Add(level.Length);
            scoreboard.Record();

            if (!correct) Console.WriteLine("YOU LOST HIM! SOME SPY!");
            Console.WriteLine($"SCORE = {scoreboard.Score}");
            Console.WriteLine($"HIGH SCORE = {scoreboard.High}");
            if (!correct) return true;

            pace.Breathe();
        }
    }
}
```

#### Direction.cs

```csharp
public enum Direction
{
    Left,
    Right,
}
```

#### Route.cs

```csharp
// The turns the agent takes. The route knows nothing about the screen.
public class Route
{
    private readonly List<Direction> turns;

    private Route(List<Direction> turns)
    {
        this.turns = turns;
    }

    public int Length => turns.Count;

    public IReadOnlyList<Direction> Turns => turns;

    public static Route Generate(int length, Random random)
    {
        var turns = new List<Direction>();
        for (int i = 0; i < length; i++)
            turns.Add(random.NextDouble() >= 0.5 ? Direction.Left : Direction.Right);
        return new Route(turns);
    }

    public bool Matches(int index, Direction guess) => turns[index] == guess;
}
```

#### Level.cs

```csharp
// Every five rounds the route gets one turn longer.
public class Level
{
    private const int RoundsPerLength = 5;
    private int roundsAtThisLength;

    public int Length { get; private set; } = 1;

    public void NextRound()
    {
        if (roundsAtThisLength == RoundsPerLength)
        {
            Length++;
            roundsAtThisLength = 0;
        }
        roundsAtThisLength++;
    }
}
```

#### Scoreboard.cs

```csharp
// The score for this game and the high score for the whole session.
public class Scoreboard
{
    public int Score { get; private set; }

    public int High { get; private set; }

    public void StartGame() => Score = 0;

    public void Add(int points) => Score += points;

    public void Record()
    {
        if (Score >= High) High = Score;
    }
}
```

#### Pace.cs

```csharp
// How long things stay on screen. The book calls this SP, and a lower
// number means a faster game. Each loop in the book is worth 10 ms here.
public class Pace(double speed)
{
    private const int MillisecondsPerLoop = 10;

    // 200 * L * SP loops while the agent's turns are on screen
    public void Watch(int length) => Thread.Sleep((int)(200 * length * speed * MillisecondsPerLoop));

    // 500 * SP loops after a correct round
    public void Breathe() => Thread.Sleep((int)(500 * speed * MillisecondsPerLoop));
}
```

#### Screen.cs

```csharp
public static class Screen
{
    // CLS, then two empty lines, like the book
    public static void Clear()
    {
        Console.Write("\x1b[2J\x1b[H");
        Console.WriteLine();
        Console.WriteLine();
    }

    public static void Show(Route route)
    {
        foreach (Direction turn in route.Turns)
            Console.WriteLine(turn == Direction.Left ? "LEFT" : "RIGHT");
    }

    public static void Echo(Direction answer) => Console.WriteLine(answer == Direction.Left ? "L" : "R");
}
```

#### IPlayerInput.cs

```csharp
// What the game needs from the player. Where it comes from
// (keyboard, test, a very forgetful spy) is somebody else's problem.
public interface IPlayerInput
{
    // Waits for G. False when there is no more input.
    bool WaitForGo();

    // Waits for L or R. Null when there is no more input.
    Direction? NextDirection();
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    private readonly Queue<char> pending = new();

    public bool WaitForGo() => WaitFor(c => c == 'G') is not null;

    public Direction? NextDirection()
    {
        char? key = WaitFor(c => c == 'L' || c == 'R');
        if (key is null) return null;
        return key == 'L' ? Direction.Left : Direction.Right;
    }

    // Like INKEY$ in a loop: other keys are ignored
    private char? WaitFor(Func<char, bool> accepts)
    {
        while (true)
        {
            while (pending.Count == 0)
            {
                string? line = Console.ReadLine();
                if (line is null) return null;
                foreach (char ch in line.ToUpper()) pending.Enqueue(ch);
            }

            char key = pending.Dequeue();
            if (accepts(key)) return key;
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
import sys
import time

pending = []


def new_screen():
    print("\x1b[2J\x1b[H", end="")  # CLS
    print()
    print()


def wait_for_key(accepts):
    """Waits for an accepted key, like INKEY$ in a loop. Other keys are ignored.
    Returns None when there is no more input."""
    while True:
        while not pending:
            try:
                line = input()
            except EOFError:
                return None
            pending.extend(line.upper())
        key = pending.pop(0)
        if accepts(key):
            return key


def robospy(sp=0.3):
    h = 0  # The high score lives for the whole session

    while True:  # Line 40: a new game
        k, s, l = 0, 0, 1
        print(">>> ROBOSPY <<<")
        print()
        print("PRESS G TO GO")
        if wait_for_key(lambda c: c == "G") is None:
            return

        while True:  # Line 90: a new round
            new_screen()
            if k == 5:
                l += 1
                k = 0

            m = ""
            for _ in range(l):
                if random.random() >= 0.5:
                    print("LEFT")
                    m += "L"
                else:
                    print("RIGHT")
                    m += "R"
            sys.stdout.flush()
            k += 1
            time.sleep(200 * l * sp * 10 / 1000)  # 200*L*SP loops, 10 ms each

            new_screen()
            e = False
            print("WHAT WERE THE DIRECTIONS")
            for t in range(l):
                print("?", end="", flush=True)
                c = wait_for_key(lambda x: x in ("L", "R"))
                if c is None:
                    return  # No more input: give up quietly
                print(c)
                if c != m[t]:
                    e = True

            if not e:
                s += l
            if s >= h:
                h = s
            if e:
                print("YOU LOST HIM! SOME SPY!")
            print(f"SCORE = {s}")
            print(f"HIGH SCORE = {h}", flush=True)
            if e:
                break

            time.sleep(500 * sp * 10 / 1000)


if __name__ == "__main__":
    # Line 10: the speed of the game. Lower is faster. Try: python3 robospy.py 0.1
    speed = 0.3
    if len(sys.argv) > 1:
        try:
            if float(sys.argv[1]) > 0:
                speed = float(sys.argv[1])
        except ValueError:
            pass
    robospy(speed)
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Random;
import java.util.Scanner;
import java.util.function.IntPredicate;

public class Robospy {
    static final Random rnd = new Random();
    static final Scanner scanner = new Scanner(System.in);
    static final Deque<Character> pending = new ArrayDeque<>();

    public static void main(String[] args) throws InterruptedException {
        // Line 10: the speed of the game. Lower is faster.
        // Try: java Robospy 0.1
        double sp = 0.3;
        if (args.length > 0) {
            try {
                double given = Double.parseDouble(args[0]);
                if (given > 0) sp = given;
            } catch (NumberFormatException ignored) {
                // Keep the default speed
            }
        }

        int h = 0; // The high score lives for the whole session

        while (true) { // Line 40: a new game
            int k = 0, s = 0, l = 1;
            System.out.println(">>> ROBOSPY <<<");
            System.out.println();
            System.out.println("PRESS G TO GO");
            if (waitForKey(c -> c == 'G') < 0) return;

            while (true) { // Line 90: a new round
                newScreen();
                if (k == 5) { l++; k = 0; }

                StringBuilder m = new StringBuilder();
                for (int t = 1; t <= l; t++) {
                    if (rnd.nextDouble() >= 0.5) { System.out.println("LEFT"); m.append('L'); }
                    else { System.out.println("RIGHT"); m.append('R'); }
                }
                k++;
                Thread.sleep((long) (200 * l * sp * 10)); // 200*L*SP loops, 10 ms each

                newScreen();
                boolean e = false;
                System.out.println("WHAT WERE THE DIRECTIONS");
                for (int t = 0; t < l; t++) {
                    System.out.print("?");
                    System.out.flush();
                    int c = waitForKey(x -> x == 'L' || x == 'R');
                    if (c < 0) return; // No more input: give up quietly
                    System.out.println((char) c);
                    if (c != m.charAt(t)) e = true;
                }

                if (!e) s += l;
                if (s >= h) h = s;
                if (e) System.out.println("YOU LOST HIM! SOME SPY!");
                System.out.println("SCORE = " + s);
                System.out.println("HIGH SCORE = " + h);
                if (e) break;

                Thread.sleep((long) (500 * sp * 10));
            }
        }
    }

    // Waits for an accepted key, like INKEY$ in a loop. Other keys are ignored.
    // Returns -1 when there is no more input.
    static int waitForKey(IntPredicate accepts) {
        while (true) {
            while (pending.isEmpty()) {
                if (!scanner.hasNextLine()) return -1;
                for (char ch : scanner.nextLine().toUpperCase().toCharArray()) pending.add(ch);
            }
            char key = pending.poll();
            if (accepts.test(key)) return key;
        }
    }

    static void newScreen() {
        System.out.print("\u001b[2J\u001b[H"); // CLS
        System.out.println();
        System.out.println();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `Route` holds the agent's turns, `Level` decides how long they get, `Scoreboard` keeps the score and the high score, and `Pace` owns the book's `SP` speed. `RobospyGame` runs the rounds, and the keyboard hides behind `PlayerInput`.

Run it with `java Main`, or `java Main 42 0.1` to replay game 42 at a faster speed.

#### Main.java

```java
// Pick a seed to replay the same game, and a speed (lower is faster):
//   java Main 42 0.1
public class Main {
    public static void main(String[] args) {
        java.util.Random random = new java.util.Random();
        if (args.length > 0) {
            try {
                random = new java.util.Random(Long.parseLong(args[0]));
            } catch (NumberFormatException ignored) {
                // Not a number: play a random game
            }
        }

        double speed = 0.3;
        if (args.length > 1) {
            try {
                double given = Double.parseDouble(args[1]);
                if (given > 0) speed = given;
            } catch (NumberFormatException ignored) {
                // Keep the default speed
            }
        }

        new RobospyGame(random, new ConsoleInput(), new Pace(speed)).run();
    }
}
```

#### RobospyGame.java

```java
import java.util.Random;

// The game loop: watch the agent, then repeat his turns from memory.
public class RobospyGame {
    private final Random random;
    private final PlayerInput input;
    private final Pace pace;
    private final Scoreboard scoreboard = new Scoreboard();

    public RobospyGame(Random random, PlayerInput input, Pace pace) {
        this.random = random;
        this.input = input;
        this.pace = pace;
    }

    public void run() {
        while (true) {
            System.out.println(">>> ROBOSPY <<<");
            System.out.println();
            System.out.println("PRESS G TO GO");
            if (!input.waitForGo()) return;

            scoreboard.startGame();
            if (!playUntilLost()) return; // No more input
        }
    }

    // Plays rounds until you lose him. Returns false if the input ran out.
    private boolean playUntilLost() {
        Level level = new Level();

        while (true) {
            level.nextRound();
            Route route = Route.generate(level.length(), random);

            Screen.clear();
            Screen.show(route);
            pace.watch(level.length());

            Screen.clear();
            System.out.println("WHAT WERE THE DIRECTIONS");

            boolean correct = true;
            for (int i = 0; i < route.length(); i++) {
                System.out.print("?");
                System.out.flush();
                Direction answer = input.nextDirection();
                if (answer == null) return false;

                Screen.echo(answer);
                if (!route.matches(i, answer)) correct = false;
            }

            if (correct) scoreboard.add(level.length());
            scoreboard.record();

            if (!correct) System.out.println("YOU LOST HIM! SOME SPY!");
            System.out.println("SCORE = " + scoreboard.score());
            System.out.println("HIGH SCORE = " + scoreboard.high());
            if (!correct) return true;

            pace.breathe();
        }
    }
}
```

#### Direction.java

```java
public enum Direction {
    LEFT,
    RIGHT
}
```

#### Route.java

```java
import java.util.ArrayList;
import java.util.List;
import java.util.Random;

// The turns the agent takes. The route knows nothing about the screen.
public class Route {
    private final List<Direction> turns;

    private Route(List<Direction> turns) {
        this.turns = turns;
    }

    public static Route generate(int length, Random random) {
        List<Direction> turns = new ArrayList<>();
        for (int i = 0; i < length; i++) {
            turns.add(random.nextDouble() >= 0.5 ? Direction.LEFT : Direction.RIGHT);
        }
        return new Route(turns);
    }

    public int length() {
        return turns.size();
    }

    public List<Direction> turns() {
        return turns;
    }

    public boolean matches(int index, Direction guess) {
        return turns.get(index) == guess;
    }
}
```

#### Level.java

```java
// Every five rounds the route gets one turn longer.
public class Level {
    private static final int ROUNDS_PER_LENGTH = 5;
    private int length = 1;
    private int roundsAtThisLength = 0;

    public void nextRound() {
        if (roundsAtThisLength == ROUNDS_PER_LENGTH) {
            length++;
            roundsAtThisLength = 0;
        }
        roundsAtThisLength++;
    }

    public int length() {
        return length;
    }
}
```

#### Scoreboard.java

```java
// The score for this game and the high score for the whole session.
public class Scoreboard {
    private int score = 0;
    private int high = 0;

    public void startGame() {
        score = 0;
    }

    public void add(int points) {
        score += points;
    }

    public void record() {
        if (score >= high) high = score;
    }

    public int score() {
        return score;
    }

    public int high() {
        return high;
    }
}
```

#### Pace.java

```java
// How long things stay on screen. The book calls this SP, and a lower
// number means a faster game. Each loop in the book is worth 10 ms here.
public class Pace {
    private static final int MILLISECONDS_PER_LOOP = 10;
    private final double speed;

    public Pace(double speed) {
        this.speed = speed;
    }

    // 200 * L * SP loops while the agent's turns are on screen
    public void watch(int length) {
        sleep((long) (200 * length * speed * MILLISECONDS_PER_LOOP));
    }

    // 500 * SP loops after a correct round
    public void breathe() {
        sleep((long) (500 * speed * MILLISECONDS_PER_LOOP));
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

#### Screen.java

```java
public class Screen {
    // CLS, then two empty lines, like the book
    public static void clear() {
        System.out.print("\u001b[2J\u001b[H");
        System.out.println();
        System.out.println();
    }

    public static void show(Route route) {
        for (Direction turn : route.turns()) {
            System.out.println(turn == Direction.LEFT ? "LEFT" : "RIGHT");
        }
    }

    public static void echo(Direction answer) {
        System.out.println(answer == Direction.LEFT ? "L" : "R");
    }
}
```

#### PlayerInput.java

```java
// What the game needs from the player. Where it comes from
// (keyboard, test, a very forgetful spy) is somebody else's problem.
public interface PlayerInput {
    // Waits for G. False when there is no more input.
    boolean waitForGo();

    // Waits for L or R. Null when there is no more input.
    Direction nextDirection();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayDeque;
import java.util.Queue;

public class ConsoleInput implements PlayerInput {
    private final BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));
    private final Queue<Character> pending = new ArrayDeque<>();

    @Override
    public boolean waitForGo() {
        return waitFor("G") != null;
    }

    @Override
    public Direction nextDirection() {
        Character key = waitFor("LR");
        if (key == null) return null;
        return key == 'L' ? Direction.LEFT : Direction.RIGHT;
    }

    // Like INKEY$ in a loop: other keys are ignored
    private Character waitFor(String accepted) {
        while (true) {
            while (pending.isEmpty()) {
                String line;
                try {
                    line = reader.readLine();
                } catch (IOException e) {
                    return null;
                }
                if (line == null) return null;
                for (char ch : line.toUpperCase().toCharArray()) pending.add(ch);
            }

            char key = pending.remove();
            if (accepted.indexOf(key) >= 0) return key;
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
#include <deque>
#include <random>
#include <thread>
#include <chrono>
#include <cctype>
#include <cstdlib>
#include <functional>

std::mt19937 rng(std::random_device{}());
std::deque<char> pending;

double rnd() {
    return std::uniform_real_distribution<double>(0.0, 1.0)(rng);
}

void sleepMs(double ms) {
    std::this_thread::sleep_for(std::chrono::milliseconds(static_cast<long>(ms)));
}

void newScreen() {
    std::cout << "\x1b[2J\x1b[H"; // CLS
    std::cout << "\n\n";
}

// Waits for an accepted key, like INKEY$ in a loop. Other keys are ignored.
// Returns 0 when there is no more input.
char waitForKey(const std::function<bool(char)>& accepts) {
    while (true) {
        while (pending.empty()) {
            std::string line;
            if (!std::getline(std::cin, line)) return 0;
            for (char ch : line) pending.push_back(static_cast<char>(std::toupper(static_cast<unsigned char>(ch))));
        }
        char key = pending.front();
        pending.pop_front();
        if (accepts(key)) return key;
    }
}

int main(int argc, char** argv) {
    // Line 10: the speed of the game. Lower is faster. Try: ./robospy 0.1
    double sp = 0.3;
    if (argc > 1) {
        char* end = nullptr;
        double given = std::strtod(argv[1], &end);
        if (end != argv[1] && given > 0) sp = given;
    }

    int h = 0; // The high score lives for the whole session

    while (true) { // Line 40: a new game
        int k = 0, s = 0, l = 1;
        std::cout << ">>> ROBOSPY <<<\n\nPRESS G TO GO" << std::endl;
        if (!waitForKey([](char c) { return c == 'G'; })) return 0;

        while (true) { // Line 90: a new round
            newScreen();
            if (k == 5) { l++; k = 0; }

            std::string m;
            for (int t = 1; t <= l; t++) {
                if (rnd() >= 0.5) { std::cout << "LEFT\n"; m += 'L'; }
                else { std::cout << "RIGHT\n"; m += 'R'; }
            }
            std::cout << std::flush;
            k++;
            sleepMs(200 * l * sp * 10); // 200*L*SP loops, 10 ms each

            newScreen();
            bool e = false;
            std::cout << "WHAT WERE THE DIRECTIONS\n";
            for (int t = 0; t < l; t++) {
                std::cout << "?" << std::flush;
                char c = waitForKey([](char x) { return x == 'L' || x == 'R'; });
                if (!c) return 0; // No more input: give up quietly
                std::cout << c << "\n";
                if (c != m[t]) e = true;
            }

            if (!e) s += l;
            if (s >= h) h = s;
            if (e) std::cout << "YOU LOST HIM! SOME SPY!\n";
            std::cout << "SCORE = " << s << "\n";
            std::cout << "HIGH SCORE = " << h << std::endl;
            if (e) break;

            sleepMs(500 * sp * 10);
        }
    }
}
```

</details>

## Explanation

The agent turns left or right a number of times, and you must watch and repeat his exact sequence of turns. The turns stay on screen for `200 * length * speed` loops, so a longer route gets more time, then the screen is cleared and you answer one turn at a time with L or R. Every five successful rounds the route grows by one turn. One wrong direction and you lose him, but your best run is kept as a high score for the rest of the session.

The book's `INKEY$` reads one key without waiting, and the ZX-81 listing still does. The other versions read a line instead and use one letter at a time, so you can type `LRL` and press Enter, and any key other than L or R is ignored. The other versions take an optional speed as the first argument (`0.3` by default, lower is faster), and the OOP versions take a seed first, so a game can be replayed.

The ZX-81 BASIC listing is converted by hand from the book's standard BASIC so that it runs on a real ZX-81, and it was run on the real ZX-81 ROM in the ZEsarUX emulator. The changes: one statement per line (no `:`), `RND(1)` became `RND`, `MID$(M$,T,1)` became `M$(T)`, the `IF ... THEN` with two statements became a jump, the `!` in the lost message became a full stop because the ZX-81 has no `!`, and a line was added that waits until the key is released so one key press is not counted twice.

## Challenges

1. **Name the high score**: Ask for the player's name when a new high score is reached, as the book itself suggests.
2. **Speed control**: Make the reveal speed increase as the sequence grows.
3. **Two agents**: Track two independent sequences at once.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spy Games](./).
