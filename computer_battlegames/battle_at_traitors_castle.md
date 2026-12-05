# Battle at Traitor's Castle

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

The King is waging a fierce and bloody battle against his deadliest enemy – the Traitor Baron. You are one of the King's crack bowmen, crouched behind the bushes outside the Baron’s Castle. Your mission is to shoot at the Baron’s men as they lift their heads above the battlements. The computer will display a row with eight dots and an "O" representing a target. You must quickly press the correct number (1 to 9) corresponding to the position of "O" before it disappears. How many of the Baron’s men can you hit?

## Pseudocode

```plaintext
START
PRINT "TRAITOR'S CASTLE"
SET score (S) to 0
FOR 10 rounds:
    SET an empty string (R$)
    GENERATE a random number (T) between 1 and 9
    FOR each position (L) from 1 to 9:
        IF position matches T:
            ADD "O" to R$
        ELSE:
            ADD "." to R$
    PRINT the row R$

    WAIT for user input (I$) for 12 iterations:
        IF user input matches T:
            PRINT "GOOD SHOT"
            INCREMENT score (S) by 1
            BREAK loop
        ELSE:
            PRINT "MISSED"
    END WAIT

PRINT "YOU HIT", S, "OUT OF 10"
END
```

## Flowchart

```mermaid
graph TD
    Start --> Display[Display 'TRAITOR'S CASTLE']
    Display --> InitScore[Initialize score to 0]
    InitScore --> Rounds[Repeat for 10 rounds]
    Rounds --> GenerateRow[Generate a row with 8 dots and an 'O']
    GenerateRow --> DisplayRow[Display the generated row]
    DisplayRow --> WaitInput[Wait for user input for 12 iterations]
    WaitInput --> Match[Check if input matches the position of 'O']
    Match -->|Yes| GoodShot[Display 'GOOD SHOT' and increment score]
    Match -->|No| Missed[Display 'MISSED']
    GoodShot --> Rounds
    Missed --> Rounds
    Rounds -->|After 10 rounds| DisplayScore[Display 'YOU HIT S OUT OF 10']
    DisplayScore --> End[End]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "TRAITOR'S CASTLE"
20 LET S=0
30 FOR G=1 TO 10
40 LET R$=""
50 LET T=INT(RND*9+1)
60 FOR L=1 TO 9
70 IF L=T THEN LET R$=R$+"O"
80 IF L<>T THEN LET R$=R$+"."
90 NEXT L
100 PRINT R$,
110 FOR I=1 TO 12
120 LET I$=INKEY$
130 IF VAL("0"+I$)=T THEN GOTO 170
140 NEXT I
150 PRINT "MISSED"
160 GOTO 190
170 PRINT "GOOD SHOT"
180 LET S=S+1
190 NEXT G
200 PRINT "YOU HIT ";S;"OUT OF 10"
210 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Diagnostics;

class TraitorsCastle
{
    // The original only gave you the time of 12 INKEY$ checks to react
    const double TimeLimitSeconds = 2.0;

    static void Main()
    {
        Console.WriteLine("TRAITOR'S CASTLE");
        Console.WriteLine("Type the position (1-9) of the O and press Enter. Be quick!");
        int score = 0;

        Random random = new Random();

        for (int round = 1; round <= 10; round++)
        {
            string row = "";
            int targetPosition = random.Next(1, 10);

            for (int position = 1; position <= 9; position++)
            {
                if (position == targetPosition)
                {
                    row += "O";
                }
                else
                {
                    row += ".";
                }
            }

            Console.WriteLine(row);

            Stopwatch timer = Stopwatch.StartNew();
            string? input = Console.ReadLine();
            if (input is null) return; // No more input: give up quietly

            bool inTime = timer.Elapsed.TotalSeconds <= TimeLimitSeconds;

            if (inTime && int.TryParse(input, out int userGuess) && userGuess == targetPosition)
            {
                Console.WriteLine("GOOD SHOT");
                score++;
            }
            else
            {
                Console.WriteLine("MISSED");
            }
        }

        Console.WriteLine($"YOU HIT {score} OUT OF 10");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. A `Traitor` knows which gap in the wall it is hiding in and draws the battlements. `CastleGame` counts the rounds and the score, and the keyboard (with its stopwatch) hides behind `IPlayerInput`, so the game never has to know how the time was measured.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same traitors.

#### Program.cs

```csharp
// Pick a seed to replay the same traitors: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new CastleGame(random, new ConsoleInput());
game.Run();
```

#### CastleGame.cs

```csharp
// The game loop: ten traitors, one quick shot at each.
public class CastleGame(Random random, IPlayerInput input)
{
    private const int Rounds = 10;

