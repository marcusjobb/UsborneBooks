# Alien Snipers

**Book**: _[Computer Spacegames](https://drive.google.com/file/d/0Bxv0SsvibDMTNlMwTi1PTlVxc2M/view?resourcekey=0-kaU6eyAmIVhT3_H8RkHfHA)_  

**Author**: Usborne Publishing  
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are the captain of an interstellar cruiser which, through damage to one of its hyperspace motors, has strayed into a forbidden area. Alien sniper ships are attacking you and, to make things worse, are using a jamming device on your radar which makes it give false readings. Luckily your computer knows a code which you can use to work out the correct locations of the enemy ships. But you must be quick — they don’t stay in one place for long! You get 10 alien snipers each game. See how many you can hit.

## Pseudocode

```plaintext
BEGIN
  Display "ALIEN SNIPERS"
  Ask for difficulty D (1-10), ask again until it is valid
  Set score to 0
  REPEAT 10 times:
    Pick a random letter L, never later than 26-D letters into the alphabet
    Pick a random shift N between 1 and D
    Clear screen and display L and N
    Wait for ONE key, at most the time of 20+D*5 checks
    IF a key came in time AND it is the letter N places after L THEN
      Add 1 to score
  END REPEAT
  Display "YOU HIT" score "/10"
END
```

## Flowchart

```mermaid
flowchart TD
  Start[Start] --> Title[Display 'ALIEN SNIPERS']
  Title --> Ask[Ask for difficulty D]
  Ask --> Valid{D between 1 and 10?}
  Valid -->|No| Ask
  Valid -->|Yes| Score[Set score to 0]
  Score --> Pick[Pick letter L and shift N]
  Pick --> Show[Clear screen, show L and N]
  Show --> Wait[Wait for one key, limited time]
  Wait --> Hit{Key in time and equal to L + N?}
  Hit -->|Yes| Add[Add 1 to score]
  Hit -->|No| More{All 10 snipers done?}
  Add --> More
  More -->|No| Pick
  More -->|Yes| Result[Display 'YOU HIT' score '/10']
  Result --> End[End]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "ALIEN SNIPERS"
30 PRINT
40 PRINT "DIFFICULTY (1-10)"
50 INPUT D
60 IF D<1 OR D>10 THEN GOTO 50
70 LET S=0
80 FOR G=1 TO 10
90 LET L$=CHR$(INT(RND*(26-D)+38))
100 LET N=INT(RND*D+1)
110 CLS
120 PRINT
130 PRINT L$,N
140 FOR I=1 TO 20+D*5
150 LET I$=INKEY$
160 IF I$<>"" THEN GOTO 190
170 NEXT I
180 GOTO 200
190 IF I$=CHR$(CODE(L$)+N) THEN LET S=S+1
200 NEXT G
210 PRINT "YOU HIT ";S;"/10"
220 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Diagnostics;

class AlienSnipers
{
    static void Main()
    {
        Console.WriteLine("ALIEN SNIPERS");
        Console.WriteLine();
        Console.WriteLine("DIFFICULTY (1-10)");

        int difficulty;
        while (true)
        {
            string? line = Console.ReadLine();
            if (line is null) return; // No more input: give up quietly
            if (int.TryParse(line, out difficulty) && difficulty >= 1 && difficulty <= 10) break;
        }

        // The ZX81 checked INKEY$ 20+D*5 times, roughly a tenth of a second each
        double timeLimitSeconds = (20 + difficulty * 5) / 10.0;

        Console.WriteLine("Type the letter that comes N places after the one shown, then press Enter.");
        Console.WriteLine("Press Enter to start.");
        if (Console.ReadLine() is null) return;

        Random random = new Random();
        int score = 0;

        for (int sniper = 1; sniper <= 10; sniper++)
        {
            // Never so late in the alphabet that letter + N goes past Z
            char letter = (char)('A' + random.Next(26 - difficulty));
            int n = random.Next(1, difficulty + 1);

            Console.Write("\u001b[H\u001b[J"); // Clear the screen
            Console.WriteLine();
            Console.WriteLine($"{letter}\t{n}");

            Stopwatch timer = Stopwatch.StartNew();
            string? input = Console.ReadLine();
            if (input is null) return; // No more input: give up quietly

            bool inTime = timer.Elapsed.TotalSeconds <= timeLimitSeconds;
            input = input.Trim().ToUpper();

            if (inTime && input.Length == 1 && input[0] == (char)(letter + n))
                score++;
        }

        Console.WriteLine($"YOU HIT {score}/10");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Sniper` knows its jammed radar letter and its real position, `Difficulty` owns the rules for the level and the time limit, and `SniperBattle` runs the ten shots. The keyboard and the stopwatch hide behind `IPlayerInput`. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same snipers.

#### Program.cs

```csharp
// Pick a seed to replay the same snipers: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();
var input = new ConsoleInput();

Console.WriteLine("ALIEN SNIPERS");
Console.WriteLine();

Difficulty? difficulty = input.AskForDifficulty();
if (difficulty is null) return; // No more input: give up quietly

var battle = new SniperBattle(difficulty, input, random);
battle.Run();
```

#### SniperBattle.cs

```csharp
// The game loop: ten snipers, one shot each, against the clock.
public class SniperBattle(Difficulty difficulty, IPlayerInput input, Random random)
{
    private const int Snipers = 10;

    public void Run()
    {
        Console.WriteLine("Type the letter that comes N places after the one shown, then press Enter.");
        if (!input.WaitForStart()) return;

        int hits = 0;

        for (int i = 1; i <= Snipers; i++)
        {
            Sniper sniper = Sniper.Appear(difficulty, random);
            ShowRadar(sniper);

            TimedAnswer? shot = input.AskForShot();
            if (shot is null) return; // No more input: give up quietly

            if (shot.Seconds <= difficulty.TimeLimitSeconds && sniper.IsHitBy(shot.Text))
                hits++;
        }

        Console.WriteLine($"YOU HIT {hits}/{Snipers}");
    }

    private static void ShowRadar(Sniper sniper)
    {
        Console.Write("\u001b[H\u001b[J"); // Clear the screen
        Console.WriteLine();
        Console.WriteLine($"{sniper.JammedLetter}\t{sniper.Shift}");
    }
}
```

#### Sniper.cs

```csharp
// An alien sniper. The jammed radar shows the wrong letter, and the code
// says how many places further on in the alphabet the sniper really is.
public class Sniper
{
    public char JammedLetter { get; }
    public int Shift { get; }

    private Sniper(char jammedLetter, int shift)
    {
        JammedLetter = jammedLetter;
        Shift = shift;
    }

    public char RealPosition => (char)(JammedLetter + Shift);

    public static Sniper Appear(Difficulty difficulty, Random random)
    {
        // Never so late in the alphabet that the real position goes past Z
        char letter = (char)('A' + random.Next(26 - difficulty.Level));
        int shift = random.Next(1, difficulty.Level + 1);
        return new Sniper(letter, shift);
    }

    public bool IsHitBy(string answer)
    {
        string cleaned = answer.Trim().ToUpper();
        return cleaned.Length == 1 && cleaned[0] == RealPosition;
    }
}
```

#### Difficulty.cs

```csharp
// Higher difficulty: bigger shifts to work out, but a little more time.
public record Difficulty(int Level)
{
    public const int Easiest = 1;
    public const int Hardest = 10;

    // The ZX81 checked INKEY$ 20+D*5 times, roughly a tenth of a second each
    public double TimeLimitSeconds => (20 + Level * 5) / 10.0;

    public static bool IsValid(int level) => level is >= Easiest and <= Hardest;
}
```

#### TimedAnswer.cs

```csharp
// What the player typed, and how long it took.
public record TimedAnswer(string Text, double Seconds);
```

#### IPlayerInput.cs

```csharp
// Everything the game needs from the player. Each method returns
// null (or false) when there is no more input.
public interface IPlayerInput
{
    Difficulty? AskForDifficulty();
    bool WaitForStart();
    TimedAnswer? AskForShot();
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;

public class ConsoleInput : IPlayerInput
{
    public Difficulty? AskForDifficulty()
    {
        Console.WriteLine($"DIFFICULTY ({Difficulty.Easiest}-{Difficulty.Hardest})");

        while (true)
        {
            string? line = Console.ReadLine();
            if (line is null) return null;

            if (int.TryParse(line, out int level) && Difficulty.IsValid(level))
                return new Difficulty(level);
        }
    }

    public bool WaitForStart()
    {
        Console.WriteLine("Press Enter to start.");
        return Console.ReadLine() is not null;
    }

    public TimedAnswer? AskForShot()
    {
        Stopwatch timer = Stopwatch.StartNew();
        string? line = Console.ReadLine();
        if (line is null) return null;

        return new TimedAnswer(line, timer.Elapsed.TotalSeconds);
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

print("ALIEN SNIPERS")
print()
print("DIFFICULTY (1-10)")

difficulty = 0
try:
    while not 1 <= difficulty <= 10:
        line = input()
        difficulty = int(line) if line.strip().isdigit() else 0

    # The ZX81 checked INKEY$ 20+D*5 times, roughly a tenth of a second each
    time_limit_seconds = (20 + difficulty * 5) / 10

    print("Type the letter that comes N places after the one shown, then press Enter.")
    print("Press Enter to start.")
    input()

    score = 0

    for sniper in range(10):
        # Never so late in the alphabet that letter + N goes past Z
        letter = chr(ord("A") + random.randrange(26 - difficulty))
        n = random.randint(1, difficulty)

        print("\033[H\033[J", end="")  # Clear the screen
        print()
        print(f"{letter}\t{n}")

        start = time.monotonic()
        answer = input().strip().upper()
        in_time = time.monotonic() - start <= time_limit_seconds

        if in_time and answer == chr(ord(letter) + n):
            score += 1

    print(f"YOU HIT {score}/10")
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

public class AlienSnipers {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        System.out.println("ALIEN SNIPERS");
        System.out.println();
        System.out.println("DIFFICULTY (1-10)");

        int difficulty = 0;
        while (difficulty < 1 || difficulty > 10) {
            if (!scanner.hasNextLine()) return; // No more input: give up quietly
            try {
                difficulty = Integer.parseInt(scanner.nextLine().trim());
            } catch (NumberFormatException e) {
                difficulty = 0; // Not a number: ask again
            }
        }

        // The ZX81 checked INKEY$ 20+D*5 times, roughly a tenth of a second each
        double timeLimitSeconds = (20 + difficulty * 5) / 10.0;

        System.out.println("Type the letter that comes N places after the one shown, then press Enter.");
        System.out.println("Press Enter to start.");
        if (!scanner.hasNextLine()) return;
        scanner.nextLine();

        int score = 0;

        for (int sniper = 1; sniper <= 10; sniper++) {
            // Never so late in the alphabet that letter + N goes past Z
            char letter = (char) ('A' + random.nextInt(26 - difficulty));
            int n = random.nextInt(difficulty) + 1;

            System.out.print("\u001b[H\u001b[J"); // Clear the screen
            System.out.println();
            System.out.println(letter + "\t" + n);

            long start = System.nanoTime();
            if (!scanner.hasNextLine()) return; // No more input: give up quietly
            String input = scanner.nextLine().trim().toUpperCase();
            boolean inTime = (System.nanoTime() - start) / 1e9 <= timeLimitSeconds;

            if (inTime && input.length() == 1 && input.charAt(0) == (char) (letter + n)) {
                score++;
            }
        }

        System.out.println("YOU HIT " + score + "/10");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same snipers.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same snipers: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();
        PlayerInput input = new ConsoleInput();

        System.out.println("ALIEN SNIPERS");
        System.out.println();

        Difficulty difficulty = input.askForDifficulty();
        if (difficulty == null) return; // No more input: give up quietly

        SniperBattle battle = new SniperBattle(difficulty, input, random);
        battle.run();
    }
}
```

#### SniperBattle.java

```java
import java.util.Random;

// The game loop: ten snipers, one shot each, against the clock.
public class SniperBattle {
    private static final int SNIPERS = 10;

    private final Difficulty difficulty;
    private final PlayerInput input;
    private final Random random;

    public SniperBattle(Difficulty difficulty, PlayerInput input, Random random) {
        this.difficulty = difficulty;
        this.input = input;
        this.random = random;
    }

    public void run() {
        System.out.println("Type the letter that comes N places after the one shown, then press Enter.");
        if (!input.waitForStart()) return;

        int hits = 0;

        for (int i = 1; i <= SNIPERS; i++) {
            Sniper sniper = Sniper.appear(difficulty, random);
            showRadar(sniper);

            TimedAnswer shot = input.askForShot();
            if (shot == null) return; // No more input: give up quietly

            if (shot.seconds() <= difficulty.timeLimitSeconds() && sniper.isHitBy(shot.text()))
                hits++;
        }

        System.out.println("YOU HIT " + hits + "/" + SNIPERS);
    }

    private static void showRadar(Sniper sniper) {
        System.out.print("\u001b[H\u001b[J"); // Clear the screen
        System.out.println();
        System.out.println(sniper.jammedLetter() + "\t" + sniper.shift());
    }
}
```

#### Sniper.java

```java
import java.util.Random;

// An alien sniper. The jammed radar shows the wrong letter, and the code
// says how many places further on in the alphabet the sniper really is.
public class Sniper {
    private final char jammedLetter;
    private final int shift;

    private Sniper(char jammedLetter, int shift) {
        this.jammedLetter = jammedLetter;
        this.shift = shift;
    }

    public char jammedLetter() { return jammedLetter; }
    public int shift() { return shift; }
    public char realPosition() { return (char) (jammedLetter + shift); }

    public static Sniper appear(Difficulty difficulty, Random random) {
        // Never so late in the alphabet that the real position goes past Z
        char letter = (char) ('A' + random.nextInt(26 - difficulty.level()));
        int shift = random.nextInt(difficulty.level()) + 1;
        return new Sniper(letter, shift);
    }

    public boolean isHitBy(String answer) {
        String cleaned = answer.trim().toUpperCase();
        return cleaned.length() == 1 && cleaned.charAt(0) == realPosition();
    }
}
```

#### Difficulty.java

```java
// Higher difficulty: bigger shifts to work out, but a little more time.
public record Difficulty(int level) {
    public static final int EASIEST = 1;
    public static final int HARDEST = 10;

    // The ZX81 checked INKEY$ 20+D*5 times, roughly a tenth of a second each
    public double timeLimitSeconds() {
        return (20 + level * 5) / 10.0;
    }

    public static boolean isValid(int level) {
        return level >= EASIEST && level <= HARDEST;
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
// Everything the game needs from the player. Each method returns
// null (or false) when there is no more input.
public interface PlayerInput {
    Difficulty askForDifficulty();
    boolean waitForStart();
    TimedAnswer askForShot();
}
```

#### ConsoleInput.java

```java
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Difficulty askForDifficulty() {
        System.out.println("DIFFICULTY (" + Difficulty.EASIEST + "-" + Difficulty.HARDEST + ")");

        while (scanner.hasNextLine()) {
            try {
                int level = Integer.parseInt(scanner.nextLine().trim());
                if (Difficulty.isValid(level))
                    return new Difficulty(level);
            } catch (NumberFormatException ignored) {
                // Not a number: ask again
            }
        }
        return null;
    }

    @Override
    public boolean waitForStart() {
        System.out.println("Press Enter to start.");
        if (!scanner.hasNextLine()) return false;
        scanner.nextLine();
        return true;
    }

    @Override
    public TimedAnswer askForShot() {
        long start = System.nanoTime();
        if (!scanner.hasNextLine()) return null;

        String line = scanner.nextLine();
        return new TimedAnswer(line, (System.nanoTime() - start) / 1e9);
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
#include <chrono>
#include <random>

using namespace std;

int main() {
    mt19937 rng(random_device{}());

    cout << "ALIEN SNIPERS" << endl;
    cout << endl;
    cout << "DIFFICULTY (1-10)" << endl;

    int difficulty = 0;
    string line;
    while (difficulty < 1 || difficulty > 10) {
        if (!getline(cin, line)) return 0; // No more input: give up quietly
        try {
            difficulty = stoi(line);
        } catch (...) {
            difficulty = 0; // Not a number: ask again
        }
    }

    // The ZX81 checked INKEY$ 20+D*5 times, roughly a tenth of a second each
    double timeLimitSeconds = (20 + difficulty * 5) / 10.0;

    cout << "Type the letter that comes N places after the one shown, then press Enter." << endl;
    cout << "Press Enter to start." << endl;
    if (!getline(cin, line)) return 0;

    int score = 0;

    for (int sniper = 1; sniper <= 10; ++sniper) {
        // Never so late in the alphabet that letter + N goes past Z
        char letter = 'A' + uniform_int_distribution<int>(0, 25 - difficulty)(rng);
        int n = uniform_int_distribution<int>(1, difficulty)(rng);

        cout << "\033[H\033[J"; // Clear the screen
        cout << endl;
        cout << letter << "\t" << n << endl;

        auto start = chrono::steady_clock::now();
        if (!getline(cin, line)) return 0; // No more input: give up quietly
        chrono::duration<double> elapsed = chrono::steady_clock::now() - start;
        bool inTime = elapsed.count() <= timeLimitSeconds;

        string input;
        for (char c : line) {
            if (!isspace(static_cast<unsigned char>(c))) input += toupper(static_cast<unsigned char>(c));
        }

        if (inTime && input.size() == 1 && input[0] == letter + n) {
            score++;
        }
    }

    cout << "YOU HIT " << score << "/10" << endl;
    return 0;
}
```

</details>

## Explanation

In Alien Snipers, the radar shows a jammed letter (L) and a code number (N). The real sniper is N letters further on in the alphabet, so for `F 3` you type `I`. You get one shot per sniper: the first key you press counts, right or wrong. The letter is never so late in the alphabet that the answer would go past Z.

A higher difficulty gives bigger code numbers but also a little more time. The ZX81 version checked the keyboard 20+D×5 times; the modern versions turn that into a time limit of (20+D×5)/10 seconds and use Enter to send the answer.

## Challenges

1. **Increase Difficulty**: Reduce the time limit for each turn.
2. **Score Multiplier**: Award more points for higher difficulties.
3. **Multiple Levels**: Add stages with increasing difficulty.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Spacegames](./).
