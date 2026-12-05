# Robot Invaders

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

Robot invaders of all kinds are approaching! Your task is to identify and destroy them by pressing the correct key matching their unique symbol. Beware, some require the shift key as well. See how many robots you can destroy before the game ends.

## Pseudocode

```plaintext
START
PRINT "Robot Invaders"
SET score to 0
FOR 25 TURNS:
    CREATE delay
    CHOOSE random horizontal and vertical positions
    CHOOSE random character for robot
    CLEAR screen
    MOVE cursor to robot's position
    DISPLAY robot's symbol
    WAIT for player input

    IF input matches robot's symbol THEN
        INCREMENT score
        PRINT "A hit!"
    ELSE IF wrong input THEN
        PRINT "Missed"

PRINT final score
END
```

## Flowchart

```mermaid
graph TD
    Start --> Init[Initialize variables]
    Init --> Loop[Start game loop - 25 turns]
    Loop --> Delay[Create delay]
    Delay --> Generate[Generate random position and robot symbol]
    Generate --> Clear[Clear screen and move cursor to position]
    Clear --> DisplayRobot[Display robot symbol]
    DisplayRobot --> Input[Wait for player input]
    Input --> CheckInput[Check if input matches symbol]
    CheckInput -->|Match| Hit[Print 'A hit!' and increment score]
    CheckInput -->|Mismatch| Miss[Print 'Missed']
    Hit --> NextTurn[Go to next turn]
    Miss --> NextTurn
    NextTurn -->|More turns| Loop
    NextTurn -->|No more turns| EndGame[Print final score and end]
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 PRINT "ROBOT INVADERS"
20 LET H=0
30 FOR T=1 TO 25
40 FOR I=1 TO INT(RND*30+20)
50 NEXT I
60 LET A=INT(RND*20)
70 LET D=INT(RND*15)
80 LET P$=CHR$(INT(RND*53+11))
90 CLS
100 FOR J=0 TO D
110 PRINT
120 NEXT J
130 PRINT TAB(A);P$
140 FOR I=1 TO 15
150 LET R$=INKEY$
160 IF R$=P$ THEN GOTO 210
170 IF R$<>"" THEN GOTO 190
180 NEXT I
190 PRINT "MISSED"
200 GOTO 230
210 PRINT "A HIT"
220 LET H=H+1
230 NEXT T
240 CLS
250 PRINT "YOU SCORED ";H;"/25"
260 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;
using System.Diagnostics;
using System.Threading;

class RobotInvaders
{
    // The original only gave you the time of 15 INKEY$ checks to react
    const double TimeLimitSeconds = 2.0;

    static void Main()
    {
        Console.WriteLine("Robot Invaders");
        Console.WriteLine("Type the robot's character and press Enter. Be quick!");
        Random random = new Random();
        int score = 0;

        for (int turn = 0; turn < 25; turn++)
        {
            Thread.Sleep(random.Next(200, 500));
            int x = random.Next(0, 20);
            int y = random.Next(0, 15);
            char robotSymbol = (char)random.Next(33, 91); // '!' to 'Z'

            Console.Write("\u001b[H\u001b[J"); // Clear the screen
            Console.Write(new string('\n', y));
            Console.WriteLine(new string(' ', x) + robotSymbol);

            Console.Write("Type the character: ");
            Stopwatch timer = Stopwatch.StartNew();
            string? input = Console.ReadLine();
            if (input is null) return; // No more input: give up quietly

            bool inTime = timer.Elapsed.TotalSeconds <= TimeLimitSeconds;
            input = input.Trim().ToUpper();

            if (inTime && input.Length == 1 && input[0] == robotSymbol)
            {
                Console.WriteLine("A hit!");
                score++;
            }
            else
            {
                Console.WriteLine("Missed");
            }
        }

        Console.WriteLine($"You scored {score} / 25");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. Each `Robot` knows its own character and where it stands, and draws itself on the screen. `InvasionGame` sends in the robots and keeps score, and the keyboard (with its stopwatch) hides behind `IPlayerInput`.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same invasion.

#### Program.cs

```csharp
// Pick a seed to replay the same invasion: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new InvasionGame(random, new ConsoleInput());
game.Run();
```

#### InvasionGame.cs

```csharp
// The game loop: 25 robots, one quick shot at each.
public class InvasionGame(Random random, IPlayerInput input)
{
    private const int Robots = 25;

    // The original only gave you the time of 15 INKEY$ checks to react
    private const double TimeLimitSeconds = 2.0;