    // The original only gave you the time of 12 INKEY$ checks to react
    private const double TimeLimitSeconds = 2.0;

    public void Run()
    {
        Console.WriteLine("TRAITOR'S CASTLE");
        Console.WriteLine("Type the position (1-9) of the O and press Enter. Be quick!");

        int score = 0;

        for (int round = 1; round <= Rounds; round++)
        {
            Traitor traitor = Traitor.Appear(random);
            Console.WriteLine(traitor.Battlements());

            TimedAnswer? shot = input.WaitForShot();
            if (shot is null) return; // No more input: give up quietly

            if (IsGoodShot(traitor, shot))
            {
                Console.WriteLine("GOOD SHOT");
                score++;
            }
            else
            {
                Console.WriteLine("MISSED");
            }
        }

        Console.WriteLine($"YOU HIT {score} OUT OF {Rounds}");
    }

    private static bool IsGoodShot(Traitor traitor, TimedAnswer shot) =>
        shot.Seconds <= TimeLimitSeconds && traitor.IsHitBy(shot.Text);
}
```

#### Traitor.cs

```csharp
// A traitor popping up in one of the nine gaps in the castle wall.
public class Traitor
{
    public const int Gaps = 9;

    public int Position { get; }

    private Traitor(int position)
    {
        Position = position;
    }

    public static Traitor Appear(Random random) => new(random.Next(1, Gaps + 1));

    // The wall as the player sees it, for example "...O....."
    public string Battlements()
    {
        char[] wall = new string('.', Gaps).ToCharArray();
        wall[Position - 1] = 'O';
        return new string(wall);
    }

    public bool IsHitBy(string answer) => answer.Trim() == Position.ToString();
}
```

#### TimedAnswer.cs

```csharp
// What the player typed, and how long it took.
public record TimedAnswer(string Text, double Seconds);
```

#### IPlayerInput.cs

```csharp
// The game only needs "an answer, and how long it took". Where it comes from
// (keyboard, test, a sharpshooting robot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    TimedAnswer? WaitForShot();
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;

