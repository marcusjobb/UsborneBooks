# Beat the Bug Eyes

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: [Usborne Publishing](https://usborne.com/)  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You're trapped! Everywhere you turn, you catch a glimpse of the steely cold light of a space bug's eyes before it slithers down behind a rock again. Slowly the bugs edge towards you, hemming you in, waiting for a chance to bind you in their sticky web-like extrusions. Luckily, you have your proton blaster with you.

The bug eyes pop up in four different places on your screen, corresponding to keys 1 to 4. Press the correct key while the bug's eyes are on the screen, and you will blast it. There are 10 bugs in total. The more you blast, the greater your chance of escape.

## Pseudocode

```plaintext
START
   SET score to 0
   REPEAT 10 times
      CLEAR screen
      WAIT a random moment
      PICK one of four holes (1=left, 2=top, 3=right, 4=bottom)
      DRAW the bug's eyes "OO" at that hole
      READ a key (the book waits a short moment; the modern versions allow 2 seconds)
      IF the key is the hole's number THEN
         ADD 1 to score
         CLEAR screen and DRAW "*" where the bug was
         WAIT a moment
   END REPEAT
   PRINT "YOU BLASTED" score "/10 BUGS"
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> InitScore["Score = 0"]
    InitScore --> Round{"10 bugs done?"}
    Round -->|No| Clear["Clear screen and wait a random moment"]
    Clear --> Pick["Pick hole 1-4"]
    Pick --> Draw["Draw OO at the hole"]
    Draw --> Key["Read a key, in time"]
    Key --> Check{"Right key?"}
    Check -->|Yes| Blast["Score + 1, draw * where the bug was"]
    Check -->|No| Round
    Blast --> Round
    Round -->|Yes| PrintScore["Print YOU BLASTED score/10 BUGS"]
    PrintScore --> End[End]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "BUG EYES"
20 LET S=0
30 FOR T=1 TO 10
40 CLS
50 FOR I=1 TO INT(RND*30+20)
60 NEXT I
70 LET R=INT(RND*4+1)
80 GOSUB 210+30*R
90 PRINT "OO"
100 FOR I=1 TO 20
110 LET R$=INKEY$
120 IF R$<>"" THEN GOTO 140
130 NEXT I
140 IF VAL("0"+R$)<>R THEN GOTO 210
150 LET S=S+1
160 CLS
170 GOSUB 350
180 PRINT "*"
190 FOR J=1 TO 40
200 NEXT J
210 NEXT T
220 PRINT "YOU BLASTED ";S;"/10 BUGS"
230 STOP
240 LET D=5
250 LET A=1
260 GOTO 350
270 LET D=1
280 LET A=9
290 GOTO 350
300 LET D=5
310 LET A=18
320 GOTO 350
330 LET D=10
340 LET A=7
350 FOR I=1 TO D
360 PRINT
370 NEXT I
380 PRINT TAB(A);
390 RETURN
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System.Diagnostics;

class BugEyes
{
    // Where each bug appears: lines down and spaces in, as in the book
    static readonly (int Down, int Across)[] Positions = { (5, 1), (1, 9), (5, 18), (10, 7) };
    const double TimeLimitSeconds = 2.0;

    static void Main()
    {
        Random rnd = new Random();
        int score = 0;

        Console.WriteLine("BUG EYES");
        Console.WriteLine("Keys: 1=left 2=top 3=right 4=bottom");
        Console.WriteLine("Type the key and press ENTER - fast!");
        Console.WriteLine("Press ENTER to start.");
        if (Console.ReadLine() is null) return;

        for (int t = 1; t <= 10; t++)
        {
            ClearScreen();
            Thread.Sleep(rnd.Next(500, 1500)); // The bug takes its time

            int r = rnd.Next(1, 5);
            DrawAt(r, "OO");

            var timer = Stopwatch.StartNew();
            string? answer = Console.ReadLine();
            if (answer is null) return; // No more input: give up quietly

            bool inTime = timer.Elapsed.TotalSeconds <= TimeLimitSeconds;
            if (inTime && answer.Trim() == r.ToString())
            {
                score++;
                ClearScreen();
                DrawAt(r, "*");
                Thread.Sleep(400);
            }
        }

        Console.WriteLine($"YOU BLASTED {score}/10 BUGS");
    }

    static void DrawAt(int r, string text)
    {
        var (down, across) = Positions[r - 1];
        for (int i = 0; i < down; i++) Console.WriteLine();
        Console.WriteLine(new string(' ', across) + text);
    }

    static void ClearScreen() => Console.Write("\u001b[H\u001b[J");
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Hole` knows where it is on the screen and which key blasts its bug, `BugHunt` runs the ten rounds, and `ConsoleInput` measures how fast you answered. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same bugs.

#### Program.cs

```csharp
// Pick a seed to replay the same bugs: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new BugHunt(random, new ConsoleInput(), new Screen());
game.Run();
```

#### BugHunt.cs

```csharp
// The game loop: ten bugs, one quick key each.
public class BugHunt(Random random, IPlayerInput input, Screen screen)
{
    private const int Bugs = 10;
    private const double TimeLimitSeconds = 2.0;

    public void Run()
    {
        screen.ShowInstructions();
        if (!input.WaitForStart()) return;

        int score = 0;

        for (int round = 1; round <= Bugs; round++)
        {
            screen.Clear();
            Thread.Sleep(random.Next(500, 1500)); // The bug takes its time

            Hole hole = Hole.Random(random);
            screen.DrawAt(hole, "OO");

            TimedAnswer? answer = input.AskQuickly();
            if (answer is null) return; // No more input: give up quietly

            if (answer.Seconds <= TimeLimitSeconds && hole.IsKey(answer.Text))
            {
                score++;
                screen.Clear();
                screen.DrawAt(hole, "*");
                Thread.Sleep(400);
            }
        }

        Console.WriteLine($"YOU BLASTED {score}/{Bugs} BUGS");
    }
}
```

#### Hole.cs

```csharp
// One of the four places a bug can pop out, and the key that blasts it.
public record Hole(int Key, int Down, int Across)
{
    private static readonly Hole[] All =
    [
        new(1, 5, 1),   // left
        new(2, 1, 9),   // top
        new(3, 5, 18),  // right
        new(4, 10, 7),  // bottom
    ];

    public static Hole Random(Random random) => All[random.Next(All.Length)];

    public bool IsKey(string text) => text.Trim() == Key.ToString();
}
```

#### Screen.cs

```csharp
public class Screen
{
    public void ShowInstructions()
    {
        Console.WriteLine("BUG EYES");
        Console.WriteLine("Keys: 1=left 2=top 3=right 4=bottom");
        Console.WriteLine("Type the key and press ENTER - fast!");
        Console.WriteLine("Press ENTER to start.");
    }

    public void Clear() => Console.Write("\u001b[H\u001b[J");

    public void DrawAt(Hole hole, string text)
    {
        for (int i = 0; i < hole.Down; i++) Console.WriteLine();
        Console.WriteLine(new string(' ', hole.Across) + text);
    }
}
```

#### TimedAnswer.cs

```csharp
// What the player typed, and how long it took.
public record TimedAnswer(string Text, double Seconds);
```

#### IPlayerInput.cs

```csharp
// The game only needs "wait for start" and "answer quickly".
// Where the answers come from is somebody else's problem.
public interface IPlayerInput
{
    // False when there is no more input
    bool WaitForStart();

    // Null when there is no more input
    TimedAnswer? AskQuickly();
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;

public class ConsoleInput : IPlayerInput
{
    public bool WaitForStart() => Console.ReadLine() is not null;

    public TimedAnswer? AskQuickly()
    {
        var timer = Stopwatch.StartNew();
        string? text = Console.ReadLine();
        return text is null ? null : new TimedAnswer(text, timer.Elapsed.TotalSeconds);
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random
import time

# Where each bug appears: lines down and spaces in, as in the book
POSITIONS = [(5, 1), (1, 9), (5, 18), (10, 7)]
TIME_LIMIT_SECONDS = 2.0


def clear_screen():
    print("\033[H\033[J", end="", flush=True)


def draw_at(r, text):
    down, across = POSITIONS[r - 1]
    print("\n" * down + " " * across + text, flush=True)


def main():
    score = 0

    print("BUG EYES")
    print("Keys: 1=left 2=top 3=right 4=bottom")
    print("Type the key and press ENTER - fast!")
    print("Press ENTER to start.", flush=True)
    try:
        input()
    except EOFError:
        return

    for _ in range(10):
        clear_screen()
        time.sleep(random.uniform(0.5, 1.5))  # The bug takes its time

        r = random.randint(1, 4)
        draw_at(r, "OO")

        start = time.monotonic()
        try:
            answer = input()
        except EOFError:
            return  # No more input: give up quietly

        in_time = time.monotonic() - start <= TIME_LIMIT_SECONDS
        if in_time and answer.strip() == str(r):
            score += 1
            clear_screen()
            draw_at(r, "*")
            time.sleep(0.4)

    print(f"YOU BLASTED {score}/10 BUGS")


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

public class BugEyes {
    // Where each bug appears: lines down and spaces in, as in the book
    private static final int[][] POSITIONS = { {5, 1}, {1, 9}, {5, 18}, {10, 7} };
    private static final double TIME_LIMIT_SECONDS = 2.0;

    public static void main(String[] args) throws IOException, InterruptedException {
        Random rnd = new Random();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        int score = 0;

        System.out.println("BUG EYES");
        System.out.println("Keys: 1=left 2=top 3=right 4=bottom");
        System.out.println("Type the key and press ENTER - fast!");
        System.out.println("Press ENTER to start.");
        if (in.readLine() == null) return;

        for (int t = 1; t <= 10; t++) {
            clearScreen();
            Thread.sleep(500 + rnd.nextInt(1000)); // The bug takes its time

            int r = rnd.nextInt(4) + 1;
            drawAt(r, "OO");

            long start = System.nanoTime();
            String answer = in.readLine();
            if (answer == null) return; // No more input: give up quietly

            boolean inTime = (System.nanoTime() - start) / 1e9 <= TIME_LIMIT_SECONDS;
            if (inTime && answer.trim().equals(String.valueOf(r))) {
                score++;
                clearScreen();
                drawAt(r, "*");
                Thread.sleep(400);
            }
        }

        System.out.println("YOU BLASTED " + score + "/10 BUGS");
    }

    private static void drawAt(int r, String text) {
        int down = POSITIONS[r - 1][0];
        int across = POSITIONS[r - 1][1];
        System.out.println("\n".repeat(down) + " ".repeat(across) + text);
    }

    private static void clearScreen() {
        System.out.print("\033[H\033[J");
        System.out.flush();
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same bugs.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same bugs: java Main 42
    public static void main(String[] args) throws InterruptedException {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        BugHunt game = new BugHunt(random, new ConsoleInput(), new Screen());
        game.run();
    }
}
```

#### BugHunt.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: ten bugs, one quick key each.
public class BugHunt {
    private static final int BUGS = 10;
    private static final double TIME_LIMIT_SECONDS = 2.0;

    private final Random random;
    private final PlayerInput input;
    private final Screen screen;

    public BugHunt(Random random, PlayerInput input, Screen screen) {
        this.random = random;
        this.input = input;
        this.screen = screen;
    }

    public void run() throws InterruptedException {
        screen.showInstructions();
        if (!input.waitForStart()) return;

        int score = 0;

        for (int round = 1; round <= BUGS; round++) {
            screen.clear();
            Thread.sleep(500 + random.nextInt(1000)); // The bug takes its time

            Hole hole = Hole.random(random);
            screen.drawAt(hole, "OO");

            Optional<TimedAnswer> answer = input.askQuickly();
            if (answer.isEmpty()) return; // No more input: give up quietly

            if (answer.get().seconds() <= TIME_LIMIT_SECONDS && hole.isKey(answer.get().text())) {
                score++;
                screen.clear();
                screen.drawAt(hole, "*");
                Thread.sleep(400);
            }
        }

        System.out.println("YOU BLASTED " + score + "/" + BUGS + " BUGS");
    }
}
```

#### Hole.java

```java
import java.util.List;
import java.util.Random;

// One of the four places a bug can pop out, and the key that blasts it.
public record Hole(int key, int down, int across) {
    private static final List<Hole> ALL = List.of(
            new Hole(1, 5, 1),   // left
            new Hole(2, 1, 9),   // top
            new Hole(3, 5, 18),  // right
            new Hole(4, 10, 7)); // bottom

    public static Hole random(Random random) {
        return ALL.get(random.nextInt(ALL.size()));
    }

    public boolean isKey(String text) {
        return text.trim().equals(String.valueOf(key));
    }
}
```

#### Screen.java

```java
public class Screen {
    public void showInstructions() {
        System.out.println("BUG EYES");
        System.out.println("Keys: 1=left 2=top 3=right 4=bottom");
        System.out.println("Type the key and press ENTER - fast!");
        System.out.println("Press ENTER to start.");
    }

    public void clear() {
        System.out.print("\033[H\033[J");
        System.out.flush();
    }

    public void drawAt(Hole hole, String text) {
        System.out.println("\n".repeat(hole.down()) + " ".repeat(hole.across()) + text);
    }
}
```

#### TimedAnswer.java

```java
// What the player typed, and how long it took.
public record TimedAnswer(String text, double seconds) {
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "wait for start" and "answer quickly".
// Where the answers come from is somebody else's problem.
public interface PlayerInput {
    // False when there is no more input
    boolean waitForStart();

    // Empty when there is no more input
    Optional<TimedAnswer> askQuickly();
}
```

#### ConsoleInput.java

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.Optional;

public class ConsoleInput implements PlayerInput {
    private final BufferedReader reader = new BufferedReader(new InputStreamReader(System.in));

    @Override
    public boolean waitForStart() {
        return readLine() != null;
    }

    @Override
    public Optional<TimedAnswer> askQuickly() {
        long start = System.nanoTime();
        String text = readLine();
        if (text == null) return Optional.empty();
        return Optional.of(new TimedAnswer(text, (System.nanoTime() - start) / 1e9));
    }

    private String readLine() {
        try {
            return reader.readLine();
        } catch (IOException e) {
            return null; // Treat a broken input like no more input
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
#include <iostream>
#include <random>
#include <string>
#include <thread>

using namespace std;

// Where each bug appears: lines down and spaces in, as in the book
const int POSITIONS[4][2] = { {5, 1}, {1, 9}, {5, 18}, {10, 7} };
const double TIME_LIMIT_SECONDS = 2.0;

void clearScreen() {
    cout << "\033[H\033[J" << flush;
}

void drawAt(int r, const string& text) {
    int down = POSITIONS[r - 1][0];
    int across = POSITIONS[r - 1][1];
    cout << string(down, '\n') << string(across, ' ') << text << endl;
}

int main() {
    mt19937 rng(random_device{}());
    uniform_int_distribution<int> delay(500, 1499);
    uniform_int_distribution<int> place(1, 4);
    int score = 0;
    string answer;

    cout << "BUG EYES" << endl;
    cout << "Keys: 1=left 2=top 3=right 4=bottom" << endl;
    cout << "Type the key and press ENTER - fast!" << endl;
    cout << "Press ENTER to start." << endl;
    if (!getline(cin, answer)) return 0;

    for (int t = 1; t <= 10; t++) {
        clearScreen();
        this_thread::sleep_for(chrono::milliseconds(delay(rng))); // The bug takes its time

        int r = place(rng);
        drawAt(r, "OO");

        auto start = chrono::steady_clock::now();
        if (!getline(cin, answer)) return 0; // No more input: give up quietly

        chrono::duration<double> elapsed = chrono::steady_clock::now() - start;
        bool inTime = elapsed.count() <= TIME_LIMIT_SECONDS;

        size_t first = answer.find_first_not_of(" \t\r");
        size_t last = answer.find_last_not_of(" \t\r");
        string key = first == string::npos ? "" : answer.substr(first, last - first + 1);

        if (inTime && key == to_string(r)) {
            score++;
            clearScreen();
            drawAt(r, "*");
            this_thread::sleep_for(chrono::milliseconds(400));
        }
    }

    cout << "YOU BLASTED " << score << "/10 BUGS" << endl;
    return 0;
}
```

</details>

## Explanation

In Beat the Bug Eyes a bug pops its eyes ("OO") out of one of four holes: 1 is left, 2 is top, 3 is right and 4 is bottom. You have to press the matching key before it disappears again. A hit leaves a "*" where the bug was. After 10 bugs you get your score.

The book uses `INKEY$`, which reads a key without waiting, and the bug is only there for a short loop. The modern versions read a whole line instead (type the key and press ENTER) and measure the time: answer within 2 seconds or the bug gets away. The book never tells you which key is which hole, so the modern versions print the keys before you start.

## Challenges

1. **Speed Adjustment**: Make the game faster or slower by changing the random delay range.
2. **Extended Gameplay**: Allow the player to play more than 10 rounds.
3. **Additional Positions**: Increase the number of positions bugs can appear in.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