    public void Run()
    {
        Console.WriteLine("Robot Invaders");
        Console.WriteLine("Type the robot's character and press Enter. Be quick!");

        int score = 0;

        for (int turn = 1; turn <= Robots; turn++)
        {
            Thread.Sleep(random.Next(200, 500)); // The calm before the robot
            Robot robot = Robot.Appear(random);
            robot.Draw();

            TimedAnswer? shot = input.WaitForShot("Type the character: ");
            if (shot is null) return; // No more input: give up quietly

            if (shot.Seconds <= TimeLimitSeconds && robot.IsShotBy(shot.Text))
            {
                Console.WriteLine("A hit!");
                score++;
            }
            else
            {
                Console.WriteLine("Missed");
            }
        }

        Console.WriteLine($"You scored {score} / {Robots}");
    }
}
```

#### Robot.cs

```csharp
// One robot invader: a character somewhere on the screen.
public class Robot
{
    public char Symbol { get; }
    public int X { get; }
    public int Y { get; }

    private Robot(char symbol, int x, int y)
    {
        Symbol = symbol;
        X = x;
        Y = y;
    }

    public static Robot Appear(Random random) => new(
        (char)random.Next(33, 91), // '!' to 'Z'
        random.Next(0, 20),
        random.Next(0, 15));

    public void Draw()
    {
        Console.Write("\u001b[H\u001b[J"); // Clear the screen
        Console.Write(new string('\n', Y));
        Console.WriteLine(new string(' ', X) + Symbol);
    }