public class ConsoleInput : IPlayerInput
{
    public TimedAnswer? WaitForShot()
    {
        Stopwatch timer = Stopwatch.StartNew();
        string? answer = Console.ReadLine();

        return answer is null ? null : new TimedAnswer(answer, timer.Elapsed.TotalSeconds);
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

# The original only gave you the time of 12 INKEY$ checks to react
TIME_LIMIT_SECONDS = 2.0

print("TRAITOR'S CASTLE")
print("Type the position (1-9) of the O and press Enter. Be quick!")
score = 0

for _ in range(10):
    row = ""
    target_position = random.randint(1, 9)

    for position in range(1, 10):
        if position == target_position:
            row += "O"
        else:
            row += "."

    print(row)

    start = time.monotonic()
    try:
        answer = input()
    except EOFError:
        break  # No more input: give up quietly

    in_time = time.monotonic() - start <= TIME_LIMIT_SECONDS

    if in_time and answer.strip() == str(target_position):
        print("GOOD SHOT")
        score += 1
    else:
        print("MISSED")
else:
    print(f"YOU HIT {score} OUT OF 10")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class TraitorsCastle {
    // The original only gave you the time of 12 INKEY$ checks to react
    static final double TIME_LIMIT_SECONDS = 2.0;

    public static void main(String[] args) {
        System.out.println("TRAITOR'S CASTLE");
        System.out.println("Type the position (1-9) of the O and press Enter. Be quick!");
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();
        int score = 0;

        for (int round = 0; round < 10; round++) {
            StringBuilder row = new StringBuilder();
            int targetPosition = random.nextInt(9) + 1;

            for (int position = 1; position <= 9; position++) {
                if (position == targetPosition) {
                    row.append("O");
                } else {
                    row.append(".");
                }
            }

            System.out.println(row);

            long start = System.nanoTime();
            if (!scanner.hasNextLine()) return; // No more input: give up quietly

            String input = scanner.nextLine().trim();
            boolean inTime = (System.nanoTime() - start) / 1e9 <= TIME_LIMIT_SECONDS;

            if (inTime && input.equals(String.valueOf(targetPosition))) {
                System.out.println("GOOD SHOT");
                score++;
            } else {
                System.out.println("MISSED");
            }
        }

        System.out.printf("YOU HIT %d OUT OF 10%n", score);
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same traitors.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same traitors: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        CastleGame game = new CastleGame(random, new ConsoleInput());
        game.run();
    }
}
```

#### CastleGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: ten traitors, one quick shot at each.
public class CastleGame {
    private static final int ROUNDS = 10;

    // The original only gave you the time of 12 INKEY$ checks to react
    private static final double TIME_LIMIT_SECONDS = 2.0;

    private final Random random;
    private final PlayerInput input;

    public CastleGame(Random random, PlayerInput input) {
        this.random = random;
        this.input = input;
    }

    public void run() {
        System.out.println("TRAITOR'S CASTLE");
        System.out.println("Type the position (1-9) of the O and press Enter. Be quick!");

        int score = 0;

        for (int round = 1; round <= ROUNDS; round++) {
            Traitor traitor = Traitor.appear(random);
            System.out.println(traitor.battlements());

            Optional<TimedAnswer> shot = input.waitForShot();
            if (shot.isEmpty()) return; // No more input: give up quietly

            if (isGoodShot(traitor, shot.get())) {
                System.out.println("GOOD SHOT");
                score++;
            } else {
                System.out.println("MISSED");
            }
        }

        System.out.println("YOU HIT " + score + " OUT OF " + ROUNDS);
    }

    private static boolean isGoodShot(Traitor traitor, TimedAnswer shot) {
        return shot.seconds() <= TIME_LIMIT_SECONDS && traitor.isHitBy(shot.text());
    }
}
```

#### Traitor.java

```java
import java.util.Random;

// A traitor popping up in one of the nine gaps in the castle wall.
public class Traitor {
    public static final int GAPS = 9;

    private final int position;

    private Traitor(int position) {
        this.position = position;
    }

    public static Traitor appear(Random random) {
        return new Traitor(random.nextInt(GAPS) + 1);
    }

    public int position() {
        return position;
    }

    // The wall as the player sees it, for example "...O....."
    public String battlements() {
        StringBuilder wall = new StringBuilder(".".repeat(GAPS));
        wall.setCharAt(position - 1, 'O');
        return wall.toString();
    }

    public boolean isHitBy(String answer) {
        return answer.trim().equals(String.valueOf(position));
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

// The game only needs "an answer, and how long it took". Where it comes from
// (keyboard, test, a sharpshooting robot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<TimedAnswer> waitForShot();
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<TimedAnswer> waitForShot() {
        long start = System.nanoTime();

        if (!scanner.hasNextLine())
            return Optional.empty();

        String answer = scanner.nextLine();
        double seconds = (System.nanoTime() - start) / 1e9;
        return Optional.of(new TimedAnswer(answer, seconds));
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

using namespace std;

// The original only gave you the time of 12 INKEY$ checks to react
const double TIME_LIMIT_SECONDS = 2.0;

int main() {
    cout << "TRAITOR'S CASTLE" << endl;
    cout << "Type the position (1-9) of the O and press Enter. Be quick!" << endl;
    srand(time(0));
    int score = 0;

    for (int round = 0; round < 10; round++) {
        string row = "";
        int targetPosition = rand() % 9 + 1;

        for (int position = 1; position <= 9; position++) {
            if (position == targetPosition) {
                row += "O";
            } else {
                row += ".";
            }
        }

        cout << row << endl;

        auto start = chrono::steady_clock::now();
        string input;
        if (!getline(cin, input)) return 0; // No more input: give up quietly

        chrono::duration<double> elapsed = chrono::steady_clock::now() - start;
        bool inTime = elapsed.count() <= TIME_LIMIT_SECONDS;

        if (inTime && input == to_string(targetPosition)) {
            cout << "GOOD SHOT" << endl;
            score++;
        } else {
            cout << "MISSED" << endl;
        }
    }

    cout << "YOU HIT " << score << " OUT OF 10" << endl;
    return 0;
}
```

</details>

## Explanation

This game simulates an archer defending a castle. The program generates a random position for a target in a row of dots. The player has to guess the position of the target before it disappears. The game counts and displays the total number of hits after 10 rounds.

The ZX81 used `INKEY$`, which reads a key without waiting, so the target was only there for as long as it took to run the loop 12 times. A normal console can't read a key without waiting for Enter, so the modern versions measure the time instead: you have two seconds to type the number and press Enter.

## Challenges

1. **Increase Difficulty**: Reduce the time available to input the guess.
2. **Add Features**: Introduce different types of targets with varying points.
3. **Customize**: Allow the player to adjust the number of rounds or the speed of the game.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
