# Pirate Dogfight

**Book**: _[Computer Battlegames](https://drive.google.com/file/d/0Bxv0SsvibDMTVUExUjFhTURCSU0/view?usp=sharing&resourcekey=0-v2liG0G60g8b7DXjJtDBXg)_   
**Author**:  [Usborne Publishing](https://usborne.com/)    
**Translator**: [Marcus Medina](http://marcusmedina.pro)

## Story

You are piloting a fighter jet against the infamous Sky Pirate. The pirate moves ahead, you accelerate, he slows down, and you decelerate. Your mission is to level your position with the pirate and shoot him down before he shoots you. Use the letter keys **A** to accelerate, **D** to decelerate, and **F** to fire. Pay attention to your speed and position to time your shots carefully!

## Pseudocode

```plaintext
START
PRINT "PIRATE DOGFIGHT"
SET relative speed V randomly between -5 and 5
SET distance S randomly between -3 and -1 (you start behind him)

LOOP:
    IF distance is more than 20 either way THEN
        PRINT "YOU LOST SIGHT OF HIM"
        END GAME

    DISPLAY "YOU ARE" BEHIND / AHEAD / LEVEL
    DISPLAY "YOU ARE GOING" FASTER / SLOWER / SAME

    READ a key without waiting (A/D/F)
    IF A THEN increase speed by 1
    IF D THEN decrease speed by 1
    IF F AND you are level THEN
        IF speed difference is 2 or more THEN
            PRINT "YOU ONLY MANAGED TO SCARE HIM."
            SET distance S randomly between -3 and -1 again (speed is kept)
            CONTINUE LOOP
        ELSE IF random number is 0.7 or less THEN
            PRINT "YOU SHOT HIM DOWN"
            END GAME
        ELSE
            PRINT "HE SHOT FIRST"
            END GAME

    ADD speed to distance
    WAIT a moment
END LOOP
```

## Flowchart

```mermaid
graph TD
    Start --> Title[Print 'PIRATE DOGFIGHT']
    Title --> Speed[Random speed V from -5 to 5]
    Speed --> Place[Random distance S from -3 to -1]
    Place --> Far{Distance more than 20?}
    Far -->|Yes| Lost[Print 'YOU LOST SIGHT OF HIM']
    Far -->|No| Show[Show behind/ahead/level and faster/slower/same]
    Show --> Key[Read key A/D/F]
    Key --> Fire{F pressed and level?}
    Fire -->|No| Move[Adjust speed for A/D, add speed to distance, wait]
    Move --> Far
    Fire -->|Yes| Steady{Speed difference below 2?}
    Steady -->|No| Scare[Print 'YOU ONLY MANAGED TO SCARE HIM.']
    Scare --> Place
    Steady -->|Yes| Luck{Random 0.7 or less?}
    Luck -->|Yes| Down[Print 'YOU SHOT HIM DOWN']
    Luck -->|No| First[Print 'HE SHOT FIRST']
    Lost --> End[End]
    Down --> End
    First --> End
```

## Code

<details>
<summary>ZX-81 BASIC</summary>
<!-- matches pdf -->

```basic
10 CLS
20 PRINT "PIRATE DOGFIGHT"
30 LET V=INT(RND*11-5)
40 LET S=-INT(RND*3+1)
50 IF ABS(S)>20 THEN GOTO 230
60 CLS
70 PRINT "YOU ARE ";
80 IF S<0 THEN PRINT "BEHIND"
90 IF S>0 THEN PRINT "AHEAD"
100 IF S=0 THEN PRINT "LEVEL"
110 PRINT "YOU ARE GOING ";
120 IF V>0 THEN PRINT "FASTER"
130 IF V<0 THEN PRINT "SLOWER"
140 IF V=0 THEN PRINT "SAME"
150 LET I$=INKEY$
160 IF I$="A" THEN LET V=V+1
170 IF I$="D" THEN LET V=V-1
180 IF I$="F" AND S=0 THEN GOTO 250
190 LET S=S+V
200 FOR I=1 TO 20
210 NEXT I
220 GOTO 50
230 PRINT "YOU LOST SIGHT OF HIM"
240 GOTO 330
250 IF ABS(V)<2 THEN GOTO 290
260 PRINT "YOU ONLY MANAGED TO"
270 PRINT "SCARE HIM."
280 GOTO 40
290 IF RND>.7 THEN GOTO 320
300 PRINT "YOU SHOT HIM DOWN"
310 GOTO 330
320 PRINT "HE SHOT FIRST"
330 STOP
```

</details>

<details>
<summary>C#</summary>
<!-- compiles ok -->

```csharp
using System;

class PirateDogfight
{
    static void Main()
    {
        Console.WriteLine("PIRATE DOGFIGHT");
        Random random = new Random();
        int speed = random.Next(-5, 6);         // Your speed compared to the pirate
        int distance = -random.Next(1, 4);      // Negative: you start behind him

        while (Math.Abs(distance) <= 20)
        {
            Console.Write("YOU ARE ");
            if (distance < 0) Console.WriteLine("BEHIND");
            else if (distance > 0) Console.WriteLine("AHEAD");
            else Console.WriteLine("LEVEL");

            Console.Write("YOU ARE GOING ");
            if (speed > 0) Console.WriteLine("FASTER");
            else if (speed < 0) Console.WriteLine("SLOWER");
            else Console.WriteLine("SAME");

            // The ZX81 read the keyboard without waiting. Here each Enter is one tick.
            Console.Write("A = accelerate, D = decelerate, F = fire, Enter = wait: ");
            string? line = Console.ReadLine();
            if (line is null) return; // No more input: give up quietly
            string input = line.Trim().ToUpper();

            if (input == "A") speed++;
            if (input == "D") speed--;

            if (input == "F" && distance == 0)
            {
                if (Math.Abs(speed) < 2)
                {
                    Console.WriteLine(random.NextDouble() > 0.7 ? "HE SHOT FIRST" : "YOU SHOT HIM DOWN");
                    return;
                }

                Console.WriteLine("YOU ONLY MANAGED TO");
                Console.WriteLine("SCARE HIM.");
                distance = -random.Next(1, 4);
                continue;
            }

            distance += speed;
        }

        Console.WriteLine("YOU LOST SIGHT OF HIM");
    }
}
```

</details>

<details>
<summary>C# (OOP)</summary>
<!-- compiles ok -->

The same game, rebuilt with one class per file. `PirateChase` keeps track of the gap and the speed, `Cannon` decides what happens when you fire, `Dogfight` runs the ticks, and the keyboard hides behind `IPlayerInput` and turns keys into a `PilotCommand`. It is longer than the straight conversion. Refactoring doesn't mean less code, it means code that is easier to change.

Run it with `dotnet run`, or `dotnet run -- 42` to replay the same dogfight.

#### Program.cs

```csharp
// Pick a seed to replay the same dogfight: dotnet run -- 42
var random = args.Length > 0 ? new Random(int.Parse(args[0])) : new Random();

var game = new Dogfight(new PirateChase(random), new Cannon(random), new ConsoleInput());
game.Run();
```

#### Dogfight.cs

```csharp
// The game loop: report the chase, let the pilot act, fly one tick.
public class Dogfight(PirateChase chase, Cannon cannon, IPlayerInput input)
{
    public void Run()
    {
        Console.WriteLine("PIRATE DOGFIGHT");

        while (!chase.HasLostSight)
        {
            Console.WriteLine($"YOU ARE {chase.Position}");
            Console.WriteLine($"YOU ARE GOING {chase.Pace}");

            PilotCommand? command = input.AskForCommand("A = accelerate, D = decelerate, F = fire, Enter = wait:");
            if (command is null) return; // No more input: give up quietly

            if (command == PilotCommand.Accelerate) chase.Accelerate();
            if (command == PilotCommand.Decelerate) chase.Decelerate();

            if (command == PilotCommand.Fire && chase.IsLevel)
            {
                if (Shoot()) return;
                continue;
            }

            chase.Fly();
        }

        Console.WriteLine("YOU LOST SIGHT OF HIM");
    }

    // Returns true when the fight is over
    private bool Shoot()
    {
        switch (cannon.Fire(chase))
        {
            case ShotResult.ShotHimDown:
                Console.WriteLine("YOU SHOT HIM DOWN");
                return true;

            case ShotResult.HeShotFirst:
                Console.WriteLine("HE SHOT FIRST");
                return true;

            default:
                Console.WriteLine("YOU ONLY MANAGED TO");
                Console.WriteLine("SCARE HIM.");
                chase.StartBehind();
                return false;
        }
    }
}
```

#### PirateChase.cs

```csharp
// Where you are compared to the Sky Pirate, and how fast you close in.
// Negative distance: you are behind him. Positive speed: you are faster.
public class PirateChase
{
    private const int SightRange = 20; // Further away than this and he is gone

    private readonly Random random;

    public int Speed { get; private set; }
    public int Distance { get; private set; }

    public PirateChase(Random random)
    {
        this.random = random;
        Speed = random.Next(-5, 6);
        StartBehind();
    }

    public bool IsLevel => Distance == 0;
    public bool HasLostSight => Math.Abs(Distance) > SightRange;

    public void Accelerate() => Speed++;
    public void Decelerate() => Speed--;

    // One tick of flying: the gap changes by the speed difference
    public void Fly() => Distance += Speed;

    // After a scare the pirate breaks away and you start behind him again
    public void StartBehind() => Distance = -random.Next(1, 4);

    public string Position => Distance < 0 ? "BEHIND" : Distance > 0 ? "AHEAD" : "LEVEL";
    public string Pace => Speed > 0 ? "FASTER" : Speed < 0 ? "SLOWER" : "SAME";
}
```

#### Cannon.cs

```csharp
// Firing only works from a steady position. Even then the pirate
// gets the first shot three times out of ten.
public class Cannon(Random random)
{
    private const int SteadyEnough = 2;
    private const double PirateIsFaster = 0.7;

    public ShotResult Fire(PirateChase chase)
    {
        if (Math.Abs(chase.Speed) >= SteadyEnough)
            return ShotResult.ScaredHim;

        return random.NextDouble() > PirateIsFaster ? ShotResult.HeShotFirst : ShotResult.ShotHimDown;
    }
}
```

#### ShotResult.cs

```csharp
public enum ShotResult
{
    ShotHimDown,
    HeShotFirst,
    ScaredHim, // You fired at the wrong speed and he got away
}
```

#### PilotCommand.cs

```csharp
public enum PilotCommand
{
    Wait,
    Accelerate,
    Decelerate,
    Fire,
}
```

#### IPlayerInput.cs

```csharp
// The game only needs "what does the pilot do now?". Where the answer comes
// from (keyboard, test, a very brave autopilot) is somebody else's problem.
public interface IPlayerInput
{
    // Returns null when there is no more input
    PilotCommand? AskForCommand(string question);
}
```

#### ConsoleInput.cs

```csharp
public class ConsoleInput : IPlayerInput
{
    // The ZX81 read the keyboard without waiting. Here each Enter is one tick.
    public PilotCommand? AskForCommand(string question)
    {
        Console.Write($"{question} ");
        string? answer = Console.ReadLine();

        if (answer is null)
            return null;

        return answer.Trim().ToUpper() switch
        {
            "A" => PilotCommand.Accelerate,
            "D" => PilotCommand.Decelerate,
            "F" => PilotCommand.Fire,
            _ => PilotCommand.Wait,
        };
    }
}
```

</details>

<details>
<summary>Python</summary>
<!-- compiles ok -->

```python
import random

print("PIRATE DOGFIGHT")

speed = random.randint(-5, 5)        # Your speed compared to the pirate
distance = -random.randint(1, 3)     # Negative: you start behind him

while abs(distance) <= 20:
    print("YOU ARE", end=" ")
    if distance < 0:
        print("BEHIND")
    elif distance > 0:
        print("AHEAD")
    else:
        print("LEVEL")

    print("YOU ARE GOING", end=" ")
    if speed > 0:
        print("FASTER")
    elif speed < 0:
        print("SLOWER")
    else:
        print("SAME")

    # The ZX81 read the keyboard without waiting. Here each Enter is one tick.
    try:
        command = input("A = accelerate, D = decelerate, F = fire, Enter = wait: ").strip().upper()
    except EOFError:
        raise SystemExit  # No more input: give up quietly

    if command == "A":
        speed += 1
    if command == "D":
        speed -= 1

    if command == "F" and distance == 0:
        if abs(speed) < 2:
            print("HE SHOT FIRST" if random.random() > 0.7 else "YOU SHOT HIM DOWN")
            raise SystemExit

        print("YOU ONLY MANAGED TO")
        print("SCARE HIM.")
        distance = -random.randint(1, 3)
        continue

    distance += speed

print("YOU LOST SIGHT OF HIM")
```

</details>

<details>
<summary>Java</summary>
<!-- compiles ok -->

```java
import java.util.Scanner;
import java.util.Random;

public class PirateDogfight {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Random random = new Random();

        System.out.println("PIRATE DOGFIGHT");
        int speed = random.nextInt(11) - 5;      // Your speed compared to the pirate
        int distance = -(random.nextInt(3) + 1); // Negative: you start behind him

        while (Math.abs(distance) <= 20) {
            System.out.print("YOU ARE ");
            if (distance < 0) System.out.println("BEHIND");
            else if (distance > 0) System.out.println("AHEAD");
            else System.out.println("LEVEL");

            System.out.print("YOU ARE GOING ");
            if (speed > 0) System.out.println("FASTER");
            else if (speed < 0) System.out.println("SLOWER");
            else System.out.println("SAME");

            // The ZX81 read the keyboard without waiting. Here each Enter is one tick.
            System.out.print("A = accelerate, D = decelerate, F = fire, Enter = wait: ");
            if (!scanner.hasNextLine()) return; // No more input: give up quietly
            String input = scanner.nextLine().trim().toUpperCase();

            if (input.equals("A")) speed++;
            if (input.equals("D")) speed--;

            if (input.equals("F") && distance == 0) {
                if (Math.abs(speed) < 2) {
                    System.out.println(random.nextDouble() > 0.7 ? "HE SHOT FIRST" : "YOU SHOT HIM DOWN");
                    return;
                }

                System.out.println("YOU ONLY MANAGED TO");
                System.out.println("SCARE HIM.");
                distance = -(random.nextInt(3) + 1);
                continue;
            }

            distance += speed;
        }

        System.out.println("YOU LOST SIGHT OF HIM");
    }
}
```

</details>

<details>
<summary>Java (OOP)</summary>
<!-- compiles ok -->

The same design as the C# OOP version, one class per file. Compile and run with `javac *.java && java Main`, or `java Main 42` to replay the same dogfight.

#### Main.java

```java
import java.util.Random;

public class Main {
    // Pick a seed to replay the same dogfight: java Main 42
    public static void main(String[] args) {
        Random random = args.length > 0 ? new Random(Long.parseLong(args[0])) : new Random();

        Dogfight game = new Dogfight(new PirateChase(random), new Cannon(random), new ConsoleInput());
        game.run();
    }
}
```

#### Dogfight.java

```java
import java.util.Optional;

// The game loop: report the chase, let the pilot act, fly one tick.
public class Dogfight {
    private final PirateChase chase;
    private final Cannon cannon;
    private final PlayerInput input;

    public Dogfight(PirateChase chase, Cannon cannon, PlayerInput input) {
        this.chase = chase;
        this.cannon = cannon;
        this.input = input;
    }

    public void run() {
        System.out.println("PIRATE DOGFIGHT");

        while (!chase.hasLostSight()) {
            System.out.println("YOU ARE " + chase.position());
            System.out.println("YOU ARE GOING " + chase.pace());

            Optional<PilotCommand> answer = input.askForCommand("A = accelerate, D = decelerate, F = fire, Enter = wait:");
            if (answer.isEmpty()) return; // No more input: give up quietly
            PilotCommand command = answer.get();

            if (command == PilotCommand.ACCELERATE) chase.accelerate();
            if (command == PilotCommand.DECELERATE) chase.decelerate();

            if (command == PilotCommand.FIRE && chase.isLevel()) {
                if (shoot()) return;
                continue;
            }

            chase.fly();
        }

        System.out.println("YOU LOST SIGHT OF HIM");
    }

    // Returns true when the fight is over
    private boolean shoot() {
        switch (cannon.fire(chase)) {
            case SHOT_HIM_DOWN -> {
                System.out.println("YOU SHOT HIM DOWN");
                return true;
            }
            case HE_SHOT_FIRST -> {
                System.out.println("HE SHOT FIRST");
                return true;
            }
            default -> {
                System.out.println("YOU ONLY MANAGED TO");
                System.out.println("SCARE HIM.");
                chase.startBehind();
                return false;
            }
        }
    }
}
```

#### PirateChase.java

```java
import java.util.Random;

// Where you are compared to the Sky Pirate, and how fast you close in.
// Negative distance: you are behind him. Positive speed: you are faster.
public final class PirateChase {
    private static final int SIGHT_RANGE = 20; // Further away than this and he is gone

    private final Random random;
    private int speed;
    private int distance;

    public PirateChase(Random random) {
        this.random = random;
        speed = random.nextInt(11) - 5;
        startBehind();
    }

    public int speed() { return speed; }
    public boolean isLevel() { return distance == 0; }
    public boolean hasLostSight() { return Math.abs(distance) > SIGHT_RANGE; }

    public void accelerate() { speed++; }
    public void decelerate() { speed--; }

    // One tick of flying: the gap changes by the speed difference
    public void fly() { distance += speed; }

    // After a scare the pirate breaks away and you start behind him again
    public void startBehind() { distance = -(random.nextInt(3) + 1); }

    public String position() {
        return distance < 0 ? "BEHIND" : distance > 0 ? "AHEAD" : "LEVEL";
    }

    public String pace() {
        return speed > 0 ? "FASTER" : speed < 0 ? "SLOWER" : "SAME";
    }
}
```

#### Cannon.java

```java
import java.util.Random;

// Firing only works from a steady position. Even then the pirate
// gets the first shot three times out of ten.
public class Cannon {
    private static final int STEADY_ENOUGH = 2;
    private static final double PIRATE_IS_FASTER = 0.7;

    private final Random random;

    public Cannon(Random random) {
        this.random = random;
    }

    public ShotResult fire(PirateChase chase) {
        if (Math.abs(chase.speed()) >= STEADY_ENOUGH)
            return ShotResult.SCARED_HIM;

        return random.nextDouble() > PIRATE_IS_FASTER ? ShotResult.HE_SHOT_FIRST : ShotResult.SHOT_HIM_DOWN;
    }
}
```

#### ShotResult.java

```java
public enum ShotResult {
    SHOT_HIM_DOWN,
    HE_SHOT_FIRST,
    SCARED_HIM // You fired at the wrong speed and he got away
}
```

#### PilotCommand.java

```java
public enum PilotCommand {
    WAIT,
    ACCELERATE,
    DECELERATE,
    FIRE
}
```

#### PlayerInput.java

```java
import java.util.Optional;

// The game only needs "what does the pilot do now?". Where the answer comes
// from (keyboard, test, a very brave autopilot) is somebody else's problem.
public interface PlayerInput {
    // Empty when there is no more input
    Optional<PilotCommand> askForCommand(String question);
}
```

#### ConsoleInput.java

```java
import java.util.Optional;
import java.util.Scanner;

public class ConsoleInput implements PlayerInput {
    private final Scanner scanner = new Scanner(System.in);

    // The ZX81 read the keyboard without waiting. Here each Enter is one tick.
    @Override
    public Optional<PilotCommand> askForCommand(String question) {
        System.out.print(question + " ");

        if (!scanner.hasNextLine())
            return Optional.empty();

        return Optional.of(switch (scanner.nextLine().trim().toUpperCase()) {
            case "A" -> PilotCommand.ACCELERATE;
            case "D" -> PilotCommand.DECELERATE;
            case "F" -> PilotCommand.FIRE;
            default -> PilotCommand.WAIT;
        });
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
#include <cstdlib>
#include <ctime>
#include <cmath>

using namespace std;

int main() {
    srand(time(0));

    int speed = rand() % 11 - 5;         // Your speed compared to the pirate
    int distance = -(rand() % 3 + 1);    // Negative: you start behind him

    cout << "PIRATE DOGFIGHT" << endl;

    while (abs(distance) <= 20) {
        cout << "YOU ARE ";
        if (distance < 0) cout << "BEHIND" << endl;
        else if (distance > 0) cout << "AHEAD" << endl;
        else cout << "LEVEL" << endl;

        cout << "YOU ARE GOING ";
        if (speed > 0) cout << "FASTER" << endl;
        else if (speed < 0) cout << "SLOWER" << endl;
        else cout << "SAME" << endl;

        // The ZX81 read the keyboard without waiting. Here each Enter is one tick.
        cout << "A = accelerate, D = decelerate, F = fire, Enter = wait: ";
        string line;
        if (!getline(cin, line)) return 0; // No more input: give up quietly
        char input = line.empty() ? ' ' : toupper(static_cast<unsigned char>(line[0]));

        if (input == 'A') speed++;
        if (input == 'D') speed--;

        if (input == 'F' && distance == 0) {
            if (abs(speed) < 2) {
                cout << (rand() % 10 >= 7 ? "HE SHOT FIRST" : "YOU SHOT HIM DOWN") << endl;
                return 0;
            }

            cout << "YOU ONLY MANAGED TO" << endl;
            cout << "SCARE HIM." << endl;
            distance = -(rand() % 3 + 1);
            continue;
        }

        distance += speed;
    }

    cout << "YOU LOST SIGHT OF HIM" << endl;
    return 0;
}
```

</details>

## Explanation

In "Pirate Dogfight," you need to manage your speed and distance relative to the Sky Pirate to line up your shot. When you are level with the pirate you can fire, but only a steady shot (speed difference below 2) has a chance: then you shoot him down seven times out of ten. Fire at the wrong speed and you only scare him away. If the distance grows beyond 20, you lose sight of him.

## Challenges

1. **Increase Difficulty**: Limit the number of commands allowed.
2. **Add Features**: Introduce random movements for the pirate.
3. **Enhance Gameplay**: Add fuel or ammo limits.

## Copyright

These programs are adaptations of the original Usborne Computer Guides published in the 1980s. The books are free to download for personal or educational use from [Usborne's Computer and Coding Books](https://usborne.com/row/books/computer-and-coding-books). Programs and adaptations may not be used for commercial purposes.

Return to [Computer Battlegames](./).