    public bool IsShotBy(string answer)
    {
        string key = answer.Trim().ToUpper();
        return key.Length == 1 && key[0] == Symbol;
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
// The game only needs "an answer, and how long it took". Where it comes from
// (keyboard, test, a trigger-happy robot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    TimedAnswer? WaitForShot(string prompt);
}
```

#### ConsoleInput.cs

```csharp
using System.Diagnostics;

public class ConsoleInput : IPlayerInput
{
    public TimedAnswer? WaitForShot(string prompt)
    {
        Console.Write(prompt);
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

# The original only gave you the time of 15 INKEY$ checks to react
TIME_LIMIT_SECONDS = 2.0

print("Robot Invaders")
print("Type the robot's character and press Enter. Be quick!")
score = 0

for turn in range(25):
    time.sleep(random.uniform(0.2, 0.5))
    x = random.randint(0, 19)
    y = random.randint(0, 14)
    robot_symbol = chr(random.randint(33, 90))  # '!' to 'Z'

    print("\033[H\033[J", end="")  # Clear the screen
    print("\n" * y + " " * x + robot_symbol)

    start = time.monotonic()
    try:
        player_input = input("Type the character: ").strip().upper()
    except EOFError:
        break  # No more input: give up quietly

    in_time = time.monotonic() - start <= TIME_LIMIT_SECONDS

    if in_time and player_input == robot_symbol:
        print("A hit!")
        score += 1
    else:
        print("Missed")
else:
    print(f"You scored {score} / 25")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Random;
import java.util.Scanner;

public class RobotInvaders {
    // The original only gave you the time of 15 INKEY$ checks to react
    static final double TIME_LIMIT_SECONDS = 2.0;

    public static void main(String[] args) throws InterruptedException {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        System.out.println("Robot Invaders");
        System.out.println("Type the robot's character and press Enter. Be quick!");
        int score = 0;

        for (int turn = 0; turn < 25; turn++) {
            Thread.sleep(random.nextInt(200, 500));

            int x = random.nextInt(20);
            int y = random.nextInt(15);
            char robotSymbol = (char) random.nextInt(33, 91); // '!' to 'Z'

            System.out.print("\033[H\033[J"); // Clear the screen
            System.out.print("\n".repeat(y));
            System.out.println(" ".repeat(x) + robotSymbol);

            System.out.print("Type the character: ");
            long start = System.nanoTime();
            if (!scanner.hasNextLine()) return; // No more input: give up quietly

            String input = scanner.nextLine().trim().toUpperCase();
            boolean inTime = (System.nanoTime() - start) / 1e9 <= TIME_LIMIT_SECONDS;

            if (inTime && input.length() == 1 && input.charAt(0) == robotSymbol) {
                System.out.println("A hit!");
                score++;
            } else {
                System.out.println("Missed");
            }
        }

        System.out.println("You scored " + score + " / 25");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same invasion.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same invasion: java Main 42
    public static void main(String[] args) throws InterruptedException {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        InvasionGame game = new InvasionGame(random, new ConsoleInput());
        game.run();
    }
}
```

#### InvasionGame.java

```java
import java.util.Optional;
import java.util.Random;

// The game loop: 25 robots, one quick shot at each.
public class InvasionGame {
    private static final int ROBOTS = 25;

    // The original only gave you the time of 15 INKEY$ checks to react
    private static final double TIME_LIMIT_SECONDS = 2.0;

    private final Random random;
    private final PlayerInput input;

    public InvasionGame(Random random, PlayerInput input) {
        this.random = random;
        this.input = input;
    }

    public void run() throws InterruptedException {
        System.out.println("Robot Invaders");
        System.out.println("Type the robot's character and press Enter. Be quick!");

        int score = 0;

        for (int turn = 1; turn <= ROBOTS; turn++) {
            Thread.sleep(random.nextInt(200, 500)); // The calm before the robot
            Robot robot = Robot.appear(random);
            robot.draw();

            Optional<TimedAnswer> shot = input.waitForShot("Type the character: ");
            if (shot.isEmpty()) return; // No more input: give up quietly

            if (shot.get().seconds() <= TIME_LIMIT_SECONDS && robot.isShotBy(shot.get().text())) {
                System.out.println("A hit!");
                score++;
            } else {
                System.out.println("Missed");
            }
        }

        System.out.println("You scored " + score + " / " + ROBOTS);
    }
}
```

#### Robot.java

```java
import java.util.Random;

// One robot invader: a character somewhere on the screen.
public class Robot {
    private final char symbol;
    private final int x;
    private final int y;

    private Robot(char symbol, int x, int y) {
        this.symbol = symbol;
        this.x = x;
        this.y = y;
    }

    public static Robot appear(Random random) {
        return new Robot(
                (char) random.nextInt(33, 91), // '!' to 'Z'
                random.nextInt(20),
                random.nextInt(15));
    }

    public void draw() {
        System.out.print("\033[H\033[J"); // Clear the screen
        System.out.print("\n".repeat(y));
        System.out.println(" ".repeat(x) + symbol);
    }

    public boolean isShotBy(String answer) {
        String key = answer.trim().toUpperCase();
        return key.length() == 1 && key.charAt(0) == symbol;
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
// (keyboard, test, a trigger-happy robot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<TimedAnswer> waitForShot(String prompt);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    @Override
    public Optional<TimedAnswer> waitForShot(String prompt) {
        System.out.print(prompt);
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
#include <thread>
#include <cctype>
#include <cstdlib>
#include <ctime>

using namespace std;

// The original only gave you the time of 15 INKEY$ checks to react
const double TIME_LIMIT_SECONDS = 2.0;

int main() {
    srand(time(0));

    cout << "Robot Invaders" << endl;
    cout << "Type the robot's character and press Enter. Be quick!" << endl;
    int score = 0;

    for (int turn = 0; turn < 25; turn++) {
        this_thread::sleep_for(chrono::milliseconds(rand() % 300 + 200));
        int x = rand() % 20;
        int y = rand() % 15;
        char robotSymbol = static_cast<char>(rand() % 58 + 33); // '!' to 'Z'

        cout << "\033[H\033[J"; // Clear the screen
        cout << string(y, '\n') << string(x, ' ') << robotSymbol << endl;

        cout << "Type the character: " << flush;
        auto start = chrono::steady_clock::now();
        string input;
        if (!getline(cin, input)) return 0; // No more input: give up quietly

        chrono::duration<double> elapsed = chrono::steady_clock::now() - start;
        bool inTime = elapsed.count() <= TIME_LIMIT_SECONDS;
        for (char& c : input) c = toupper(static_cast<unsigned char>(c));

        if (inTime && input.length() == 1 && input[0] == robotSymbol) {
            cout << "A hit!" << endl;
            score++;
        } else {
            cout << "Missed" << endl;
        }
    }

    cout << "You scored " << score << " / 25" << endl;
    return 0;
}
```

</details>

## Explanation

In "Robot Invaders," you must act quickly to type the character displayed on the screen, matching the robot's symbol. Each correct input increases your score. The game tests your speed and accuracy.

The ZX81 used `INKEY$`, which reads a key without waiting, so the robot was only there for as long as it took to run the loop 15 times. A normal console can't read a key without waiting for Enter, so the modern versions measure the time instead: you have two seconds to type the character and press Enter. The ZX81 had its own character set, so the modern versions use the characters `!` to `Z` from the book's listing for other computers.

## Challenges

1. **Speed up gameplay**: Decrease the delay between robots.
2. **Different scores**: Assign higher points to certain robot symbols.
3. **Multiplayer mode**: Add competitive scoring for two players.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
