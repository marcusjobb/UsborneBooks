# Asteroid Belt

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: Usborne Publishing  
**Translator**: [Marcus Medina](http://marcusmedina.pro)


## Story

You are on a trip through the Asteroid Belt. To avoid crashing into the asteroids, you must destroy them and the force required for doing this depends on their size.

Asteroids appear on your computer screen as groups of stars. To destroy them you must press the number key corresponding to the number of stars. Be prepared – asteroids come at you thick and fast.

## Pseudocode

```plaintext
START
   Display "ASTEROID BELT"
   Set score to 0
   REPEAT 10 times:
      Clear screen
      Pick a column A (1-18), a number of empty lines D (1-12) and a size N (1-9)
      Print D empty lines
      Print N stars at column A, three stars to a row
      Wait a short time for a number key Q
      IF no number came in time THEN
         Display "CRASHED INTO ASTEROID"
      ELSE
         IF Q = N THEN display "YOU DESTROYED IT" and add 1 to score
         IF Q < N THEN display "NOT STRONG ENOUGH"
         IF Q > N THEN display "TOO STRONG"
      Pause
   END REPEAT
   Display "YOU HIT" score "OUT OF 10"
END
```

## Flowchart

```mermaid
flowchart TD
    Start[Start] --> Title[Display 'ASTEROID BELT']
    Title --> Init[Set score to 0]
    Init --> Pick[Pick column A, lines D and size N]
    Pick --> Draw[Clear screen, draw N stars three to a row]
    Draw --> Wait[Wait a short time for a number Q]
    Wait --> InTime{Number in time?}
    InTime -->|No| Crash[Display 'CRASHED INTO ASTEROID']
    InTime -->|Yes| Compare{Compare Q with N}
    Compare -->|Q = N| Hit[Display 'YOU DESTROYED IT', add 1 to score]
    Compare -->|Q < N| Weak[Display 'NOT STRONG ENOUGH']
    Compare -->|Q > N| Strong[Display 'TOO STRONG']
    Crash --> Pause[Pause]
    Hit --> Pause
    Weak --> Pause
    Strong --> Pause
    Pause --> More{10 asteroids done?}
    More -->|No| Pick
    More -->|Yes| Final[Display 'YOU HIT' score 'OUT OF 10']
    Final --> End[End]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "ASTEROID BELT"
20 LET S=0
30 FOR G=1 TO 10
40 CLS
50 LET A=INT(RND*18+1)
60 LET D=INT(RND*12+1)
70 LET N=INT(RND*9+1)
80 FOR I=1 TO D
90 PRINT
100 NEXT I
110 FOR I=1 TO N
120 IF I<>1 AND I<>4 AND I<>7 THEN GOTO 150
130 PRINT
140 PRINT TAB(A);
150 PRINT "*";
160 NEXT I
170 PRINT
180 FOR I=1 TO 10
190 LET Q=VAL("0"+INKEY$)
200 IF Q<>0 THEN GOTO 240
210 NEXT I
220 PRINT "CRASHED INTO ASTEROID"
230 GOTO 290
240 IF Q<>N THEN GOTO 270
250 PRINT "YOU DESTROYED IT"
260 LET S=S+1
270 IF Q<N THEN PRINT "NOT STRONG ENOUGH"
280 IF Q>N THEN PRINT "TOO STRONG"
290 FOR I=1 TO 50
300 NEXT I
310 NEXT G
320 PRINT "YOU HIT ";S;" OUT OF 10"
330 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Diagnostics;
using System.Threading;

class AsteroidBelt
{
    // The ZX81 only checked INKEY$ 10 times. With Enter to press, 2 seconds is fair.
    const double TimeLimitSeconds = 2.0;

    static void Main()
    {
        Console.WriteLine("ASTEROID BELT");
        Console.WriteLine("Type the number of stars (1-9) and press Enter. Be quick!");
        Console.WriteLine("Press Enter to start.");
        if (Console.ReadLine() is null) return; // No more input: give up quietly

        Random random = new Random();
        int score = 0;

        for (int asteroid = 1; asteroid <= 10; asteroid++)
        {
            int across = random.Next(1, 19); // A: 1-18
            int down = random.Next(1, 13);   // D: 1-12
            int stars = random.Next(1, 10);  // N: 1-9

            Console.Write("\u001b[H\u001b[J"); // Clear the screen
            Console.Write(new string('\n', down));
            for (int i = 1; i <= stars; i++)
            {
                // A new row before stars 1, 4 and 7: the asteroid is three stars wide
                if (i == 1 || i == 4 || i == 7)
                    Console.Write("\n" + new string(' ', across));
                Console.Write("*");
            }
            Console.WriteLine();

            Stopwatch timer = Stopwatch.StartNew();
            string? line = Console.ReadLine();
            if (line is null) return; // No more input: give up quietly

            bool inTime = timer.Elapsed.TotalSeconds <= TimeLimitSeconds;
            bool isNumber = int.TryParse(line.Trim(), out int force) && force >= 1 && force <= 9;

            if (!inTime || !isNumber)
            {
                Console.WriteLine("CRASHED INTO ASTEROID");
            }
            else
            {
                if (force == stars)
                {
                    Console.WriteLine("YOU DESTROYED IT");
                    score++;
                }
                if (force < stars) Console.WriteLine("NOT STRONG ENOUGH");
                if (force > stars) Console.WriteLine("TOO STRONG");
            }

            Thread.Sleep(1000); // A short pause before the next asteroid
        }

        Console.WriteLine($"YOU HIT {score} OUT OF 10");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. An `Asteroid` knows where it is, how to draw itself and what happens when you blast it, `AsteroidBeltGame` runs the ten asteroids, and the keyboard and the stopwatch hide behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same asteroids.

#### Program.cs

```csharp
// Pick a seed to replay the same asteroids: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new AsteroidBeltGame(new ConsoleInput(), random);
game.Run();
```

#### AsteroidBeltGame.cs

```csharp
// The game loop: ten asteroids, one blast each, against the clock.
public class AsteroidBeltGame(IPlayerInput input, Random random)
{
    private const int Asteroids = 10;

    // The ZX81 only checked INKEY$ 10 times. With Enter to press, 2 seconds is fair.
    private const double TimeLimitSeconds = 2.0;

    public void Run()
    {
        Console.WriteLine("ASTEROID BELT");
        Console.WriteLine("Type the number of stars (1-9) and press Enter. Be quick!");
        if (!input.WaitForStart()) return;

        int destroyed = 0;

        for (int i = 1; i <= Asteroids; i++)
        {
            Asteroid asteroid = Asteroid.Approach(random);
            Console.Write("\u001b[H\u001b[J"); // Clear the screen
            Console.WriteLine(asteroid.Draw());

            TimedAnswer? answer = input.AskForForce();
            if (answer is null) return; // No more input: give up quietly

            BlastResult result = answer.Seconds <= TimeLimitSeconds
                ? asteroid.Blast(answer.Force)
                : BlastResult.Crashed;

            if (result == BlastResult.Destroyed) destroyed++;
            Console.WriteLine(Describe(result));

            Thread.Sleep(1000); // A short pause before the next asteroid
        }

        Console.WriteLine($"YOU HIT {destroyed} OUT OF {Asteroids}");
    }

    private static string Describe(BlastResult result) => result switch
    {
        BlastResult.Destroyed => "YOU DESTROYED IT",
        BlastResult.NotStrongEnough => "NOT STRONG ENOUGH",
        BlastResult.TooStrong => "TOO STRONG",
        _ => "CRASHED INTO ASTEROID",
    };
}
```

#### Asteroid.cs

```csharp
using System.Text;

// An asteroid: a group of 1-9 stars, three to a row, somewhere on the screen.
public class Asteroid
{
    public int Across { get; }
    public int Down { get; }
    public int Size { get; }

    private Asteroid(int across, int down, int size)
    {
        Across = across;
        Down = down;
        Size = size;
    }

    public static Asteroid Approach(Random random) =>
        new(random.Next(1, 19), random.Next(1, 13), random.Next(1, 10));

    public string Draw()
    {
        var picture = new StringBuilder(new string('\n', Down));
        for (int star = 1; star <= Size; star++)
        {
            // A new row before stars 1, 4 and 7
            if (star % 3 == 1)
                picture.Append('\n').Append(' ', Across);
            picture.Append('*');
        }
        return picture.ToString();
    }

    // The force must match the size exactly. No force at all means you crash.
    public BlastResult Blast(int? force)
    {
        if (force is null) return BlastResult.Crashed;
        if (force < Size) return BlastResult.NotStrongEnough;
        if (force > Size) return BlastResult.TooStrong;
        return BlastResult.Destroyed;
    }
}
```

#### BlastResult.cs

```csharp
public enum BlastResult
{
    Destroyed,
    NotStrongEnough,
    TooStrong,
    Crashed,
}
```

#### TimedAnswer.cs

```csharp
// The force the player chose (null if it wasn't 1-9), and how long it took.
public record TimedAnswer(int? Force, double Seconds);
```

#### IPlayerInput.cs

```csharp
// Everything the game needs from the player. Each method returns
// null (or false) when there is no more input.
public interface IPlayerInput
{
    bool WaitForStart();
    TimedAnswer? AskForForce();
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;

public class ConsoleInput : IPlayerInput
{
    public bool WaitForStart()
    {
        Console.WriteLine("Press Enter to start.");
        return Console.ReadLine() is not null;
    }

    public TimedAnswer? AskForForce()
    {
        Stopwatch timer = Stopwatch.StartNew();
        string? line = Console.ReadLine();
        if (line is null) return null;

        int? force = int.TryParse(line.Trim(), out int number) && number is >= 1 and <= 9
            ? number
            : null;
        return new TimedAnswer(force, timer.Elapsed.TotalSeconds);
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

# The ZX81 only checked INKEY$ 10 times. With Enter to press, 2 seconds is fair.
TIME_LIMIT_SECONDS = 2.0

print("ASTEROID BELT")
print("Type the number of stars (1-9) and press Enter. Be quick!")
print("Press Enter to start.")

try:
    input()
    score = 0

    for asteroid in range(10):
        across = random.randint(1, 18)  # A
        down = random.randint(1, 12)    # D
        stars = random.randint(1, 9)    # N

        print("\033[H\033[J", end="")  # Clear the screen
        print("\n" * down, end="")
        for i in range(1, stars + 1):
            # A new row before stars 1, 4 and 7: the asteroid is three stars wide
            if i in (1, 4, 7):
                print("\n" + " " * across, end="")
            print("*", end="")
        print()

        start = time.monotonic()
        line = input().strip()
        in_time = time.monotonic() - start <= TIME_LIMIT_SECONDS
        force = int(line) if line.isdigit() else 0

        if not in_time or not 1 <= force <= 9:
            print("CRASHED INTO ASTEROID")
        else:
            if force == stars:
                print("YOU DESTROYED IT")
                score += 1
            if force < stars:
                print("NOT STRONG ENOUGH")
            if force > stars:
                print("TOO STRONG")

        time.sleep(1)  # A short pause before the next asteroid

    print(f"YOU HIT {score} OUT OF 10")
except EOFError:
    pass  # No more input: give up quietly
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class AsteroidBelt {
    // The ZX81 only checked INKEY$ 10 times. With Enter to press, 2 seconds is fair.
    private static final double TIME_LIMIT_SECONDS = 2.0;

    public static void main(String[] args) throws InterruptedException {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        System.out.println("ASTEROID BELT");
        System.out.println("Type the number of stars (1-9) and press Enter. Be quick!");
        System.out.println("Press Enter to start.");
        if (!scanner.hasNextLine()) return; // No more input: give up quietly
        scanner.nextLine();

        int score = 0;

        for (int asteroid = 1; asteroid <= 10; asteroid++) {
            int across = random.nextInt(18) + 1; // A: 1-18
            int down = random.nextInt(12) + 1;   // D: 1-12
            int stars = random.nextInt(9) + 1;   // N: 1-9

            StringBuilder screen = new StringBuilder("\u001b[H\u001b[J"); // Clear the screen
            screen.append("\n".repeat(down));
            for (int i = 1; i <= stars; i++) {
                // A new row before stars 1, 4 and 7: the asteroid is three stars wide
                if (i == 1 || i == 4 || i == 7)
                    screen.append("\n").append(" ".repeat(across));
                screen.append("*");
            }
            System.out.println(screen);

            long start = System.nanoTime();
            if (!scanner.hasNextLine()) return; // No more input: give up quietly
            String line = scanner.nextLine().trim();
            boolean inTime = (System.nanoTime() - start) / 1e9 <= TIME_LIMIT_SECONDS;
            int force = line.matches("[1-9]") ? Integer.parseInt(line) : 0;

            if (!inTime || force == 0) {
                System.out.println("CRASHED INTO ASTEROID");
            } else {
                if (force == stars) {
                    System.out.println("YOU DESTROYED IT");
                    score++;
                }
                if (force < stars) System.out.println("NOT STRONG ENOUGH");
                if (force > stars) System.out.println("TOO STRONG");
            }

            Thread.sleep(1000); // A short pause before the next asteroid
        }

        System.out.println("YOU HIT " + score + " OUT OF 10");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same asteroids.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same asteroids: java Main 42
    public static void main(String[] args) throws InterruptedException {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        AsteroidBeltGame game = new AsteroidBeltGame(new ConsoleInput(), random);
        game.run();
    }
}
```

#### AsteroidBeltGame.java

```java
import java.util.Random;

// The game loop: ten asteroids, one blast each, against the clock.
public class AsteroidBeltGame {
    private static final int ASTEROIDS = 10;

    // The ZX81 only checked INKEY$ 10 times. With Enter to press, 2 seconds is fair.
    private static final double TIME_LIMIT_SECONDS = 2.0;

    private final PlayerInput input;
    private final Random random;

    public AsteroidBeltGame(PlayerInput input, Random random) {
        this.input = input;
        this.random = random;
    }

    public void run() throws InterruptedException {
        System.out.println("ASTEROID BELT");
        System.out.println("Type the number of stars (1-9) and press Enter. Be quick!");
        if (!input.waitForStart()) return;

        int destroyed = 0;

        for (int i = 1; i <= ASTEROIDS; i++) {
            Asteroid asteroid = Asteroid.approach(random);
            System.out.print("\u001b[H\u001b[J"); // Clear the screen
            System.out.println(asteroid.draw());

            TimedAnswer answer = input.askForForce();
            if (answer == null) return; // No more input: give up quietly

            BlastResult result = answer.seconds() <= TIME_LIMIT_SECONDS
                    ? asteroid.blast(answer.force())
                    : BlastResult.CRASHED;

            if (result == BlastResult.DESTROYED) destroyed++;
            System.out.println(describe(result));

            Thread.sleep(1000); // A short pause before the next asteroid
        }

        System.out.println("YOU HIT " + destroyed + " OUT OF " + ASTEROIDS);
    }

    private static String describe(BlastResult result) {
        return switch (result) {
            case DESTROYED -> "YOU DESTROYED IT";
            case NOT_STRONG_ENOUGH -> "NOT STRONG ENOUGH";
            case TOO_STRONG -> "TOO STRONG";
            case CRASHED -> "CRASHED INTO ASTEROID";
        };
    }
}
```

#### Asteroid.java

```java
import java.util.Random;

// An asteroid: a group of 1-9 stars, three to a row, somewhere on the screen.
public class Asteroid {
    private final int across;
    private final int down;
    private final int size;

    private Asteroid(int across, int down, int size) {
        this.across = across;
        this.down = down;
        this.size = size;
    }

    public static Asteroid approach(Random random) {
        return new Asteroid(random.nextInt(18) + 1, random.nextInt(12) + 1, random.nextInt(9) + 1);
    }

    public int size() { return size; }

    public String draw() {
        StringBuilder picture = new StringBuilder("\n".repeat(down));
        for (int star = 1; star <= size; star++) {
            // A new row before stars 1, 4 and 7
            if (star % 3 == 1)
                picture.append('\n').append(" ".repeat(across));
            picture.append('*');
        }
        return picture.toString();
    }

    // The force must match the size exactly. No force at all means you crash.
    public BlastResult blast(Integer force) {
        if (force == null) return BlastResult.CRASHED;
        if (force < size) return BlastResult.NOT_STRONG_ENOUGH;
        if (force > size) return BlastResult.TOO_STRONG;
        return BlastResult.DESTROYED;
    }
}
```

#### BlastResult.java

```java
public enum BlastResult {
    DESTROYED,
    NOT_STRONG_ENOUGH,
    TOO_STRONG,
    CRASHED
}
```

#### TimedAnswer.java

```java
// The force the player chose (null if it wasn't 1-9), and how long it took.
public record TimedAnswer(Integer force, double seconds) {
}
```

#### PlayerInput.java

```java
// Everything the game needs from the player. Each method returns
// null (or false) when there is no more input.
public interface PlayerInput {
    boolean waitForStart();
    TimedAnswer askForForce();
}
```

#### ConsoleInput.java

```java
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public boolean waitForStart() {
        System.out.println("Press Enter to start.");
        if (!scanner.hasNextLine()) return false;
        scanner.nextLine();
        return true;
    }

    @Override
    public TimedAnswer askForForce() {
        long start = System.nanoTime();
        if (!scanner.hasNextLine()) return null;

        String line = scanner.nextLine().trim();
        Integer force = line.matches("[1-9]") ? Integer.valueOf(line) : null;
        return new TimedAnswer(force, (System.nanoTime() - start) / 1e9);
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
#include <chrono>
#include <random>
#include <thread>

using namespace std;

// The ZX81 only checked INKEY$ 10 times. With Enter to press, 2 seconds is fair.
const double TIME_LIMIT_SECONDS = 2.0;

int main() {
    mt19937 rng(random_device{}());
    auto roll = [&](int low, int high) { return uniform_int_distribution<int>(low, high)(rng); };

    cout << "ASTEROID BELT" << endl;
    cout << "Type the number of stars (1-9) and press Enter. Be quick!" << endl;
    cout << "Press Enter to start." << endl;
    string line;
    if (!getline(cin, line)) return 0; // No more input: give up quietly

    int score = 0;

    for (int asteroid = 1; asteroid <= 10; ++asteroid) {
        int across = roll(1, 18); // A
        int down = roll(1, 12);   // D
        int stars = roll(1, 9);   // N

        cout << "\033[H\033[J"; // Clear the screen
        cout << string(down, '\n');
        for (int i = 1; i <= stars; ++i) {
            // A new row before stars 1, 4 and 7: the asteroid is three stars wide
            if (i == 1 || i == 4 || i == 7)
                cout << "\n" << string(across, ' ');
            cout << "*";
        }
        cout << endl;

        auto start = chrono::steady_clock::now();
        if (!getline(cin, line)) return 0; // No more input: give up quietly
        chrono::duration<double> elapsed = chrono::steady_clock::now() - start;
        bool inTime = elapsed.count() <= TIME_LIMIT_SECONDS;

        // Trim spaces, then accept a single digit 1-9
        size_t first = line.find_first_not_of(" \t\r");
        size_t last = line.find_last_not_of(" \t\r");
        string answer = first == string::npos ? "" : line.substr(first, last - first + 1);
        int force = (answer.size() == 1 && answer[0] >= '1' && answer[0] <= '9') ? answer[0] - '0' : 0;

        if (!inTime || force == 0) {
            cout << "CRASHED INTO ASTEROID" << endl;
        } else {
            if (force == stars) {
                cout << "YOU DESTROYED IT" << endl;
                score++;
            }
            if (force < stars) cout << "NOT STRONG ENOUGH" << endl;
            if (force > stars) cout << "TOO STRONG" << endl;
        }

        this_thread::sleep_for(chrono::seconds(1)); // A short pause before the next asteroid
    }

    cout << "YOU HIT " << score << " OUT OF 10" << endl;
    return 0;
}
```

</details>

## Explanation

In Asteroid Belt, each asteroid is a group of 1-9 stars, drawn three to a row so you have to count rather than just read the width. You get exactly one shot per asteroid: a matching number destroys it, a wrong number tells you if you were too weak or too strong, and doing nothing in time means you crash into it. The game always lasts ten asteroids, and the score is how many you destroyed.

The ZX81 version only checked the keyboard 10 times before you crashed. The modern versions use Enter to send the number and give you 2 seconds.

## Challenges

1. **Adjust Speed**: Modify the game to allow more or less time for user input.
2. **Scoring System**: Change the scoring to award points based on asteroid size.
3. **Additional Levels**: Add more rounds with increasing difficulty.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
