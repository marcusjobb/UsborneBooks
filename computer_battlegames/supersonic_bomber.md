# Supersonic Bomber

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are on a lone supersonic bombing mission over the U.R.S. Your computer shows graphs of Robot population based on infrared photographs relayed to it by satellite. You only have time to attack one target in five, so you must quickly select the one with the highest population of Robots and release one of your "Corrodarobe" bombs on it. (These contain a substance so corrosive it can dissolve a Robot's body in seconds.)

To release a bomb, press the number key which corresponds to the number next to the graph of the highest Robot population. If there are two the same, choose the one with the lowest number.

Will you be a hero when you return to base?

### _Marcus Note_

_Even though I do enjoy the idea of small simple games, I think it would be better to change the name of the bomb to something less destructive. There's a lot of wars in the world already, so I don't want to promote that in any way._

_Maybe the game could be about delivering food to the village with the highest population density._
_or a game about delivering medicine to the village with the highest population density._
_or a game about fighting a forest fire in the section of the forest with the highest amount of fires._

## Pseudocode

```plaintext
START
Initialize score and array B to store 5 random values
FOR each of the 10 rounds:
    Display the graphs with corresponding population sizes
    Player chooses a target
    Check if the chosen target matches the highest population graph
    If correct:
        Increment score
    Else:
        Print "Too Late" or "Incorrect"
END FOR
Display the final score and print success/failure message based on performance
END
```

## Flowchart

```mermaid
flowchart TD
    Start --> Initialize['Initialize score and targets array']
    Initialize --> RoundLoop['FOR each of 10 rounds']
    RoundLoop --> GenerateRandom['Generate random population values']
    GenerateRandom --> DisplayGraphs['Display graphs and populations']
    DisplayGraphs --> PlayerInput['Player selects a target']
    PlayerInput --> ValidateSelection['Check if selected target is correct']
    ValidateSelection -->|Correct| IncrementScore['Increment score']
    ValidateSelection -->|Incorrect| PrintIncorrect['Print 'Incorrect']
    IncrementScore --> NextRound['Proceed to next round']
    PrintIncorrect --> NextRound
    NextRound -->|End of 10 rounds| FinalScore['Display final score']
    FinalScore --> End['END']
```

---

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "SUPERSONIC BOMBER"
30 DIM B(5)
40 LET S=0
50 FOR G=10 TO 1 STEP -1
60 LET M=1
70 FOR I=1 TO 5
80 LET B(I)=INT(RND*10+1)
90 IF B(I)>B(M) THEN LET M=I
100 NEXT I
110 CLS
120 FOR I=1 TO 5
130 PRINT I;
140 FOR J=1 TO B(I)
150 PRINT "**";
160 NEXT J
170 PRINT
180 NEXT I
190 FOR I=1 TO G*3
200 LET I$=INKEY$
210 IF I$<>"" THEN GOTO 270
220 NEXT I
230 PRINT "TOO LATE"
240 FOR J=1 TO 10
250 NEXT J
260 GOTO 280
270 IF VAL(I$)=M THEN LET S=S+1
280 NEXT G
290 PRINT "YOU HIT ";S;" OUT OF 10"
300 PRINT "HIGH DENSITY TARGETS"
310 IF S=10 THEN PRINT "YOU'RE A HERO"
320 IF S<10 THEN PRINT "TOUGH - YOU FAILED"
330 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Diagnostics;

class SupersonicBomber
{
    static void Main()
    {
        Console.WriteLine("SUPERSONIC BOMBER");
        Random random = new Random();
        int score = 0;

        // The ZX81 gave you less time for each go. Here: 5 seconds first, half a second last.
        for (int go = 10; go >= 1; go--)
        {
            int[] robots = new int[5];
            int highest = 0;
            for (int i = 0; i < 5; i++)
            {
                robots[i] = random.Next(1, 11);
                if (robots[i] > robots[highest]) highest = i; // A tie goes to the lowest number
            }

            Console.WriteLine();
            for (int i = 0; i < 5; i++)
                Console.WriteLine($"{i + 1} {new string('*', robots[i] * 2)}");

            Console.Write("Bomb which target? ");
            var clock = Stopwatch.StartNew();
            string? answer = Console.ReadLine();
            if (answer is null) return; // No more input: give up quietly

            if (clock.Elapsed.TotalSeconds > go * 0.5)
            {
                Console.WriteLine("TOO LATE");
                continue;
            }

            if (int.TryParse(answer, out int target) && target - 1 == highest)
                score++;
        }

        Console.WriteLine($"YOU HIT {score} OUT OF 10");
        Console.WriteLine("HIGH DENSITY TARGETS");
        Console.WriteLine(score == 10 ? "YOU'RE A HERO" : "TOUGH - YOU FAILED");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `TargetMap` holds one satellite photo and knows which target is densest, `BombingRun` flies the ten goes and keeps the score, and the keyboard hides behind `IPlayerInput`, which also measures how long you took. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same mission.

#### Program.cs

```csharp
// Pick a seed to replay the same mission: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var mission = new BombingRun(random, new ConsoleInput());
mission.Fly();
```

#### BombingRun.cs

```csharp
// The mission: ten goes, less time for each one, one bomb per go.
public class BombingRun(Random random, IPlayerInput input)
{
    private const int Goes = 10;
    private const double SecondsPerGoLeft = 0.5; // 5 seconds on the first go, half a second on the last

    private int hits;

    public void Fly()
    {
        Console.WriteLine("SUPERSONIC BOMBER");

        for (int goesLeft = Goes; goesLeft >= 1; goesLeft--)
        {
            var map = new TargetMap(random);
            Show(map);

            TimedAnswer? answer = input.AskForTarget("Bomb which target?");
            if (answer is null) return; // No more input: give up quietly

            if (answer.Seconds > goesLeft * SecondsPerGoLeft)
            {
                Console.WriteLine("TOO LATE");
                continue;
            }

            if (answer.Text == map.Densest().ToString())
                hits++;
        }

        Report();
    }

    private static void Show(TargetMap map)
    {
        Console.WriteLine();
        for (int target = 1; target <= TargetMap.Targets; target++)
            Console.WriteLine($"{target} {new string('*', map.RobotsAt(target) * 2)}");
    }

    private void Report()
    {
        Console.WriteLine($"YOU HIT {hits} OUT OF {Goes}");
        Console.WriteLine("HIGH DENSITY TARGETS");
        Console.WriteLine(hits == Goes ? "YOU'RE A HERO" : "TOUGH - YOU FAILED");
    }
}
```

#### TargetMap.cs

```csharp
// One satellite photo: five targets and how many robots live at each.
public class TargetMap
{
    public const int Targets = 5;

    private readonly int[] robots = new int[Targets];

    public TargetMap(Random random)
    {
        for (int i = 0; i < Targets; i++)
            robots[i] = random.Next(1, 11);
    }

    public int RobotsAt(int target) => robots[target - 1];

    // The target to bomb. A tie goes to the lowest number.
    public int Densest()
    {
        int densest = 1;
        for (int target = 2; target <= Targets; target++)
            if (RobotsAt(target) > RobotsAt(densest)) densest = target;
        return densest;
    }
}
```

#### TimedAnswer.cs

```csharp
// What the pilot typed, and how long it took
public record TimedAnswer(string Text, double Seconds);
```

#### IPlayerInput.cs

```csharp
// The game only needs "which target, and how fast?". Where the answer comes
// from (keyboard, test, a very jumpy co-pilot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    TimedAnswer? AskForTarget(string question);
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;

public class ConsoleInput : IPlayerInput
{
    public TimedAnswer? AskForTarget(string question)
    {
        Console.Write($"{question} ");
        var clock = Stopwatch.StartNew();
        string? answer = Console.ReadLine();

        return answer is null ? null : new TimedAnswer(answer.Trim(), clock.Elapsed.TotalSeconds);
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

print("SUPERSONIC BOMBER")
score = 0

# The ZX81 gave you less time for each go. Here: 5 seconds first, half a second last.
for go in range(10, 0, -1):
    robots = [random.randint(1, 10) for _ in range(5)]
    highest = robots.index(max(robots))  # A tie goes to the lowest number

    print()
    for i, count in enumerate(robots, start=1):
        print(i, "*" * (count * 2))

    started = time.monotonic()
    try:
        answer = input("Bomb which target? ")
    except EOFError:
        raise SystemExit  # No more input: give up quietly

    if time.monotonic() - started > go * 0.5:
        print("TOO LATE")
        continue

    if answer.strip() == str(highest + 1):
        score += 1

print(f"YOU HIT {score} OUT OF 10")
print("HIGH DENSITY TARGETS")
print("YOU'RE A HERO" if score == 10 else "TOUGH - YOU FAILED")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class SupersonicBomber {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();
        int score = 0;

        System.out.println("SUPERSONIC BOMBER");

        // The ZX81 gave you less time for each go. Here: 5 seconds first, half a second last.
        for (int go = 10; go >= 1; go--) {
            int[] robots = new int[5];
            int highest = 0;
            for (int i = 0; i < 5; i++) {
                robots[i] = random.nextInt(10) + 1;
                if (robots[i] > robots[highest]) highest = i; // A tie goes to the lowest number
            }

            System.out.println();
            for (int i = 0; i < 5; i++) {
                System.out.println((i + 1) + " " + "*".repeat(robots[i] * 2));
            }

            System.out.print("Bomb which target? ");
            long started = System.nanoTime();
            if (!scanner.hasNextLine()) return; // No more input: give up quietly
            String answer = scanner.nextLine().trim();

            if ((System.nanoTime() - started) / 1e9 > go * 0.5) {
                System.out.println("TOO LATE");
                continue;
            }

            if (answer.equals(String.valueOf(highest + 1))) score++;
        }

        System.out.println("YOU HIT " + score + " OUT OF 10");
        System.out.println("HIGH DENSITY TARGETS");
        System.out.println(score == 10 ? "YOU'RE A HERO" : "TOUGH - YOU FAILED");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same mission.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same mission: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        BombingRun mission = new BombingRun(random, new ConsoleInput());
        mission.fly();
    }
}
```

#### BombingRun.java

```java
import java.util.Optional;
import java.util.Random;

// The mission: ten goes, less time for each one, one bomb per go.
public class BombingRun {
    private static final int GOES = 10;
    private static final double SECONDS_PER_GO_LEFT = 0.5; // 5 seconds on the first go, half a second on the last

    private final Random random;
    private final PlayerInput input;
    private int hits = 0;

    public BombingRun(Random random, PlayerInput input) {
        this.random = random;
        this.input = input;
    }

    public void fly() {
        System.out.println("SUPERSONIC BOMBER");

        for (int goesLeft = GOES; goesLeft >= 1; goesLeft--) {
            TargetMap map = new TargetMap(random);
            show(map);

            Optional<TimedAnswer> answer = input.askForTarget("Bomb which target?");
            if (answer.isEmpty()) return; // No more input: give up quietly

            if (answer.get().seconds() > goesLeft * SECONDS_PER_GO_LEFT) {
                System.out.println("TOO LATE");
                continue;
            }

            if (answer.get().text().equals(String.valueOf(map.densest()))) hits++;
        }

        report();
    }

    private static void show(TargetMap map) {
        System.out.println();
        for (int target = 1; target <= TargetMap.TARGETS; target++) {
            System.out.println(target + " " + "*".repeat(map.robotsAt(target) * 2));
        }
    }

    private void report() {
        System.out.println("YOU HIT " + hits + " OUT OF " + GOES);
        System.out.println("HIGH DENSITY TARGETS");
        System.out.println(hits == GOES ? "YOU'RE A HERO" : "TOUGH - YOU FAILED");
    }
}
```

#### TargetMap.java

```java
import java.util.Random;

// One satellite photo: five targets and how many robots live at each.
public class TargetMap {
    public static final int TARGETS = 5;

    private final int[] robots = new int[TARGETS];

    public TargetMap(Random random) {
        for (int i = 0; i < TARGETS; i++) {
            robots[i] = random.nextInt(10) + 1;
        }
    }

    public int robotsAt(int target) {
        return robots[target - 1];
    }

    // The target to bomb. A tie goes to the lowest number.
    public int densest() {
        int densest = 1;
        for (int target = 2; target <= TARGETS; target++) {
            if (robotsAt(target) > robotsAt(densest)) densest = target;
        }
        return densest;
    }
}
```

#### TimedAnswer.java

```java
// What the pilot typed, and how long it took
public record TimedAnswer(String text, double seconds) {
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "which target, and how fast?". Where the answer comes
// from (keyboard, test, a very jumpy co-pilot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<TimedAnswer> askForTarget(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<TimedAnswer> askForTarget(String question) {
        System.out.print(question + " ");
        long started = System.nanoTime();

        if (!scanner.hasNextLine())
            return Optional.empty();

        String answer = scanner.nextLine().trim();
        return Optional.of(new TimedAnswer(answer, (System.nanoTime() - started) / 1e9));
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
#include <cstdlib>
#include <ctime>

int main() {
    std::cout << "SUPERSONIC BOMBER" << std::endl;
    int score = 0;

    srand(time(0));

    // The ZX81 gave you less time for each go. Here: 5 seconds first, half a second last.
    for (int go = 10; go >= 1; go--) {
        int robots[5];
        int highest = 0;
        for (int i = 0; i < 5; i++) {
            robots[i] = rand() % 10 + 1;
            if (robots[i] > robots[highest]) highest = i; // A tie goes to the lowest number
        }

        std::cout << std::endl;
        for (int i = 0; i < 5; i++) {
            std::cout << (i + 1) << " " << std::string(robots[i] * 2, '*') << std::endl;
        }

        std::cout << "Bomb which target? ";
        auto started = std::chrono::steady_clock::now();
        std::string answer;
        if (!std::getline(std::cin, answer)) return 0; // No more input: give up quietly
        std::chrono::duration<double> took = std::chrono::steady_clock::now() - started;

        if (took.count() > go * 0.5) {
            std::cout << "TOO LATE" << std::endl;
            continue;
        }

        if (answer == std::to_string(highest + 1)) score++;
    }

    std::cout << "YOU HIT " << score << " OUT OF 10" << std::endl;
    std::cout << "HIGH DENSITY TARGETS" << std::endl;
    std::cout << (score == 10 ? "YOU'RE A HERO" : "TOUGH - YOU FAILED") << std::endl;
    return 0;
}
```

</details>

---

## Challenges

1. **Increase Difficulty**:

   - Decrease the time available for selecting a target.
   - Add decoy information to mislead the player.

2. **Add Features**:

   - Introduce multiple levels with increasing difficulty.
   - Add a timer for each round.

3. **Customize**:

   - Replace bombing with humanitarian missions, such as delivering supplies or medicine.
   - Incorporate environmental themes like fighting forest fires.

4. **Educational Purpose**:
   - Introduce geography or population density questions for bonus points.
   - Adapt the game for classroom use with embedded quizzes.

---

## Book Information

- **Title**: _Computer Battlegames_
- **Publisher**: Usborne Publishing

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
